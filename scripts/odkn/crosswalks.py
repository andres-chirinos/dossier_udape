"""Deterministic, zero-fallback XKOS crosswalk builders against datos-bo/ine-dpa."""

from __future__ import annotations

import pathlib
import re
import unicodedata
from typing import Any

import duckdb

from scripts.odkn.contracts import VerifiedDatos, sql_quote_path
from scripts.odkn.errors import FailFastError

CROSSWALK_COLUMNS = [
    "source_code",
    "target_code",
    "valid_from",
    "valid_to",
    "cardinality",
    "rule_ref",
]

VALID_FROM = "2012-01-01"
RULE_1A0 = "/rules/territorio_no_mapeable_1a0.md"
RULE_MUN = "/rules/normalizacion_municipal.md"
RULE_PAIS = "/rules/normalizacion_paises.md"

FORMULA_PREFIXES = ("=", "+", "@", "\t", "\r")
NEGATIVE_NUMBER_RE = re.compile(r"-\d+(\.\d+)?")

MODEL_TOTAL_CODES: frozenset[str] = frozenset({"c01030804", "c01030805"})
MODEL_TOTAL_DEPTS: frozenset[str] = frozenset(
    {
        "beni",
        "chuquisaca",
        "cochabamba",
        "la_paz",
        "oruro",
        "pando",
        "potosi",
        "santa_cruz",
        "tarija",
        "total",
    }
)


