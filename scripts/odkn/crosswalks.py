"""Deterministic, zero-fallback XKOS crosswalk builders against datos-bo/ine-dpa."""

from __future__ import annotations

import pathlib
import re
import unicodedata
from typing import Any

import duckdb

from scripts.odkn.contracts import VerifiedDatos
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
RULE_PAIS = "/rules/normalizacion_paises.md"

FORMULA_PREFIXES = ("=", "+", "@", "\t", "\r")


def normalize_token(value: str) -> str:
    """Deterministic ASCII-folded token used strictly for dictionary lookup."""
    s = unicodedata.normalize("NFKD", value.strip())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = re.sub(r"[_/\-.,;:\"'()´`’]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def assert_safe_csv_cell(value: str, file_label: str) -> None:
    if value and (
        value[0] in FORMULA_PREFIXES or (value[0] == "-" and not value[1:].replace(".", "").isdigit())
    ):
        raise FailFastError(
            code="CSV_FORMULA_INJECTION",
            file=file_label,
            expected="cell without formula-injection prefix",
            observed=value,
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
PAIS_MAP: dict[str, tuple[str, str, str]] = {
    "Alemania": ("DEU", "1:1", ""),
    "Argentina": ("ARG", "1:1", ""),
    "Australia": ("AUS", "1:1", ""),
    "Bolivia (Reimportaciones)": ("BOL", "N:1", RULE_PAIS),
    "Brasil": ("BRA", "1:1", ""),
    "Bélgica": ("BEL", "1:1", ""),
    "Canadá": ("CAN", "1:1", ""),
    "Chile": ("CHL", "1:1", ""),
    "China": ("CHN", "1:1", ""),
    "Colombia": ("COL", "1:1", ""),
    "Corea (Sur), República de": ("KOR", "N:1", RULE_PAIS),
    "Corea del Sur": ("KOR", "N:1", RULE_PAIS),
    "Ecuador": ("ECU", "1:1", ""),
    "España": ("ESP", "1:1", ""),
    "Estados Unidos": ("USA", "1:1", ""),
    "Francia": ("FRA", "1:1", ""),
    "Holanda": ("NLD", "N:1", RULE_PAIS),
    "Inglaterra": ("GBR", "N:1", RULE_PAIS),
    "Italia": ("ITA", "1:1", ""),
    "Japón": ("JPN", "1:1", ""),
    "México": ("MEX", "1:1", ""),
    "Paraguay": ("PRY", "1:1", ""),
    "Paíaes Bajos (Holanda)": ("NLD", "N:1", RULE_PAIS),
    "Países Bajos": ("NLD", "N:1", RULE_PAIS),
    "Países Bajos (Holanda)": ("NLD", "N:1", RULE_PAIS),
    "Perú": ("PER", "1:1", ""),
    "Reino Unido": ("GBR", "N:1", RULE_PAIS),
    "Suecia": ("SWE", "1:1", ""),
    "Suiza": ("CHE", "1:1", ""),
    "Uruguay": ("URY", "1:1", ""),
    "Venezuela": ("VEN", "1:1", ""),
    # 13 trade blocs / residuals / totals -> explicit 1:0
    "COMUNIDAD ANDINA": ("", "1:0", RULE_1A0),
    "EFECTOS PERSONALES": ("", "1:0", RULE_1A0),
    "MERCOSUR": ("", "1:0", RULE_1A0),
    "NAFTA": ("", "1:0", RULE_1A0),
    "REEXPORTACIONES": ("", "1:0", RULE_1A0),
    "RESTO DEL MUNDO": ("", "1:0", RULE_1A0),
    "Resto": ("", "1:0", RULE_1A0),
    "Resto de Países": ("", "1:0", RULE_1A0),
    "Resto de los países": ("", "1:0", RULE_1A0),
    "SUB-TOTAL": ("", "1:0", RULE_1A0),
    "TOTAL VALOR OFICIAL": ("", "1:0", RULE_1A0),
    "Total": ("", "1:0", RULE_1A0),
    "UNIÓN EUROPEA": ("", "1:0", RULE_1A0),
}

# Audited (dept_ine, normalized_municipio) -> 6-digit INE code for source typos,
# AIOC/TIOC renamings, abbreviated/combined capital names, and snake_case variants.
MUNICIPIO_OVERRIDES: dict[tuple[str, str], tuple[str, str]] = {
    # Beni (08)
    ("08", "aioc territorio indigena multietnico"): ("080901", RULE_1A0),
    ("08", "puerto guayaramerin"): ("080202", ""),
    ("08", "puerto rurrenabaque"): ("080304", ""),
    # Chuquisaca (01)
    ("01", "aioc huacaya"): ("011002", RULE_1A0),
    ("01", "camataqui c villa abecia"): ("010901", ""),
    ("01", "camataqui villa abecia"): ("010901", ""),
    ("01", "carreras"): ("010903", ""),
    ("01", "guarani chaqueno de huacaya"): ("011002", RULE_1A0),
    ("01", "san pablo huacareta"): ("010502", ""),
    ("01", "tarvita villa orias"): ("010202", ""),
    ("01", "tioc huacaya villa de huacaya"): ("011002", RULE_1A0),
    ("01", "villa alcala"): ("010404", ""),
    ("01", "villa azurduy"): ("010201", ""),
    ("01", "villa huacaya"): ("011002", RULE_1A0),
    ("01", "villa mojocoya"): ("010303", ""),
    ("01", "villamojocoya"): ("010303", ""),
    ("01", "villa vaca guzman muyupampa"): ("011001", ""),
    ("01", "villa zudanez tacopaya"): ("010301", ""),
    ("01", "villar"): ("010405", ""),
    # Cochabamba (03)
    ("03", "aioc raqaypampa"): ("031304", RULE_1A0),
    ("03", "anzaldo c villa de anzaldo"): ("030402", ""),
    ("03", "ayopaya c v de independencia"): ("030301", ""),
    ("03", "ayopaya villa independencia"): ("030301", ""),
    ("03", "independencia"): ("030301", ""),
    ("03", "cuchumuela c villa g villarroel"): ("031405", ""),
    ("03", "cuchumuela villa gualberto villarroel"): ("031405", ""),
    ("03", "punata c villa de punata"): ("031401", ""),
    ("03", "san benito c v j q mendoza"): ("031403", ""),
    ("03", "san benito villa jose quintin mendoza"): ("031403", ""),
    ("03", "san benito villa jose quintinmendoza"): ("031403", ""),
    ("03", "santibanez"): ("030702", RULE_1A0),
    # La Paz (02)
    ("02", "alto paz"): ("020105", ""),
    ("02", "asunta"): ("021105", ""),
    ("02", "carabuco"): ("020403", ""),
    ("02", "chulumani villa libertad"): ("021101", ""),
    ("02", "general juan jose perez charazani"): ("021601", ""),
    ("02", "irupana villa lanza"): ("021102", ""),
    ("02", "jesus machaca"): ("020806", ""),
    ("02", "licoma pampa"): ("021006", ""),
    ("02", "nazacara pacajes"): ("020307", ""),
    ("02", "paz"): ("020101", ""),
    ("02", "san andres machaca"): ("020805", ""),
    ("02", "san pedro curahuara"): ("021801", ""),
    ("02", "san pedro tiquina"): ("021702", ""),
    ("02", "santiago callapa"): ("020308", ""),
    ("02", "santiago huata"): ("020204", ""),
    ("02", "santiago machaca"): ("021901", ""),
    ("02", "sica sica villa aroma"): ("021301", ""),
    ("02", "tiawanacu"): ("020803", ""),
    ("02", "tito yupanqui parquipujio"): ("021703", ""),
    # Oruro (04)
    ("04", "aioc salinas"): ("040801", RULE_1A0),
    ("04", "aioc uru chipaya"): ("040903", RULE_1A0),
    ("04", "andamarca santiago andamarca"): ("041201", ""),
    ("04", "belen andamarca"): ("041202", ""),
    ("04", "choque cota"): ("040302", ""),
    ("04", "choro"): ("040103", ""),
    ("04", "cruz machacamarca"): ("040503", ""),
    ("04", "curahuara carangas"): ("040401", ""),
    ("04", "huayllamarca santiago huayllamarca"): ("041601", ""),
    ("04", "poopo c villa de poopo"): ("040601", ""),
    ("04", "poopo villa poopo"): ("040601", ""),
    ("04", "rivera"): ("041501", ""),
    ("04", "salinas"): ("040801", RULE_1A0),
    ("04", "salinas g mendoza"): ("040801", ""),
    ("04", "santiago huari"): ("041401", ""),
    ("04", "santuario quillacas"): ("040202", ""),
    ("04", "tioc salinas"): ("040801", RULE_1A0),
    ("04", "tioc uru chipaya"): ("040903", RULE_1A0),
    ("04", "yunguyo de litoral"): ("040504", ""),
    ("04", "yunguyo litoral"): ("040504", ""),
    # Pando (09)
    ("09", "eureka santos mercado"): ("090503", ""),
    ("09", "ingavi huamita"): ("090402", ""),
    ("09", "ingavi humaita"): ("090402", ""),
    ("09", "nacebe santa rosa del abuna"): ("090401", ""),
    ("09", "nuevo manoa nueva esperanza"): ("090501", ""),
    ("09", "puerto g moreno"): ("090301", ""),
    ("09", "santa rosa abuna"): ("090401", ""),
    ("09", "villa nueva 94 loma alta"): ("090502", ""),
    ("09", "villa nueva loma alta"): ("090502", ""),
    # Potosí (05)
    ("05", "acacio"): ("051302", ""),
    ("05", "aioc jatun ayllu yura"): ("051204", RULE_1A0),
    ("05", "belen de urmiri"): ("050104", ""),
    ("05", "chuquiuta ayllu jucumani"): ("050204", ""),
    ("05", "colcha k villa martin"): ("050901", ""),
    ("05", "colcha k villamartin"): ("050901", ""),
    ("05", "macha"): ("050405", ""),
    ("05", "puna villa talavera"): ("051101", ""),
    ("05", "sacaca villa sacaca"): ("050701", ""),
    ("05", "san antonio esmoruco"): ("051003", ""),
    ("05", "san pablo de lipez"): ("051001", ""),
    ("05", "san pablo lipez"): ("051001", ""),
    ("05", "san pedro buena vista"): ("050501", ""),
    ("05", "san pedro quemes"): ("050902", ""),
    ("05", "san perdro de macha"): ("050405", RULE_1A0),
    ("05", "tinguipaya c ing gabriel vera"): ("050102", ""),
    # Santa Cruz (07)
    ("07", "aioc charagua iyambae"): ("070702", RULE_1A0),
    ("07", "aioc kereimba iyaambae"): ("070705", RULE_1A0),
    ("07", "ascencion guarayos"): ("071501", ""),
    ("07", "ascension de guarayos"): ("071501", ""),
    ("07", "ascension guarayos"): ("071501", ""),
    ("07", "ayacucho c porongo"): ("070103", ""),
    ("07", "charagua iyambae"): ("070702", RULE_1A0),
    ("07", "charagua tioc iyambae"): ("070702", RULE_1A0),
    ("07", "general agustin saavedra"): ("071002", ""),
    ("07", "guardia"): ("070104", ""),
    ("07", "gutierrez tioc kereimba iyaambae"): ("070705", RULE_1A0),
    ("07", "kereimba iyaambae"): ("070705", RULE_1A0),
    ("07", "moro moro"): ("070803", ""),
    ("07", "porongo ayacucho"): ("070103", ""),
    ("07", "postrer valle"): ("070804", ""),
    ("07", "puente"): ("071503", ""),
    ("07", "san antonio lomerio"): ("071104", ""),
    ("07", "san ignacio san ignacio velasco"): ("070301", ""),
    ("07", "san miguel san miguel velasco"): ("070302", ""),
    ("07", "santa cruz sierra"): ("070101", ""),
    ("07", "santa rosa sara"): ("070602", ""),
    ("07", "torno"): ("070105", ""),
    # Tarija (06)
    ("06", "puente"): ("060502", ""),
    ("06", "uriondo concepcion"): ("060401", ""),
    ("06", "villamontes"): ("060303", ""),
}

# Audited (dept_ine, normalized_provincia) -> 4-digit INE province code.
PROVINCIA_OVERRIDES: dict[tuple[str, str], str] = {
    ("08", "tim"): "0809",
    ("01", "b boeto"): "0108",
    ("01", "h siles"): "0105",
    ("01", "j zudanez"): "0103",
    ("01", "j a de padilla"): "0104",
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

# Audited (codigo, lugar) -> target_code (dept 2-digit or city/muni 6-digit or 1:0).
LUGAR_NON_GEO: frozenset[str] = frozenset(
    {"consultorio", "domicilio", "total", "resto_urbano", "rural", "urbana", "bolivia", "exterior"}
)
LUGAR_CITY_MAP: dict[str, str] = {
    "cobija": "090101",
    "el_alto": "020105",
    "sucre": "010101",
    "trinidad": "080101",
}


def build_all_crosswalks(
    repo_root: pathlib.Path,
    datos: VerifiedDatos,
    ine_refs: dict[str, list[dict[str, str]]],
) -> dict[str, list[dict[str, str]]]:
    """Scan every Parquet resource in datos/ and produce strict 100%-coverage crosswalk rows."""
    # Build canonical lookup indexes strictly from verified ine-dpa refs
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

    con = duckdb.connect()
    raw_depts: set[str] = set()
    raw_cities: set[str] = set()
    raw_paises: set[str] = set()
    raw_lugares: set[tuple[str, str]] = set()
    raw_mun_pairs: set[tuple[str, str]] = set()
    raw_prov_pairs: set[tuple[str, str]] = set()

    for cuadro in datos.cuadros:
        for res in cuadro.resources:
            pq = (repo_root / res.rel_path).as_posix()
            cols = [c[0] for c in res.duckdb_columns]
            if "departamento" in cols:
                for (v,) in con.execute(
                    f"SELECT DISTINCT departamento FROM '{pq}' WHERE departamento IS NOT NULL"
                ).fetchall():
                    raw_depts.add(str(v))
            if "ciudad" in cols:
                for (v,) in con.execute(
                    f"SELECT DISTINCT ciudad FROM '{pq}' WHERE ciudad IS NOT NULL"
                ).fetchall():
                    raw_cities.add(str(v))
            if "pais" in cols:
                for (v,) in con.execute(
                    f"SELECT DISTINCT pais FROM '{pq}' WHERE pais IS NOT NULL"
                ).fetchall():
                    raw_paises.add(str(v))
            if "lugar" in cols:
                for (v,) in con.execute(
                    f"SELECT DISTINCT lugar FROM '{pq}' WHERE lugar IS NOT NULL"
                ).fetchall():
                    raw_lugares.add((res.codigo, str(v)))
            if "municipio" in cols:
                d_expr = "COALESCE(departamento, '')" if "departamento" in cols else "''"
                for d, m in con.execute(
                    f"SELECT DISTINCT {d_expr}, municipio FROM '{pq}' WHERE municipio IS NOT NULL"
                ).fetchall():
                    raw_mun_pairs.add((str(d), str(m)))
            if "provincia" in cols:
                d_expr = "COALESCE(departamento, '')" if "departamento" in cols else "''"
                for d, p in con.execute(
                    f"SELECT DISTINCT {d_expr}, provincia FROM '{pq}' WHERE provincia IS NOT NULL"
                ).fetchall():
                    raw_prov_pairs.add((str(d), str(p)))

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
    dept_rows: list[dict[str, str]] = []
    for raw in sorted(raw_depts):
        if raw in DEPARTAMENTO_1A0:
            dept_rows.append(_row(raw, "", "1:0", RULE_1A0, "departamentos_a_ine"))
            continue
        code = dept_by_norm.get(normalize_token(raw))
        if code is None or code not in dept_ine_codes:
            raise FailFastError(
                code="UNMAPPED_DEPARTAMENTO",
                file="datos/",
                expected="canonical ine-dpa department or explicit DEPARTAMENTO_1A0 entry",
                observed=raw,
            )
        dept_rows.append(_row(raw, code, "1:1", "", "departamentos_a_ine"))

    # 2. municipios_a_ine (composite "<departamento>|<municipio>" key preserves homonyms)
    # Count how many distinct composite source_codes map to each target_code for accurate 1:1 vs N:1
    mun_resolved: list[tuple[str, str, str]] = []  # (src, tgt, rule_ref)
    for raw_d, raw_m in sorted(raw_mun_pairs):
        src = f"{raw_d}|{raw_m}"
        # c03030521 places es_agregado=true departmental totals in municipio with dept=NULL
        if raw_d == "" and raw_m in ("Cochabamba", "Oruro", "Potosí", "Tarija"):
            mun_resolved.append((src, "", RULE_1A0))
            continue
        if raw_m.strip().lower() == "total":
            mun_resolved.append((src, "", RULE_1A0))
            continue
        cd = dept_by_norm.get(normalize_token(raw_d))
        if cd is None:
            raise FailFastError(
                code="UNMAPPED_MUNICIPIO_DEPT",
                file="datos/",
                expected="known department for municipio row",
                observed={"departamento": raw_d, "municipio": raw_m},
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

    mun_tgt_counts: dict[str, int] = {}
    for _, tc, _ in mun_resolved:
        if tc:
            mun_tgt_counts[tc] = mun_tgt_counts.get(tc, 0) + 1
    mun_rows: list[dict[str, str]] = []
    for src, tc, rref in mun_resolved:
        if not tc:
            card = "1:0"
        elif mun_tgt_counts[tc] > 1:
            card = "N:1"
        else:
            card = "1:1"
        mun_rows.append(_row(src, tc, card, rref, "municipios_a_ine"))

    # 3. provincias_a_ine (composite "<departamento>|<provincia>" key preserves homonyms like Cercado)
    prov_resolved: list[tuple[str, str]] = []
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
            prov_resolved.append((src, PROVINCIA_OVERRIDES[(cd, p_norm)]))
            continue
        hits = prov_by_dept_norm.get((cd, p_norm), set())
        if len(hits) == 1:
            prov_resolved.append((src, next(iter(hits))))
            continue
        raise FailFastError(
            code="UNMAPPED_PROVINCIA" if len(hits) == 0 else "AMBIGUOUS_PROVINCIA",
            file="datos/",
            expected="unique ine-dpa 4-digit provincia match inside department",
            observed={"departamento": raw_d, "dept_ine": cd, "provincia": raw_p, "norm": p_norm, "hits": sorted(hits)},
        )
    prov_tgt_counts: dict[str, int] = {}
    for _, tc in prov_resolved:
        prov_tgt_counts[tc] = prov_tgt_counts.get(tc, 0) + 1
    prov_rows = [
        _row(src, tc, "N:1" if prov_tgt_counts[tc] > 1 else "1:1", "", "provincias_a_ine")
        for src, tc in prov_resolved
    ]

    # 4. ciudades_a_ine
    city_rows: list[dict[str, str]] = []
    for raw in sorted(raw_cities):
        if raw not in CIUDAD_MAP:
            raise FailFastError(
                code="UNMAPPED_CIUDAD",
                file="datos/",
                expected="explicit CIUDAD_MAP entry",
                observed=raw,
            )
        tc, card, rref = CIUDAD_MAP[raw]
        city_rows.append(_row(raw, tc, card, rref, "ciudades_a_ine"))

    # 5. paises_estandar
    pais_rows: list[dict[str, str]] = []
    for raw in sorted(raw_paises):
        if raw not in PAIS_MAP:
            raise FailFastError(
                code="UNMAPPED_PAIS",
                file="datos/",
                expected="explicit PAIS_MAP entry",
                observed=raw,
            )
        tc, card, rref = PAIS_MAP[raw]
        pais_rows.append(_row(raw, tc, card, rref, "paises_estandar"))

    # 6. lugares_a_ine (composite "<codigo>|<lugar>")
    lugar_resolved: list[tuple[str, str, str]] = []
    for codigo, raw_l in sorted(raw_lugares):
        src = f"{codigo}|{raw_l}"
        if raw_l in LUGAR_NON_GEO:
            lugar_resolved.append((src, "", RULE_1A0))
            continue
        if raw_l in LUGAR_CITY_MAP:
            lugar_resolved.append((src, LUGAR_CITY_MAP[raw_l], ""))
            continue
        cd = dept_by_norm.get(normalize_token(raw_l))
        if cd is not None:
            lugar_resolved.append((src, cd, ""))
            continue
        raise FailFastError(
            code="UNMAPPED_LUGAR",
            file="datos/",
            expected="ine-dpa department, LUGAR_CITY_MAP, or LUGAR_NON_GEO",
            observed={"codigo": codigo, "lugar": raw_l},
        )
    lugar_tgt_counts: dict[str, int] = {}
    for _, tc, _ in lugar_resolved:
        if tc:
            lugar_tgt_counts[tc] = lugar_tgt_counts.get(tc, 0) + 1
    lugar_rows = [
        _row(
            src,
            tc,
            "1:0" if not tc else ("N:1" if lugar_tgt_counts[tc] > 1 else "1:1"),
            rref,
            "lugares_a_ine",
        )
        for src, tc, rref in lugar_resolved
    ]

    # Wait: verify departamentos_a_ine cardinalities accurately (Title Case + snake_case both map to same INE code -> N:1!)
    dept_tgt_counts: dict[str, int] = {}
    for r in dept_rows:
        if r["target_code"]:
            dept_tgt_counts[r["target_code"]] = dept_tgt_counts.get(r["target_code"], 0) + 1
    for r in dept_rows:
        if r["target_code"] and dept_tgt_counts[r["target_code"]] > 1:
            r["cardinality"] = "N:1"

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