def normalize_token(value: str) -> str:
    """Deterministic ASCII-folded token used strictly for dictionary lookup."""
    s = unicodedata.normalize("NFKD", value.strip())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = re.sub(r"[_/\-.,;:\"'()´`’]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def assert_no_outer_whitespace(value: str, column: str, file_label: str) -> None:
    """Reject leading or trailing whitespace in raw territorial source strings."""
    if value != value.strip():
        raise FailFastError(
            code="WHITESPACE_TERRITORIAL_VALUE",
            file=file_label,
            expected=f"trimmed {column} string without leading/trailing whitespace",
            observed=repr(value),
        )


def assert_safe_csv_cell(value: str, file_label: str) -> None:
    if not value:
        return
    if value[0] in FORMULA_PREFIXES:
        raise FailFastError(
            code="CSV_FORMULA_INJECTION",
            file=file_label,
            expected="cell without formula-injection prefix",
            observed=repr(value),
        )
    for line in value.split("\n"):
        if not line:
            continue
        if line[0] in FORMULA_PREFIXES:
            raise FailFastError(
                code="CSV_FORMULA_INJECTION",
                file=file_label,
                expected="line without formula-injection prefix",
                observed=repr(value),
            )
        stripped = line.lstrip()
        if not stripped:
            continue
        if stripped[0] in FORMULA_PREFIXES:
            raise FailFastError(
                code="CSV_FORMULA_INJECTION",
                file=file_label,
                expected="cell without leading-whitespace formula-injection prefix",
                observed=repr(value),
            )
        if stripped[0] == "-" and not NEGATIVE_NUMBER_RE.fullmatch(stripped):
            raise FailFastError(
                code="CSV_FORMULA_INJECTION",
                file=file_label,
                expected="strictly numeric negative value or non-formula text",
                observed=repr(value),
            )


# Explicit, audited non-department aggregates / residuals (cardinality 1:0).
DEPARTAMENTO_1A0: frozenset[str] = frozenset(
    {
        "bidepartamental",
        "multidepartamental",
        "nacional",
        "Nacional sin departamento",
        "Otros",
        "total",
    }
)

# Explicit, audited city -> INE capital / El Alto municipality code (6 digits).
CIUDAD_MAP: dict[str, tuple[str, str, str]] = {
    # raw -> (target_code, cardinality, rule_ref)
    "Sucre": ("010101", "1:1", ""),
    "La Paz": ("020101", "1:1", ""),
    "El Alto": ("020105", "1:1", ""),
    "Cochabamba": ("030101", "1:1", ""),
    "Oruro": ("040101", "1:1", ""),
    "Potosí": ("050101", "1:1", ""),
    "Tarija": ("060101", "1:1", ""),
    "Santa Cruz": ("070101", "1:1", ""),
    "Trinidad": ("080101", "1:1", ""),
    "Cobija": ("090101", "1:1", ""),
    "Conurbación La Paz (1)": ("", "1:0", RULE_1A0),
    "Conurbación La Paz(1)": ("", "1:0", RULE_1A0),
    "Conurbación Santa Cruz (1)": ("", "1:0", RULE_1A0),
}

# Explicit, audited país -> ISO 3166-1 alpha-3 (or explicit 1:0 for blocs/residuals/totals).
PAIS_MAP: dict[str, tuple[str, str]] = {
    # raw -> (target_code, rule_ref); cardinality computed from target multiplicities
    "Alemania": ("DEU", ""),
    "Argentina": ("ARG", ""),
    "Australia": ("AUS", ""),
    "Bolivia (Reimportaciones)": ("BOL", RULE_PAIS),
    "Brasil": ("BRA", ""),
    "Bélgica": ("BEL", ""),
    "Canadá": ("CAN", ""),
    "Chile": ("CHL", ""),
    "China": ("CHN", ""),
    "Colombia": ("COL", ""),
    "Corea (Sur), República de": ("KOR", RULE_PAIS),
    "Corea del Sur": ("KOR", RULE_PAIS),
    "Ecuador": ("ECU", ""),
    "España": ("ESP", ""),
    "Estados Unidos": ("USA", ""),
    "Francia": ("FRA", ""),
    "Holanda": ("NLD", RULE_PAIS),
    "Inglaterra": ("GBR", RULE_PAIS),
    "Italia": ("ITA", ""),
    "Japón": ("JPN", ""),
    "México": ("MEX", ""),
    "Paraguay": ("PRY", ""),
    "Paíaes Bajos (Holanda)": ("NLD", RULE_PAIS),
    "Países Bajos": ("NLD", RULE_PAIS),
    "Países Bajos (Holanda)": ("NLD", RULE_PAIS),
    "Perú": ("PER", ""),
    "Reino Unido": ("GBR", RULE_PAIS),
    "Suecia": ("SWE", ""),
    "Suiza": ("CHE", ""),
    "Uruguay": ("URY", ""),
    "Venezuela": ("VEN", ""),
    # 13 trade blocs / residuals / totals -> explicit 1:0
    "COMUNIDAD ANDINA": ("", RULE_1A0),
    "EFECTOS PERSONALES": ("", RULE_1A0),
    "MERCOSUR": ("", RULE_1A0),
    "NAFTA": ("", RULE_1A0),
    "REEXPORTACIONES": ("", RULE_1A0),
    "RESTO DEL MUNDO": ("", RULE_1A0),
    "Resto": ("", RULE_1A0),
    "Resto de Países": ("", RULE_1A0),
    "Resto de los países": ("", RULE_1A0),
    "SUB-TOTAL": ("", RULE_1A0),
    "TOTAL VALOR OFICIAL": ("", RULE_1A0),
    "Total": ("", RULE_1A0),
    "UNIÓN EUROPEA": ("", RULE_1A0),
}

# Audited (dept_ine, normalized_municipio) -> (6-digit INE code, rule_ref) for source typos,
# AIOC/TIOC renamings, abbreviated/combined capital names, and snake_case variants.
MUNICIPIO_OVERRIDES: dict[tuple[str, str], tuple[str, str]] = {
    # Beni (08)
    ("08", "aioc territorio indigena multietnico"): ("080901", RULE_MUN),
    ("08", "huaracaje"): ("080803", RULE_MUN),
    ("08", "puerto guayaramerin"): ("080202", RULE_MUN),
    ("08", "puerto rurrenabaque"): ("080304", RULE_MUN),
    ("08", "tioc territorio indigena multietnico"): ("080901", RULE_MUN),
    # Chuquisaca (01)
    ("01", "aioc huacaya"): ("011002", RULE_MUN),
    ("01", "camataqui c villa abecia"): ("010901", RULE_MUN),
    ("01", "camataqui villa abecia"): ("010901", RULE_MUN),
    ("01", "carreras"): ("010903", RULE_MUN),
    ("01", "guarani chaqueno de huacaya"): ("011002", RULE_MUN),
    ("01", "san pablo huacareta"): ("010502", RULE_MUN),
    ("01", "tarvita villa orias"): ("010202", RULE_MUN),
    ("01", "tioc huacaya villa de huacaya"): ("011002", RULE_MUN),
    ("01", "villa alcala"): ("010404", RULE_MUN),
    ("01", "villa azurduy"): ("010201", RULE_MUN),
    ("01", "villa huacaya"): ("011002", RULE_MUN),
    ("01", "villa mojocoya"): ("010303", RULE_MUN),
    ("01", "villamojocoya"): ("010303", RULE_MUN),
    ("01", "villa vaca guzman muyupampa"): ("011001", RULE_MUN),
    ("01", "villa zudanez tacopaya"): ("010301", RULE_MUN),
    ("01", "villar"): ("010405", RULE_MUN),
    # Cochabamba (03)
    ("03", "aioc raqaypampa"): ("031304", RULE_MUN),
    ("03", "anzaldo c villa de anzaldo"): ("030402", RULE_MUN),
    ("03", "ayopaya c v de independencia"): ("030301", RULE_MUN),
    ("03", "ayopaya villa independencia"): ("030301", RULE_MUN),
    ("03", "independencia"): ("030301", RULE_MUN),
    ("03", "cuchumuela c villa g villarroel"): ("031405", RULE_MUN),
    ("03", "cuchumuela villa gualberto villarroel"): ("031405", RULE_MUN),
    ("03", "punata c villa de punata"): ("031401", RULE_MUN),
    ("03", "san benito c v j q mendoza"): ("031403", RULE_MUN),
    ("03", "san benito villa jose quintin mendoza"): ("031403", RULE_MUN),
    ("03", "san benito villa jose quintinmendoza"): ("031403", RULE_MUN),
    ("03", "santibanez"): ("030702", RULE_MUN),
    ("03", "tioc raqaypampa"): ("031304", RULE_MUN),
    # La Paz (02)
    ("02", "alto paz"): ("020105", RULE_MUN),
    ("02", "asunta"): ("021105", RULE_MUN),
    ("02", "carabuco"): ("020403", RULE_MUN),
    ("02", "chulumani villa libertad"): ("021101", RULE_MUN),
    ("02", "general juan jose perez charazani"): ("021601", RULE_MUN),
    ("02", "irupana villa lanza"): ("021102", RULE_MUN),
    ("02", "jesus machaca"): ("020806", RULE_MUN),
    ("02", "licoma pampa"): ("021006", RULE_MUN),
    ("02", "nazacara pacajes"): ("020307", RULE_MUN),
    ("02", "paz"): ("020101", RULE_MUN),
    ("02", "san andres machaca"): ("020805", RULE_MUN),
    ("02", "san pedro curahuara"): ("021801", RULE_MUN),
    ("02", "san pedro tiquina"): ("021702", RULE_MUN),
    ("02", "santiago callapa"): ("020308", RULE_MUN),
    ("02", "santiago huata"): ("020204", RULE_MUN),
    ("02", "santiago machaca"): ("021901", RULE_MUN),
    ("02", "sica sica villa aroma"): ("021301", RULE_MUN),
    ("02", "tiawanacu"): ("020803", RULE_MUN),
    ("02", "tito yupanqui parquipujio"): ("021703", RULE_MUN),
    # Oruro (04)
    ("04", "aioc salinas"): ("040801", RULE_MUN),
    ("04", "aioc uru chipaya"): ("040903", RULE_MUN),
    ("04", "andamarca santiago andamarca"): ("041201", RULE_MUN),
    ("04", "belen andamarca"): ("041202", RULE_MUN),
    ("04", "choque cota"): ("040302", RULE_MUN),
    ("04", "choro"): ("040103", RULE_MUN),
    ("04", "cruz machacamarca"): ("040503", RULE_MUN),
    ("04", "curahuara carangas"): ("040401", RULE_MUN),
    ("04", "huayllamarca santiago huayllamarca"): ("041601", RULE_MUN),
    ("04", "poopo c villa de poopo"): ("040601", RULE_MUN),
    ("04", "poopo villa poopo"): ("040601", RULE_MUN),
    ("04", "rivera"): ("041501", RULE_MUN),
    ("04", "salinas"): ("040801", RULE_MUN),
    ("04", "salinas g mendoza"): ("040801", RULE_MUN),
    ("04", "santiago huari"): ("041401", RULE_MUN),
    ("04", "santuario quillacas"): ("040202", RULE_MUN),
    ("04", "tioc salinas"): ("040801", RULE_MUN),
    ("04", "tioc uru chipaya"): ("040903", RULE_MUN),
    ("04", "yunguyo de litoral"): ("040504", RULE_MUN),
    ("04", "yunguyo litoral"): ("040504", RULE_MUN),
    # Pando (09)
    ("09", "eureka santos mercado"): ("090503", RULE_MUN),
    ("09", "ingavi huamita"): ("090402", RULE_MUN),
    ("09", "ingavi humaita"): ("090402", RULE_MUN),
    ("09", "nacebe santa rosa del abuna"): ("090401", RULE_MUN),
    ("09", "nuevo manoa nueva esperanza"): ("090501", RULE_MUN),
    ("09", "puerto g moreno"): ("090301", RULE_MUN),
    ("09", "santa rosa abuna"): ("090401", RULE_MUN),
    ("09", "villa nueva 94 loma alta"): ("090502", RULE_MUN),
    ("09", "villa nueva loma alta"): ("090502", RULE_MUN),
    # Potosí (05)
    ("05", "acacio"): ("051302", RULE_MUN),
    ("05", "aioc jatun ayllu yura"): ("051204", RULE_MUN),
    ("05", "belen de urmiri"): ("050104", RULE_MUN),
    ("05", "chuquiuta ayllu jucumani"): ("050204", RULE_MUN),
    ("05", "colcha k villa martin"): ("050901", RULE_MUN),
    ("05", "colcha k villamartin"): ("050901", RULE_MUN),
    ("05", "macha"): ("050405", RULE_MUN),
    ("05", "puna villa talavera"): ("051101", RULE_MUN),
    ("05", "sacaca villa sacaca"): ("050701", RULE_MUN),
    ("05", "san antonio esmoruco"): ("051003", RULE_MUN),
    ("05", "san pablo de lipez"): ("051001", RULE_MUN),
    ("05", "san pablo lipez"): ("051001", RULE_MUN),
    ("05", "san pedro buena vista"): ("050501", RULE_MUN),
    ("05", "san pedro quemes"): ("050902", RULE_MUN),
    ("05", "san perdro de macha"): ("050405", RULE_MUN),
    ("05", "tinguipaya c ing gabriel vera"): ("050102", RULE_MUN),
    ("05", "tioc jatun ayllu yura"): ("051204", RULE_MUN),
    # Santa Cruz (07)
    ("07", "aioc charagua iyambae"): ("070702", RULE_MUN),
    ("07", "aioc kereimba iyaambae"): ("070705", RULE_MUN),
    ("07", "ascencion de guarayos"): ("071501", RULE_MUN),
    ("07", "ascencion guarayos"): ("071501", RULE_MUN),
    ("07", "ascension de guarayos"): ("071501", RULE_MUN),
    ("07", "ascension guarayos"): ("071501", RULE_MUN),
    ("07", "ayacucho c porongo"): ("070103", RULE_MUN),
    ("07", "charagua iyambae"): ("070702", RULE_MUN),
    ("07", "charagua tioc iyambae"): ("070702", RULE_MUN),
    ("07", "general agustin saavedra"): ("071002", RULE_MUN),
    ("07", "guardia"): ("070104", RULE_MUN),
    ("07", "gutierrez tioc kereimba iyaambae"): ("070705", RULE_MUN),
    ("07", "kereimba iyaambae"): ("070705", RULE_MUN),
    ("07", "moro moro"): ("070803", RULE_MUN),
    ("07", "porongo ayacucho"): ("070103", RULE_MUN),
    ("07", "postrer valle"): ("070804", RULE_MUN),
    ("07", "puente"): ("071503", RULE_MUN),
    ("07", "san antonio lomerio"): ("071104", RULE_MUN),
    ("07", "san ignacio san ignacio velasco"): ("070301", RULE_MUN),
    ("07", "san miguel san miguel velasco"): ("070302", RULE_MUN),
    ("07", "santa cruz sierra"): ("070101", RULE_MUN),
    ("07", "santa rosa sara"): ("070602", RULE_MUN),
    ("07", "torno"): ("070105", RULE_MUN),
    # Tarija (06)
    ("06", "puente"): ("060502", RULE_MUN),
    ("06", "uriondo concepcion"): ("060401", RULE_MUN),
    ("06", "villamontes"): ("060303", RULE_MUN),
}

# Audited (dept_ine, normalized_provincia) -> 4-digit INE province code.
PROVINCIA_OVERRIDES: dict[tuple[str, str], str] = {
    ("08", "tim"): "0809",
    ("01", "b boeto"): "0108",
    ("01", "h siles"): "0105",
    ("01", "j zudanez"): "0103",
    # Historical name "Juana Azurduy de Padilla" is province Azurduy (0102), NOT Tomina (0104).
    ("01", "j a de padilla"): "0102",
    ("01", "l calvo"): "0110",
    ("01", "s cinti"): "0109",
    ("03", "esteban arce"): "0304",
    ("03", "narciso campero"): "0302",
    ("02", "eliodoro camacho"): "0204",
    ("02", "jose manuel pando"): "0219",
    ("02", "pedro domingo murillo"): "0201",
    ("04", "atahuallpa"): "0409",
    ("04", "eduardo avaroa"): "0402",
    ("04", "puerto de mejillones"): "0415",
    ("04", "sud carangas"): "0412",
    ("05", "alonzo de ibanez"): "0507",
    ("05", "bernardino bilbao"): "0513",
    ("05", "sud chichas"): "0508",
    ("05", "sud lipez"): "0510",
    ("07", "ignacio warnes"): "0702",
    ("07", "jose miguel de velasco"): "0703",
    ("07", "obispo santistevan"): "0710",
    ("06", "aniceto arce"): "0602",
    ("06", "burnet o connor"): "0606",
    ("06", "eustaquio mendez"): "0605",
    ("06", "jose maria aviles"): "0604",
}

# Audited (codigo, recurso, lugar) mappings -> department 2-digit, city 6-digit, or 1:0.
LUGAR_NON_GEO: frozenset[str] = frozenset(
    {"consultorio", "domicilio", "total", "resto_urbano", "rural", "urbana", "bolivia", "exterior"}
)
LUGAR_CITY_MAP: dict[str, str] = {
    "cobija": "090101",
    "cochabamba": "030101",
    "el_alto": "020105",
    "la_paz": "020101",
    "oruro": "040101",
    "potosi": "050101",
    "santa_cruz": "070101",
    "sucre": "010101",
    "tarija": "060101",
    "trinidad": "080101",
}
LUGAR_DEPT_CITY_EXCEPTIONS: dict[str, str] = {
    "el_alto": "020105",
}


def _assign_cardinalities(
    resolved: list[tuple[str, str, str]],
    cw_name: str,
    row_fn: Any,
) -> list[dict[str, str]]:
    tgt_counts: dict[str, int] = {}
    for _, tc, _ in resolved:
        if tc:
            tgt_counts[tc] = tgt_counts.get(tc, 0) + 1
    return [
        row_fn(
            src,
            tc,
            "1:0" if not tc else ("N:1" if tgt_counts[tc] > 1 else "1:1"),
            rref,
            cw_name,
        )
        for src, tc, rref in resolved
    ]


def build_all_crosswalks(
    repo_root: pathlib.Path,
    datos: VerifiedDatos,
    ine_refs: dict[str, list[dict[str, str]]],
) -> dict[str, list[dict[str, str]]]:
    """Scan every Parquet resource in datos/ and produce strict 100%-coverage crosswalk rows."""
    dept_ine_codes = {r["codigo_ine"] for r in ine_refs["departamentos.csv"]}
    dept_by_norm: dict[str, str] = {}
    for r in ine_refs["departamentos.csv"]:
        dept_by_norm[normalize_token(r["departamento"])] = r["codigo_ine"]

    prov_ine: dict[str, dict[str, str]] = {}
    prov_by_dept_norm: dict[tuple[str, str], set[str]] = {}
    for r in ine_refs["provincias.csv"]:
        code = r["codigo_ine"]
        cd = r["codigo_departamento"]
        prov_ine[code] = r
        prov_by_dept_norm.setdefault((cd, normalize_token(r["provincia"])), set()).add(code)
    for r in ine_refs["provincias_a_ine.csv"]:
        tc = r["target_code"]
        if tc and r["cardinality"] in ("1:1", "N:1") and tc in prov_ine:
            cd = prov_ine[tc]["codigo_departamento"]
            prov_by_dept_norm.setdefault((cd, normalize_token(r["source_code"])), set()).add(tc)

    mun_ine: dict[str, dict[str, str]] = {}
    mun_by_dept_norm: dict[tuple[str, str], set[str]] = {}
    for r in ine_refs["municipios.csv"]:
        code = r["codigo_ine"]
        cd = r["codigo_departamento"]
        mun_ine[code] = r
        for label in (r["municipio"], r["alias"]):
            if label:
                mun_by_dept_norm.setdefault((cd, normalize_token(label)), set()).add(code)
    for r in ine_refs["municipios_a_ine.csv"]:
        tc = r["target_code"]
        if tc and r["cardinality"] in ("1:1", "N:1") and tc in mun_ine:
            cd = mun_ine[tc]["codigo_departamento"]
            mun_by_dept_norm.setdefault((cd, normalize_token(r["source_code"])), set()).add(tc)

    # Validate overrides point to real codes inside the matching department
    for (cd, _), (tc, _) in MUNICIPIO_OVERRIDES.items():
        if tc not in mun_ine or mun_ine[tc]["codigo_departamento"] != cd:
            raise FailFastError(
                code="INVALID_MUNICIPIO_OVERRIDE",
                file="scripts/odkn/crosswalks.py",
                expected=f"valid ine-dpa municipio in dept {cd}",
                observed=tc,
            )
    for (cd, _), tc in PROVINCIA_OVERRIDES.items():
        if tc not in prov_ine or prov_ine[tc]["codigo_departamento"] != cd:
            raise FailFastError(
                code="INVALID_PROVINCIA_OVERRIDE",
                file="scripts/odkn/crosswalks.py",
                expected=f"valid ine-dpa provincia in dept {cd}",
                observed=tc,
            )

    raw_depts: set[str] = set()
    raw_cities: set[str] = set()
    raw_paises: set[str] = set()
    raw_lugares: set[tuple[str, str, str]] = set()
    raw_mun_prov: dict[tuple[str, str], set[tuple[str, str, bool | None]]] = {}
    raw_prov_pairs: set[tuple[str, str]] = set()

    with duckdb.connect() as con:
        for cuadro in datos.cuadros:
            for res in cuadro.resources:
                pq = sql_quote_path(repo_root / res.rel_path)
                cols = [c[0] for c in res.duckdb_columns]
                if "departamento" in cols:
                    for (v,) in con.execute(
                        f"SELECT DISTINCT departamento FROM '{pq}' WHERE departamento IS NOT NULL"
                    ).fetchall():
                        sv = str(v)
                        assert_no_outer_whitespace(sv, "departamento", res.rel_path)
                        raw_depts.add(sv)
                if "ciudad" in cols:
                    for (v,) in con.execute(
                        f"SELECT DISTINCT ciudad FROM '{pq}' WHERE ciudad IS NOT NULL"
                    ).fetchall():
                        sv = str(v)
                        assert_no_outer_whitespace(sv, "ciudad", res.rel_path)
                        raw_cities.add(sv)
                if "pais" in cols:
                    for (v,) in con.execute(
                        f"SELECT DISTINCT pais FROM '{pq}' WHERE pais IS NOT NULL"
                    ).fetchall():
                        sv = str(v)
                        assert_no_outer_whitespace(sv, "pais", res.rel_path)
                        raw_paises.add(sv)
                if "lugar" in cols:
                    for (v,) in con.execute(
                        f"SELECT DISTINCT lugar FROM '{pq}' WHERE lugar IS NOT NULL"
                    ).fetchall():
                        sv = str(v)
                        assert_no_outer_whitespace(sv, "lugar", res.rel_path)
                        raw_lugares.add((res.codigo, res.name, sv))
                if "municipio" in cols:
                    d_expr = "COALESCE(departamento, '')" if "departamento" in cols else "''"
                    ag_expr = "es_agregado" if "es_agregado" in cols else "NULL"
                    for d, m, ag in con.execute(
                        f"SELECT DISTINCT {d_expr}, municipio, {ag_expr} FROM '{pq}' WHERE municipio IS NOT NULL"
                    ).fetchall():
                        sd, sm = str(d), str(m)
                        if sd:
                            assert_no_outer_whitespace(sd, "departamento", res.rel_path)
                        assert_no_outer_whitespace(sm, "municipio", res.rel_path)
                        ag_val = None if ag is None else bool(ag)
                        raw_mun_prov.setdefault((sd, sm), set()).add((res.codigo, res.name, ag_val))
                if "provincia" in cols:
                    d_expr = "COALESCE(departamento, '')" if "departamento" in cols else "''"
                    for d, p in con.execute(
                        f"SELECT DISTINCT {d_expr}, provincia FROM '{pq}' WHERE provincia IS NOT NULL"
                    ).fetchall():
                        sd, sp = str(d), str(p)
                        if sd:
                            assert_no_outer_whitespace(sd, "departamento", res.rel_path)
                        assert_no_outer_whitespace(sp, "provincia", res.rel_path)
                        raw_prov_pairs.add((sd, sp))

    def _row(src: str, tgt: str, card: str, rule_ref: str, cw_name: str) -> dict[str, str]:
        assert_safe_csv_cell(src, f"crosswalks/{cw_name}.csv")
        assert_safe_csv_cell(tgt, f"crosswalks/{cw_name}.csv")
        return {
            "source_code": src,
            "target_code": tgt,
            "valid_from": VALID_FROM,
            "valid_to": "",
            "cardinality": card,
            "rule_ref": rule_ref,
        }

    # 1. departamentos_a_ine
    dept_resolved: list[tuple[str, str, str]] = []
    for raw in sorted(raw_depts):
        if raw in DEPARTAMENTO_1A0:
            dept_resolved.append((raw, "", RULE_1A0))
            continue
        code = dept_by_norm.get(normalize_token(raw))
        if code is None or code not in dept_ine_codes:
            raise FailFastError(
                code="UNMAPPED_DEPARTAMENTO",
                file="datos/",
                expected="canonical ine-dpa department or explicit DEPARTAMENTO_1A0 entry",
                observed=raw,
            )
        dept_resolved.append((raw, code, ""))
    dept_rows = _assign_cardinalities(dept_resolved, "departamentos_a_ine", _row)

    # 2. municipios_a_ine (composite "<departamento>|<municipio>" key preserves homonyms)
    mun_resolved: list[tuple[str, str, str]] = []
    for raw_d, raw_m in sorted(raw_mun_prov.keys()):
        src = f"{raw_d}|{raw_m}"
        origins = raw_mun_prov[(raw_d, raw_m)]
        # Strictly scoped: c03030521 places es_agregado=true departmental totals in municipio with dept=NULL.
        if raw_d == "" and raw_m in ("Cochabamba", "Oruro", "Potosí", "Tarija"):
            bad_origins = sorted(o for o in origins if o[0] != "c03030521" or o[2] is not True)
            if bad_origins:
                raise FailFastError(
                    code="UNSCOPED_NULL_DEPT_MUNICIPIO",
                    file="datos/",
                    expected="c03030521 with es_agregado=true for null-department departmental totals",
                    observed={"source_code": src, "origins": bad_origins},
                )
            mun_resolved.append((src, "", RULE_1A0))
            continue
        if raw_m.lower() == "total":
            bad_origins = sorted(
                o
                for o in origins
                if not (
                    o[2] is True
                    or (o[0] in MODEL_TOTAL_CODES and raw_m == "total" and raw_d in MODEL_TOTAL_DEPTS)
                )
            )
            if bad_origins:
                raise FailFastError(
                    code="UNSCOPED_TOTAL_MUNICIPIO",
                    file="datos/",
                    expected="es_agregado=true or audited model transferencias total row",
                    observed={"source_code": src, "origins": bad_origins},
                )
            mun_resolved.append((src, "", RULE_1A0))
            continue
        cd = dept_by_norm.get(normalize_token(raw_d))
        if cd is None:
            raise FailFastError(
                code="UNMAPPED_MUNICIPIO_DEPT",
                file="datos/",
                expected="known department for municipio row",
                observed={"departamento": raw_d, "municipio": raw_m, "origins": sorted(origins)},
            )
        m_norm = normalize_token(raw_m)
        if (cd, m_norm) in MUNICIPIO_OVERRIDES:
            tc, rref = MUNICIPIO_OVERRIDES[(cd, m_norm)]
            mun_resolved.append((src, tc, rref))
            continue
        hits = mun_by_dept_norm.get((cd, m_norm), set())
        if len(hits) == 1:
            tc = next(iter(hits))
            mun_resolved.append((src, tc, ""))
            continue
        raise FailFastError(
            code="UNMAPPED_MUNICIPIO" if len(hits) == 0 else "AMBIGUOUS_MUNICIPIO",
            file="datos/",
            expected="unique ine-dpa 6-digit municipio match inside department",
            observed={"departamento": raw_d, "dept_ine": cd, "municipio": raw_m, "norm": m_norm, "hits": sorted(hits)},
        )
    mun_rows = _assign_cardinalities(mun_resolved, "municipios_a_ine", _row)

    # 3. provincias_a_ine (composite "<departamento>|<provincia>" key preserves homonyms like Cercado)
    prov_resolved: list[tuple[str, str, str]] = []
    for raw_d, raw_p in sorted(raw_prov_pairs):
        src = f"{raw_d}|{raw_p}"
        cd = dept_by_norm.get(normalize_token(raw_d))
        if cd is None:
            raise FailFastError(
                code="UNMAPPED_PROVINCIA_DEPT",
                file="datos/",
                expected="known department for provincia row",
                observed={"departamento": raw_d, "provincia": raw_p},
            )
        p_norm = normalize_token(raw_p)
        if (cd, p_norm) in PROVINCIA_OVERRIDES:
            prov_resolved.append((src, PROVINCIA_OVERRIDES[(cd, p_norm)], ""))
            continue
        hits = prov_by_dept_norm.get((cd, p_norm), set())
        if len(hits) == 1:
            prov_resolved.append((src, next(iter(hits)), ""))
            continue
        raise FailFastError(
            code="UNMAPPED_PROVINCIA" if len(hits) == 0 else "AMBIGUOUS_PROVINCIA",
            file="datos/",
            expected="unique ine-dpa 4-digit provincia match inside department",
            observed={"departamento": raw_d, "dept_ine": cd, "provincia": raw_p, "norm": p_norm, "hits": sorted(hits)},
        )
    prov_rows = _assign_cardinalities(prov_resolved, "provincias_a_ine", _row)

    # 4. ciudades_a_ine
    city_resolved: list[tuple[str, str, str]] = []
    for raw in sorted(raw_cities):
        if raw not in CIUDAD_MAP:
            raise FailFastError(
                code="UNMAPPED_CIUDAD",
                file="datos/",
                expected="explicit CIUDAD_MAP entry",
                observed=raw,
            )
        tc, _, rref = CIUDAD_MAP[raw]
        city_resolved.append((raw, tc, rref))
    city_rows = _assign_cardinalities(city_resolved, "ciudades_a_ine", _row)

    # 5. paises_estandar
    pais_resolved: list[tuple[str, str, str]] = []
    for raw in sorted(raw_paises):
        if raw not in PAIS_MAP:
            raise FailFastError(
                code="UNMAPPED_PAIS",
                file="datos/",
                expected="explicit PAIS_MAP entry",
                observed=raw,
            )
        tc, rref = PAIS_MAP[raw]
        pais_resolved.append((raw, tc, rref))
    pais_rows = _assign_cardinalities(pais_resolved, "paises_estandar", _row)

    # 6. lugares_a_ine (composite "<codigo>/<recurso>|<lugar>" prevents multi-table collisions)
    lugar_resolved: list[tuple[str, str, str]] = []
    for codigo, res_name, raw_l in sorted(raw_lugares):
        src = f"{codigo}/{res_name}|{raw_l}"
        if raw_l in LUGAR_NON_GEO:
            lugar_resolved.append((src, "", RULE_1A0))
            continue
        if (codigo, res_name) == ("c03060401", "por_ciudad"):
            if raw_l not in LUGAR_CITY_MAP:
                raise FailFastError(
                    code="UNMAPPED_LUGAR",
                    file="datos/",
                    expected="LUGAR_CITY_MAP 6-digit city code or LUGAR_NON_GEO for c03060401/por_ciudad",
                    observed={"codigo": codigo, "recurso": res_name, "lugar": raw_l},
                )
            lugar_resolved.append((src, LUGAR_CITY_MAP[raw_l], ""))
            continue
        if raw_l in LUGAR_DEPT_CITY_EXCEPTIONS:
            lugar_resolved.append((src, LUGAR_DEPT_CITY_EXCEPTIONS[raw_l], ""))
            continue
        cd = dept_by_norm.get(normalize_token(raw_l))
        if cd is not None:
            lugar_resolved.append((src, cd, ""))
            continue
        raise FailFastError(
            code="UNMAPPED_LUGAR",
            file="datos/",
            expected="ine-dpa department, LUGAR_DEPT_CITY_EXCEPTIONS, or LUGAR_NON_GEO",
            observed={"codigo": codigo, "recurso": res_name, "lugar": raw_l},
        )
    lugar_rows = _assign_cardinalities(lugar_resolved, "lugares_a_ine", _row)

    return {
        "departamentos_a_ine": dept_rows,
        "municipios_a_ine": mun_rows,
        "provincias_a_ine": prov_rows,
        "ciudades_a_ine": city_rows,
        "paises_estandar": pais_rows,
        "lugares_a_ine": lugar_rows,
    }


def crosswalk_stats(rows: list[dict[str, str]]) -> dict[str, Any]:
    counts: dict[str, int] = {}
    for r in rows:
        c = r["cardinality"]
        counts[c] = counts.get(c, 0) + 1
    return {
        "total": len(rows),
        "by_cardinality": dict(sorted(counts.items())),
        "distinct_targets": len({r["target_code"] for r in rows if r["target_code"]}),
    }
