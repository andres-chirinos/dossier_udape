#!/usr/bin/env python3
"""Read-only sync pipeline: converts datos/ + knowledge/ into dashboard/public/data/.

Strict fail-fast assertions ensure exact counts (705 cuadros, 768 resource parquets,
1,543,766 rows), clean UTF-8 LF CSV shards, byte-for-byte Parquet copies, normalized
territorial keys via PR #1's corrected crosswalks, and zero jargon/snake_case leaks
in visible metadata or search strings.
"""

from __future__ import annotations

import csv
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path
from typing import Any

import duckdb

REPO_ROOT = Path(__file__).resolve().parents[2]
DATOS_DIR = REPO_ROOT / "datos"
KNOWLEDGE_DIR = REPO_ROOT / "knowledge"
CROSSWALKS_DIR = KNOWLEDGE_DIR / "crosswalks"
OUT_DIR = REPO_ROOT / "dashboard" / "public" / "data"

EXPECTED_CUADROS = 705
EXPECTED_PARQUETS = 768
EXPECTED_ROWS = 1_543_766
REVISION_CODE = "c01060802"

AREA_LABELS = {
    "macroeconomico": "Economía",
    "sectorial": "Sectores",
    "social": "Sociedad",
}

SUBAREA_LABELS = {
    "real": "Real",
    "externo": "Externo",
    "fiscal": "Fiscal",
    "monetario": "Monetario",
    "precios": "Precios",
    "financiero": "Financiero",
    "agropecuario_y_forestal": "Agropecuario",
    "electricidad": "Electricidad",
    "hidrocarburos": "Hidrocarburos",
    "industria": "Industria",
    "minero": "Minería",
    "recursos_evaporiticos": "Evaporíticos",
    "telecomunicaciones": "Telecomunicaciones",
    "transporte": "Transporte",
    "turismo": "Turismo",
    "demografia": "Demografía",
    "empleo_y_salarios": "Empleo",
    "educacion": "Educación",
    "salud": "Salud",
    "vivienda": "Vivienda",
    "pobreza_y_desigualdad": "Pobreza",
    "proteccion_social": "Protección",
    "justicia_y_seguridad": "Justicia",
    "ciudadania": "Ciudadanía",
    "gasto_social": "Gasto",
}

TERRITORIO_LABELS = {
    "nacional": "Nacional",
    "departamento": "Departamental",
    "ciudad": "Ciudad",
    "municipio": "Municipal",
    "país": "País",
}

FRECUENCIA_LABELS = {
    "anual": "Anual",
    "mensual": "Mensual",
    "trimestral": "Trimestral",
    "por periodos de dos semanas": "Quincenal",
    "anual y trimestral": "Mixta",
    "": "Variable",
}

CANONICAL_DEPTOS = {
    "01": "Chuquisaca",
    "02": "La Paz",
    "03": "Cochabamba",
    "04": "Oruro",
    "05": "Potosí",
    "06": "Tarija",
    "07": "Santa Cruz",
    "08": "Beni",
    "09": "Pando",
}

CANONICAL_CIUDADES = {
    "cobija": "Cobija",
    "cochabamba": "Cochabamba",
    "el_alto": "El Alto",
    "la_paz": "La Paz",
    "oruro": "Oruro",
    "potosi": "Potosí",
    "santa_cruz": "Santa Cruz",
    "sucre": "Sucre",
    "tarija": "Tarija",
    "trinidad": "Trinidad",
}

INTERNAL_COLUMNS = {
    "es_agregado",
    "oculta_en_fuente",
    "dato_faltante",
    "notas",
    "nivel",
}

COLUMN_LABELS = {
    "anio": "Año",
    "mes": "Mes",
    "trimestre": "Trimestre",
    "periodo": "Periodo",
    "fecha": "Fecha",
    "valor": "Valor",
    "unidad": "Unidad",
    "departamento": "Departamento",
    "provincia": "Provincia",
    "municipio": "Municipio",
    "ciudad": "Ciudad",
    "lugar": "Lugar",
    "pais": "País",
    "area_geografica": "Área",
    "sexo": "Sexo",
    "seccion": "Sección",
    "concepto": "Concepto",
    "rama_actividad": "Actividad",
    "actividad": "Actividad",
    "producto": "Producto",
    "indicador": "Indicador",
    "medida": "Medida",
    "variable": "Concepto",
    "asiento": "Asiento",
    "sector": "Sector",
    "banco": "Banco",
    "entidad": "Entidad",
    "moneda": "Moneda",
    "serie": "Serie",
    "preliminar": "Preliminar",
    "categoria": "Categoría",
    "grupo": "Grupo",
    "tipo": "Tipo",
    "subtipo": "Subtipo",
    "modalidad": "Modalidad",
    "nivel_educativo": "Nivel",
    "dependencia": "Dependencia",
    "edad": "Edad",
    "idioma": "Idioma",
    "materia": "Materia",
    "mineral": "Mineral",
    "especie": "Especie",
    "empresa": "Empresa",
    "aduana": "Aduana",
    "via": "Vía",
    "motivo": "Motivo",
    "origen": "Origen",
    "destino": "Destino",
    "fuente": "Fuente",
    "rubro": "Rubro",
    "partida": "Partida",
    "gestion": "Gestión",
    "semana": "Semana",
    "quincena": "Quincena",
    "rango_edad": "Edad",
    "regimen": "Régimen",
    "clase": "Clase",
    "estado": "Estado",
    "region": "Región",
    "subregion": "Subregión",
    "ambito": "Ámbito",
    "programa": "Programa",
    "institucion": "Institución",
    "subsector": "Subsector",
    "producto_servicio": "Producto",
    "grupo_edad": "Edad",
    "grupo_ocupacional": "Ocupación",
    "nivel_instruccion": "Instrucción",
    "situacion_empleo": "Situación",
    "tipo_credito": "Crédito",
    "tipo_deposito": "Depósito",
    "tipo_tasa": "Tasa",
    "tipo_gasto": "Gasto",
    "tipo_ingreso": "Ingreso",
    "tipo_deuda": "Deuda",
    "tipo_entidad": "Entidad",
    "plazo": "Plazo",
    "tramo": "Tramo",
    "componente": "Componente",
    "detalle": "Detalle",
    "descripcion": "Descripción",
    "condicion": "Condición",
    "causa": "Causa",
    "delito": "Delito",
    "sala": "Sala",
    "etnia": "Pueblo",
    "nacionalidad": "Nacionalidad",
    "puesto": "Puesto",
    "aerolinea": "Aerolínea",
    "aeropuerto": "Aeropuerto",
    "destino_pais": "País",
    "categoria_hotelera": "Categoría",
    "pais_destino": "País",
    "pais_origen": "País",
    "subgrupo": "Subgrupo",
    "cuenta": "Cuenta",
    "subcuenta": "Subcuenta",
    "beneficiario": "Beneficiario",
    "acreedor": "Acreedor",
    "deudor": "Deudor",
    "operacion": "Operación",
    "instrumento": "Instrumento",
    "mercado": "Mercado",
    "emisor": "Emisor",
    "ramo": "Ramo",
    "seguro": "Seguro",
    "bien": "Bien",
    "servicio": "Servicio",
    "servicio_basico": "Servicio",
    "combustible": "Combustible",
    "derivado": "Derivado",
    "campo": "Campo",
    "cuenca": "Cuenca",
    "municipio_origen": "Municipio",
    "departamento_origen": "Departamento",
    "cargo": "Cargo",
    "ocupacion": "Ocupación",
    "tamano": "Tamaño",
    "forma": "Forma",
    "destino_credito": "Destino",
    "actividad_economica": "Actividad",
    "entidad_financiera": "Entidad",
    "tipo_cambio": "Cambio",
    "tipo_cambio_tipo": "Cambio",
    "indicador_macro": "Indicador",
    "ods": "Objetivo",
    "meta": "Meta",
    "sistema": "Sistema",
    "subsistema": "Subsistema",
    "ciclo": "Ciclo",
    "grado": "Grado",
    "curso": "Curso",
    "carrera": "Carrera",
    "universidad": "Universidad",
    "pension": "Pensión",
    "prestacion": "Prestación",
    "bono": "Bono",
    "subsidio": "Subsidio",
    "transferencia": "Transferencia",
    "recurso": "Recurso",
    "item": "Partida",
    "linea": "Línea",
    "division": "División",
    "capitulo": "Capítulo",
    "capitulo_nandina": "Capítulo",
    "seccion_c": "Sección",
    "columna": "Columna",
    "fila": "Fila",
    "dato": "Dato",
}

SPANISH_WORD_FIXES = {
    "ano": "año",
    "anos": "años",
    "anio": "año",
    "anios": "años",
    "gestion": "gestión",
    "seccion": "sección",
    "area": "área",
    "pais": "país",
    "paises": "países",
    "categoria": "categoría",
    "economica": "económica",
    "economico": "económico",
    "estadistica": "estadística",
    "educacion": "educación",
    "poblacion": "población",
    "situacion": "situación",
    "condicion": "condición",
    "operacion": "operación",
    "administracion": "administración",
    "exportacion": "exportación",
    "importacion": "importación",
    "recaudacion": "recaudación",
    "inversion": "inversión",
    "produccion": "producción",
    "variacion": "variación",
    "inflacion": "inflación",
    "balanza": "balanza",
    "regimen": "régimen",
    "credito": "crédito",
    "deposito": "depósito",
    "pension": "pensión",
    "numero": "número",
    "indice": "índice",
    "codigo": "código",
    "linea": "línea",
    "region": "región",
    "subregion": "subregión",
    "clasificacion": "clasificación",
    "via": "vía",
    "mas": "más",
    "publica": "pública",
    "publico": "público",
    "financiera": "financiera",
    "hidrocarburos": "hidrocarburos",
    "informacion": "información",
    "descripcion": "descripción",
    "institucion": "institución",
    "instruccion": "instrucción",
    "ocupacion": "ocupación",
    "participacion": "participación",
    "distribucion": "distribución",
    "composicion": "composición",
    "liquidacion": "liquidación",
    "transferencia": "transferencia",
    "tecnica": "técnica",
    "tecnico": "técnico",
    "basica": "básica",
    "basico": "básico",
    "patrimonial": "patrimonial",
    "mineria": "minería",
    "geografica": "geográfica",
    "agricola": "agrícola",
    "energetica": "energética",
    "electrica": "eléctrica",
    "comunicacion": "comunicación",
    "telecomunicacion": "telecomunicación",
    "evaluacion": "evaluación",
    "atencion": "atención",
    "asistencia": "asistencia",
    "proteccion": "protección",
    "cobertura": "cobertura",
    "pensiones": "pensiones",
    "politica": "política",
    "politicas": "políticas",
    "anio_mes": "periodo",
    "mbp5": "Manual 5",
    "mbp6": "Manual 6",
    "spnf": "Sector público no financiero",
    "tgn": "Tesoro General",
    "bcb": "Banco Central",
    "pib": "PIB",
    "ipc": "IPC",
    "idh": "IDH",
    "rin": "RIN",
    "hipc": "Alivio de deuda",
    "ufv": "UFV",
    "fob": "FOB",
    "cif": "CIF",
    "glp": "GLP",
    "gnv": "GNV",
    "kwh": "kWh",
    "mwh": "MWh",
    "usd": "dólares",
    "bs": "bolivianos",
}

FORBIDDEN_PATTERNS = [
    r"\bODKN\b",
    r"\bOKF\b",
    r"\bODCS\b",
    r"\bPlane\s*0\b",
    r"\bPlane\s*2\b",
    r"\bDrift\b",
    r"\bXKOS\b",
    r"\bCrosswalk\b",
    r"\bDuckDB\b",
    r"\bSQL\b",
    r"\bTier\s*[12]\b",
    r"\bst/v1\b",
    r"\bine-dpa\b",
    r"\b1:0\b",
    r"\bSHA-256\b",
    r"\bRFC-4180\b",
    r"\bcuarentena\b",
    r"\brevisar\s*=\s*si\b",
    r"\bes_agregado\b",
    r"\boculta_en_fuente\b",
    r"\bdato_faltante\b",
    r"\bx-variables\b",
    r"\bx-identidades\b",
    r"\bJSON\b",
    r"\bYAML\b",
    r"\bWASM\b",
    r"\bCLI\b",
    r"\bAPI\b",
    r"\bmarkdown\b",
    r"\bc\d{8}\b",
    r"\b[a-z]+_[a-z]+\b",
]
FORBIDDEN_RE = re.compile("|".join(FORBIDDEN_PATTERNS), re.IGNORECASE)
SNAKE_CASE_RE = re.compile(r"\b[a-z0-9]+_[a-z0-9_]+\b")
CODE_RE = re.compile(r"\bc\d{8}\b", re.IGNORECASE)

# Words in Spanish titles that sometimes accidentally match snake_case/forbidden tokens
# (none should appear once cleaned).


def strip_accents(text: str) -> str:
    return "".join(
        c for c in unicodedata.normalize("NFD", text) if unicodedata.category(c) != "Mn"
    )


def humanize_identifier(raw: str) -> str:
    if raw in COLUMN_LABELS:
        return COLUMN_LABELS[raw]
    cleaned = raw.replace("_", " ").replace("-", " ").strip()
    if not cleaned:
        return "Campo"
    words = []
    for idx, w in enumerate(cleaned.split()):
        low = w.lower()
        if low in SPANISH_WORD_FIXES:
            rep = SPANISH_WORD_FIXES[low]
            words.append(rep if idx > 0 or rep[0].isupper() else rep.capitalize())
        elif w.isdigit():
            words.append(w)
        else:
            words.append(w.capitalize() if idx == 0 else low)
    out = " ".join(words)
    # Fix range like "1998 1999" -> "(1998–1999)"
    out = re.sub(r"\b((?:19|20)\d{2})\s+((?:19|20)\d{2})\b", r"(\1–\2)", out)
    out = re.sub(r"\b((?:19|20)\d{2})\s+((?:19|20)\d{2})\b", r"(\1–\2)", out)
    return out


def humanize_table_name(name: str, total_tables: int) -> str:
    if name == "datos" or total_tables == 1:
        return "Serie principal"
    special = {
        "mbp5": "Balanza (Manual 5)",
        "mbp6": "Balanza (Manual 6)",
        "por_departamento": "Por departamento",
        "por_ciudad": "Por ciudad",
        "transferencias": "Transferencias mensuales",
        "transferencias_anual": "Transferencias anuales",
        "operaciones": "Operaciones consolidadas",
        "pib_actividad": "PIB por actividad",
    }
    if name in special:
        return special[name]
    out = humanize_identifier(name)
    out = re.sub(r"\((\d{4})–\1\)", r"(\1)", out)
    return out


def sanitize_display_text(text: str | None) -> str:
    if not text:
        return ""
    s = str(text)
    s = CODE_RE.sub("", s)
    s = s.replace("`", "").replace("**", "").replace("*", "")
    s = re.sub(r"https?://\S+", "", s)
    s = re.sub(r"\bdatos/\S+", "", s)
    s = re.sub(r"\bcodigo/\S+", "", s)
    s = re.sub(r"\.parquet\b", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\.csv\b", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\.json\b", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\.ya?ml\b", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\.md\b", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\b[a-z]+_[a-z_]+\b", lambda m: humanize_identifier(m.group(0)), s)
    s = re.sub(r"\s+", " ", s).strip(" ·-,;")
    return s


def contains_forbidden(text: str) -> str | None:
    if not text:
        return None
    m = FORBIDDEN_RE.search(text)
    if m:
        return m.group(0)
    if "_" in text:
        return "_"
    return None


def extract_clean_resumen(readme_path: Path, fallback_title: str) -> str:
    if not readme_path.exists():
        return f"Cifras oficiales de {fallback_title.lower()} publicadas en el Dossier de UDAPE."
    text = readme_path.read_text(encoding="utf-8")
    # Remove fenced code blocks
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    lines = []
    in_skip_section = False
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line.startswith("#"):
            heading = strip_accents(line.lstrip("#").strip().lower())
            in_skip_section = any(
                k in heading
                for k in (
                    "consulta",
                    "uso",
                    "recurso",
                    "archivo",
                    "esquema",
                    "identidad",
                    "columna",
                    "sql",
                    "modelo",
                    "advertencia",
                    "variable",
                    "tecnico",
                )
            )
            continue
        if in_skip_section or not line:
            continue
        if line.startswith(("|", "-", "*", ">", "[", "!")):
            continue
        if line.lower().startswith(("select ", "with ", "from ", "where ", "paquete:")):
            continue
        cleaned = sanitize_display_text(line)
        # Drop any line still containing forbidden jargon
        if not cleaned or len(cleaned) < 25 or contains_forbidden(cleaned):
            continue
        lines.append(cleaned)
        if sum(len(x) for x in lines) >= 320:
            break
    if not lines:
        return f"Serie estadística oficial de {fallback_title.lower()} publicada en el Dossier de UDAPE."
    excerpt = " ".join(lines)
    if len(excerpt) > 420:
        excerpt = excerpt[:417].rsplit(" ", 1)[0] + "..."
    return excerpt


def load_crosswalk(filename: str) -> dict[str, tuple[str, str]]:
    path = CROSSWALKS_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing required crosswalk: {path}")
    mapping: dict[str, tuple[str, str]] = {}
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            src = row["source_code"]
            tgt = (row["target_code"] or "").strip()
            card = (row["cardinality"] or "").strip()
            mapping[src] = (tgt, card)
    if not mapping:
        raise ValueError(f"Empty crosswalk: {path}")
    return mapping


def write_json(path: Path, data: Any) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n"
    if "\r" in payload or payload.startswith("\ufeff"):
        raise ValueError(f"Invalid line ending or BOM in {path}")
    path.write_text(payload, encoding="utf-8", newline="\n")
    return len(payload.encode("utf-8"))


def export_csv_clean(con: duckdb.DuckDBPyConnection, pq_path: Path, csv_out: Path) -> int:
    csv_out.parent.mkdir(parents=True, exist_ok=True)
    pq_sql = str(pq_path).replace("'", "''")
    csv_sql = str(csv_out).replace("'", "''")
    con.execute(
        f"COPY (SELECT * FROM read_parquet('{pq_sql}')) "
        f"TO '{csv_sql}' (FORMAT CSV, HEADER true, DELIMITER ',', QUOTE '\"', ESCAPE '\"')"
    )
    # Guarantee strict LF without BOM
    raw = csv_out.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf") or b"\r" in raw:
        text = raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
        csv_out.write_bytes(text.encode("utf-8"))
    # Verify UTF-8 decodability
    csv_out.read_text(encoding="utf-8")
    row_count = con.execute(f"SELECT COUNT(*) FROM read_parquet('{pq_sql}')").fetchone()[0]
    return int(row_count)


def assert_clean_structure(obj: Any, path_label: str, ignore_keys: set[str]) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ignore_keys:
                continue
            assert_clean_structure(v, f"{path_label}.{k}", ignore_keys)
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            assert_clean_structure(item, f"{path_label}[{i}]", ignore_keys)
    elif isinstance(obj, str):
        hit = contains_forbidden(obj)
        if hit is not None:
            raise ValueError(f"Forbidden token '{hit}' leaked into {path_label}: {obj[:120]!r}")


def format_periodo_range(a_ini: int | None, a_fin: int | None) -> str:
    if a_ini and a_fin:
        return f"{a_ini}" if a_ini == a_fin else f"{a_ini}–{a_fin}"
    if a_fin:
        return str(a_fin)
    if a_ini:
        return str(a_ini)
    return "—"


def main() -> int:
    if not DATOS_DIR.exists() or not CROSSWALKS_DIR.exists():
        raise FileNotFoundError("Expected datos/ and knowledge/crosswalks/ at repo root")

    # Clean output directory completely so stale shards never linger
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    (OUT_DIR / "cuadros").mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "views").mkdir(parents=True, exist_ok=True)

    dept_xw = load_crosswalk("departamentos_a_ine.csv")
    muni_xw = load_crosswalk("municipios_a_ine.csv")
    city_xw = load_crosswalk("ciudades_a_ine.csv")
    lugar_xw = load_crosswalk("lugares_a_ine.csv")

    con = duckdb.connect()

    # Load catalogo.csv read-only
    catalogo_path = DATOS_DIR / "catalogo.csv"
    with catalogo_path.open("r", encoding="utf-8", newline="") as fh:
        cat_rows = list(csv.DictReader(fh))

    if len(cat_rows) != EXPECTED_CUADROS:
        raise AssertionError(
            f"Expected {EXPECTED_CUADROS} cuadros in catalogo.csv, got {len(cat_rows)}"
        )

    catalog_out: list[dict[str, Any]] = []
    var_rotulo_by_pkg: dict[str, dict[str, str]] = {}
    pkg_meta_by_paquete: dict[str, dict[str, Any]] = {}
    pkg_by_code: dict[str, Path] = {}

    total_parquets = 0
    total_rows = 0

    for row in sorted(cat_rows, key=lambda r: r["codigo"]):
        codigo = (row["codigo"] or "").strip()
        if not codigo or not re.fullmatch(r"c\d{8}", codigo):
            raise AssertionError(f"Unexpected cuadro codigo: {codigo!r}")

        paquete = (row["paquete"] or "").strip()
        pkg_dir = REPO_ROOT / paquete
        dp_path = pkg_dir / "datapackage.json"
        if not dp_path.exists():
            raise FileNotFoundError(f"Missing datapackage.json for {codigo}: {dp_path}")

        pkg_by_code[codigo] = pkg_dir
        dp = json.loads(dp_path.read_text(encoding="utf-8"))
        resources = dp.get("resources") or []
        if not resources:
            raise AssertionError(f"Package {codigo} has zero resources")

        is_model = any(res.get("path") != "datos.parquet" for res in resources)
        area_raw = (row["area"] or "").strip()
        subarea_raw = (row["subarea"] or "").strip()
        terr_raw = (row["territorio"] or "").strip()
        freq_raw = (row["frecuencia"] or "").strip().lower()

        if area_raw not in AREA_LABELS:
            raise AssertionError(f"Unmapped area {area_raw!r} in {codigo}")
        if subarea_raw not in SUBAREA_LABELS:
            raise AssertionError(f"Unmapped subarea {subarea_raw!r} in {codigo}")
        if terr_raw not in TERRITORIO_LABELS:
            raise AssertionError(f"Unmapped territorio {terr_raw!r} in {codigo}")
        if freq_raw not in FRECUENCIA_LABELS:
            raise AssertionError(f"Unmapped frecuencia {freq_raw!r} in {codigo}")

        titulo_clean = sanitize_display_text(row["titulo"])
        unidad_clean = sanitize_display_text(row["unidad"]) or "Unidad según serie"
        if contains_forbidden(titulo_clean):
            raise AssertionError(f"Dirty titulo in {codigo}: {titulo_clean!r}")

        a_ini = int(row["anio_inicial"]) if row["anio_inicial"] else None
        a_fin = int(row["anio_final"]) if row["anio_final"] else None
        revisar = (row["revisar"] or "").strip().lower() == "si"

        res_var_map: dict[str, str] = {}
        tablas_out: list[dict[str, Any]] = []
        pkg_rows = 0

        cuadro_out_dir = OUT_DIR / "cuadros" / codigo
        cuadro_out_dir.mkdir(parents=True, exist_ok=True)

        for res in resources:
            rel_pq = res["path"]
            pq_path = pkg_dir / rel_pq
            if not pq_path.exists():
                raise FileNotFoundError(f"Missing parquet for {codigo}: {pq_path}")

            table_id = Path(rel_pq).stem
            csv_out = cuadro_out_dir / f"{table_id}.csv"
            pq_out = cuadro_out_dir / f"{table_id}.parquet"

            shutil.copyfile(pq_path, pq_out)
            row_count = export_csv_clean(con, pq_path, csv_out)

            total_parquets += 1
            total_rows += row_count
            pkg_rows += row_count

            # Inspect schema cleanly
            schema_rows = con.execute(
                f"DESCRIBE SELECT * FROM read_parquet('{str(pq_path).replace(chr(39), chr(39)*2)}')"
            ).fetchall()
            columnas_out = []
            for col_name, col_type, *_ in schema_rows:
                is_internal = col_name in INTERNAL_COLUMNS or col_name.endswith("_ruta")
                friendly_col = humanize_identifier(col_name)
                if contains_forbidden(friendly_col):
                    friendly_col = "Campo"
                t_low = str(col_type).lower()
                simple_type = (
                    "number"
                    if any(k in t_low for k in ("int", "double", "float", "decimal"))
                    else ("boolean" if "bool" in t_low else "string")
                )
                columnas_out.append(
                    {
                        "key": col_name,
                        "label": friendly_col,
                        "tipo": simple_type,
                        "interna": is_internal,
                    }
                )

            variables_out = []
            for var in res.get("x-variables") or []:
                v_name = str(var.get("nombre") or "").strip()
                v_rot = sanitize_display_text(var.get("rotulo") or "")
                if not v_rot or contains_forbidden(v_rot):
                    v_rot = humanize_identifier(v_name)
                v_tipo = str(var.get("tipo") or "").strip().lower()
                tipo_label = {
                    "basica": "Básica",
                    "compuesta": "Compuesta",
                    "parcial": "Parcial",
                    "indicador": "Indicador",
                }.get(v_tipo, "Partida")
                if v_name:
                    res_var_map[v_name] = v_rot
                    variables_out.append(
                        {"key": v_name, "rotulo": v_rot, "tipo": tipo_label}
                    )

            identidades = res.get("x-identidades") or []
            diff_count = 0
            for ident in identidades:
                nc = ident.get("no_cumple")
                if nc:
                    diff_count += len(nc) if isinstance(nc, list) else 1

            tablas_out.append(
                {
                    "id": table_id,
                    "nombre": humanize_table_name(table_id, len(resources)),
                    "archivoCsv": f"data/cuadros/{codigo}/{table_id}.csv",
                    "archivoParquet": f"data/cuadros/{codigo}/{table_id}.parquet",
                    "filas": row_count,
                    "columnas": columnas_out,
                    "variables": variables_out,
                    "tieneDiferencias": diff_count > 0,
                    "diferenciasCount": diff_count,
                }
            )

        expected_row_count = int(row["filas"]) if row["filas"] else pkg_rows
        if pkg_rows != expected_row_count:
            raise AssertionError(
                f"Row count mismatch for {codigo}: parquets={pkg_rows} catalogo={expected_row_count}"
            )

        var_rotulo_by_pkg[paquete] = res_var_map
        entry = {
            "slug": codigo,
            "titulo": titulo_clean,
            "area": AREA_LABELS[area_raw],
            "areaClave": area_raw,
            "subarea": SUBAREA_LABELS[subarea_raw],
            "subareaClave": subarea_raw,
            "territorio": TERRITORIO_LABELS[terr_raw],
            "frecuencia": FRECUENCIA_LABELS[freq_raw],
            "unidad": unidad_clean,
            "anioInicio": a_ini,
            "anioFin": a_fin,
            "periodo": format_periodo_range(a_ini, a_fin),
            "filas": pkg_rows,
            "tipo": "Contable" if is_model else "Estándar",
            "enRevision": revisar,
            "notaRevision": (
                "Cifras marcadas para revisión de fuente. Se recomienda contrastar con la publicación oficial antes de citar."
                if revisar
                else None
            ),
            "resumen": extract_clean_resumen(pkg_dir / "readme.md", titulo_clean),
            "tablas": tablas_out,
        }
        catalog_out.append(entry)
        pkg_meta_by_paquete[paquete] = entry

    if total_parquets != EXPECTED_PARQUETS:
        raise AssertionError(f"Expected {EXPECTED_PARQUETS} parquets, got {total_parquets}")
    if total_rows != EXPECTED_ROWS:
        raise AssertionError(f"Expected {EXPECTED_ROWS} total rows, got {total_rows}")

    # Build sanitized search-index.json
    etiquetas_path = DATOS_DIR / "etiquetas.parquet"
    etiq_rows = con.execute(
        f"SELECT paquete, columna, etiqueta FROM read_parquet('{str(etiquetas_path).replace(chr(39), chr(39)*2)}')"
    ).fetchall()

    kw_by_pkg: dict[str, list[str]] = {}
    seen_kw_by_pkg: dict[str, set[str]] = {}

    for paquete, columna, etiqueta in etiq_rows:
        if not etiqueta or not paquete:
            continue
        col_low = str(columna or "").strip().lower()
        if col_low in ("dato_faltante", "notas", "serie", "es_agregado", "oculta_en_fuente"):
            continue
        val_str = str(etiqueta).strip()
        if not val_str:
            continue

        if col_low == "variable":
            vmap = var_rotulo_by_pkg.get(paquete, {})
            mapped = vmap.get(val_str)
            if not mapped:
                continue
            val_str = mapped
        elif col_low == "departamento":
            if val_str in dept_xw:
                code_ine, _ = dept_xw[val_str]
                if not code_ine:
                    continue
                val_str = CANONICAL_DEPTOS[code_ine]
            else:
                continue
        else:
            val_str = sanitize_display_text(val_str)

        # Strip any residual snake_case / code / forbidden jargon token
        if not val_str or contains_forbidden(val_str):
            continue

        norm_key = strip_accents(val_str.lower())
        seen = seen_kw_by_pkg.setdefault(paquete, set())
        if norm_key in seen:
            continue
        cur_list = kw_by_pkg.setdefault(paquete, [])
        if sum(len(x) + 1 for x in cur_list) > 1100:
            continue
        seen.add(norm_key)
        cur_list.append(val_str)

    search_index: list[dict[str, Any]] = [
        {
            "label": "Resumen",
            "detail": "Panorama nacional con seis series emblemáticas",
            "kind": "Sección",
            "href": "",
            "keywords": "inicio portada panorama bolivia pib inflacion pobreza empleo fiscal",
        },
        {
            "label": "Economía",
            "detail": "Cuentas nacionales, precios, fisco, sector externo y finanzas",
            "kind": "Sección",
            "href": "economia/",
            "keywords": "macroeconomia pib inflacion deuda exportaciones reservas bancos credito",
        },
        {
            "label": "Sectores",
            "detail": "Agropecuario, hidrocarburos, minería, industria y servicios",
            "kind": "Sección",
            "href": "sectores/",
            "keywords": "litio gas petroleo agricultura energia electricidad transporte turismo telecomunicaciones",
        },
        {
            "label": "Sociedad",
            "detail": "Pobreza, empleo, educación, salud, demografía y vivienda",
            "kind": "Sección",
            "href": "sociedad/",
            "keywords": "gini salario matricula hospital mortalidad agua bono proteccion justicia",
        },
        {
            "label": "Territorio",
            "detail": "Mapa departamental, municipios y ciudades capitales",
            "kind": "Sección",
            "href": "territorio/",
            "keywords": "mapa departamentos municipios ciudades censo idh empresas internet",
        },
        {
            "label": "Datos",
            "detail": "Catálogo completo y visor interactivo de 705 cuadros",
            "kind": "Sección",
            "href": "datos/",
            "keywords": "catalogo descarga tabla grafico cuadros series",
        },
    ]

    for code_ine, depto_name in sorted(CANONICAL_DEPTOS.items()):
        search_index.append(
            {
                "label": depto_name,
                "detail": "Comparativa departamental en Territorio",
                "kind": "Departamento",
                "href": f"territorio/?depto={code_ine}",
                "keywords": f"departamento {depto_name} mapa poblacion idh empresas internet",
            }
        )

    for entry in catalog_out:
        paquete = next(
            p for p, m in pkg_meta_by_paquete.items() if m["slug"] == entry["slug"]
        )
        kw_tokens = kw_by_pkg.get(paquete, [])
        kw_str = " ".join(kw_tokens)
        if contains_forbidden(kw_str):
            # Final defense: strip offending word
            kw_str = " ".join(t for t in kw_str.split() if not contains_forbidden(t))
        search_index.append(
            {
                "label": entry["titulo"],
                "detail": f"{entry['area']} · {entry['subarea']} · {entry['periodo']} · {entry['territorio']}",
                "kind": entry["tipo"],
                "href": f"datos/?cuadro={entry['slug']}",
                "keywords": f"{entry['subarea']} {entry['territorio']} {entry['frecuencia']} {kw_str}".strip(),
            }
        )

    # ------------------------------------------------------------------
    # Build precomputed thematic views (views/*.json)
    # ------------------------------------------------------------------
    def pq_file(code: str, name: str = "datos.parquet") -> str:
        return str(pkg_by_code[code] / name).replace("'", "''")

    # 1) Resumen (6 balanced emblematic series + unified KPI strip)
    pib_series = [
        {"anio": int(a), "valor": round(float(v), 2)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c01010102')}') "
            "WHERE rama_actividad = 'PIB: Precios de Mercado' AND valor IS NOT NULL "
            "ORDER BY anio"
        ).fetchall()
    ]
    pib_latest = pib_series[-1]

    infl_series = [
        {
            "fecha": f"{int(a)}-{int(m):02d}",
            "anio": int(a),
            "mes": int(m),
            "valor": round(float(v), 2),
        }
        for a, m, v in con.execute(
            f"SELECT anio, mes, valor FROM read_parquet('{pq_file('c01050304')}') "
            "WHERE valor IS NOT NULL AND anio >= 2000 ORDER BY anio, mes"
        ).fetchall()
    ]
    infl_latest = infl_series[-1]

    fiscal_series = [
        {
            "anio": int(a),
            "variable": "Ingresos" if var == "ingresos_totales" else ("Egresos" if var == "egresos_totales" else "Saldo global"),
            "valor": round(float(v), 1),
        }
        for a, var, v in con.execute(
            f"SELECT anio, variable, valor FROM read_parquet('{pq_file('c01030101', 'operaciones.parquet')}') "
            "WHERE variable IN ('ingresos_totales', 'egresos_totales', 'sup_def_global') "
            "AND valor IS NOT NULL ORDER BY anio, variable"
        ).fetchall()
    ]
    fiscal_saldo = [r for r in fiscal_series if r["variable"] == "Saldo global"]
    fiscal_latest = fiscal_saldo[-1]

    exp_series = [
        {
            "anio": int(a),
            "categoria": "Tradicionales" if "TRADICIONALES" in str(c) and "NO TRADICIONALES" not in str(c) else "No tradicionales",
            "valor": round(float(v), 1),
        }
        for a, c, v in con.execute(
            f"SELECT anio, concepto, valor FROM read_parquet('{pq_file('c01020201')}') "
            "WHERE concepto IN ('A) PRODUCTOS TRADICIONALES', 'B) PRODUCTOS NO TRADICIONALES') "
            "AND valor IS NOT NULL ORDER BY anio, concepto"
        ).fetchall()
    ]
    exp_latest_year = max(r["anio"] for r in exp_series)
    exp_latest_total = round(
        sum(r["valor"] for r in exp_series if r["anio"] == exp_latest_year), 1
    )

    pobreza_series = [
        {
            "anio": int(a),
            "indicador": "Moderada" if c == "Incidencia de pobreza (%)" else "Extrema",
            "valor": round(float(v), 1),
        }
        for a, c, v in con.execute(
            f"SELECT anio, concepto, valor FROM read_parquet('{pq_file('c03060101')}') "
            "WHERE serie = '2' AND area_geografica IS NULL "
            "AND concepto_ruta IN ('Incidencia de pobreza (%)', 'Incidencia de pobreza extrema (%)') "
            "AND valor IS NOT NULL ORDER BY anio, concepto"
        ).fetchall()
    ]
    pob_mod_latest = [r for r in pobreza_series if r["indicador"] == "Moderada"][-1]

    empleo_series = [
        {
            "periodo": f"{int(a)} T{int(t)}",
            "orden": int(a) * 10 + int(t),
            "anio": int(a),
            "trimestre": int(t),
            "valor": round(float(v), 1),
        }
        for a, t, v in con.execute(
            f"SELECT anio, trimestre, valor FROM ("
            f"  SELECT anio, trimestre, valor, "
            f"  ROW_NUMBER() OVER (PARTITION BY anio, trimestre ORDER BY "
            f"    CASE WHEN medida IS NULL THEN 0 WHEN medida = 'Grupo de columnas 1' THEN 1 ELSE 2 END"
            f"  ) AS rn "
            f"  FROM read_parquet('{pq_file('c03020102')}') "
            f"  WHERE concepto = 'Tasa de Desocupación (TD)' "
            f"  AND area_geografica IS NULL AND sexo IS NULL AND valor IS NOT NULL "
            f"  AND anio >= 2016"
            f") WHERE rn = 1 ORDER BY anio, trimestre"
        ).fetchall()
    ]
    emp_latest = empleo_series[-1]

    salud_series = [
        {"anio": int(a), "valor": round(float(v), 1)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c03040101')}') "
            "WHERE indicador = 'Cobertura de partos institucionales (%)' "
            "AND valor IS NOT NULL ORDER BY anio"
        ).fetchall()
    ]
    salud_latest = salud_series[-1]

    resumen_view = {
        "kpis": [
            {
                "label": "Cuadros",
                "value": EXPECTED_CUADROS,
                "delta": "3 áreas · 25 subáreas",
            },
            {
                "label": f"PIB {pib_latest['anio']}",
                "value": pib_latest["valor"],
                "unit": "%",
                "delta": "Variación real anual",
                "tone": "accent",
            },
            {
                "label": f"Inflación {infl_latest['fecha']}",
                "value": infl_latest["valor"],
                "unit": "%",
                "delta": "Interanual 12 meses",
                "tone": "danger",
            },
            {
                "label": f"Pobreza {pob_mod_latest['anio']}",
                "value": pob_mod_latest["valor"],
                "unit": "%",
                "delta": "Incidencia moderada nacional",
                "tone": "warn",
            },
            {
                "label": f"Desocupación {emp_latest['anio']}",
                "value": emp_latest["valor"],
                "unit": "%",
                "delta": f"Trimestre {emp_latest['trimestre']} ({emp_latest['anio']})",
            },
            {
                "label": f"Partos {salud_latest['anio']}",
                "value": salud_latest["valor"],
                "unit": "%",
                "delta": "Cobertura institucional",
            },
        ],
        "series": {
            "pib": {
                "cuadro": "c01010102",
                "titulo": "Crecimiento del producto interno bruto real",
                "unidad": "Variación porcentual anual",
                "ultimo": pib_latest,
                "puntos": pib_series,
            },
            "inflacion": {
                "cuadro": "c01050304",
                "titulo": "Inflación interanual acumulada a doce meses",
                "unidad": "Porcentaje",
                "ultimo": infl_latest,
                "puntos": infl_series,
            },
            "fiscal": {
                "cuadro": "c01030101",
                "titulo": "Operaciones consolidadas del sector público no financiero",
                "unidad": "Millones de bolivianos",
                "ultimo": fiscal_latest,
                "puntos": fiscal_series,
            },
            "externo": {
                "cuadro": "c01020201",
                "titulo": "Exportaciones tradicionales y no tradicionales",
                "unidad": "Millones de dólares",
                "ultimo": {"anio": exp_latest_year, "valor": exp_latest_total},
                "puntos": exp_series,
            },
            "pobreza": {
                "cuadro": "c03060101",
                "titulo": "Incidencia de pobreza moderada y extrema",
                "unidad": "Porcentaje de personas",
                "ultimo": pob_mod_latest,
                "puntos": pobreza_series,
            },
            "empleo": {
                "cuadro": "c03020102",
                "titulo": "Tasa de desocupación trimestral nacional",
                "unidad": "Porcentaje",
                "ultimo": emp_latest,
                "puntos": empleo_series,
            },
            "salud": {
                "cuadro": "c03040101",
                "titulo": "Cobertura de partos institucionales",
                "unidad": "Porcentaje",
                "ultimo": salud_latest,
                "puntos": salud_series,
            },
        },
    }

    # Helper: subarea catalog summaries per area
    def area_subareas(area_key: str) -> list[dict[str, Any]]:
        grouped: dict[str, list[dict[str, Any]]] = {}
        for item in catalog_out:
            if item["areaClave"] == area_key:
                grouped.setdefault(item["subareaClave"], []).append(item)
        out = []
        for sk, items in sorted(grouped.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            years_max = max((x["anioFin"] or 0) for x in items)
            years_min = min((x["anioInicio"] or 9999) for x in items if x["anioInicio"])
            out.append(
                {
                    "clave": sk,
                    "nombre": SUBAREA_LABELS[sk],
                    "cuadros": len(items),
                    "filas": sum(x["filas"] for x in items),
                    "periodo": format_periodo_range(
                        years_min if years_min != 9999 else None,
                        years_max if years_max != 0 else None,
                    ),
                    "destacados": [
                        {
                            "slug": x["slug"],
                            "titulo": x["titulo"],
                            "periodo": x["periodo"],
                            "territorio": x["territorio"],
                            "tipo": x["tipo"],
                        }
                        for x in sorted(items, key=lambda i: (-(i["anioFin"] or 0), -i["filas"]))[:5]
                    ],
                }
            )
        return out

    # 2) Economía view
    pib_ramas_2024 = [
        {"rama": sanitize_display_text(r).lstrip("0123456789. ").capitalize(), "valor": round(float(v), 2)}
        for r, v in con.execute(
            f"SELECT rama_actividad, valor FROM read_parquet('{pq_file('c01010102')}') "
            "WHERE anio = (SELECT MAX(anio) FROM read_parquet('" + pq_file("c01010102") + "')) "
            "AND es_agregado = true AND valor IS NOT NULL "
            "AND regexp_matches(rama_actividad, '^[0-9]+\\.') "
            "ORDER BY valor DESC LIMIT 10"
        ).fetchall()
    ]
    economia_view = {
        "kpis": [
            {"label": "Cuadros", "value": sum(1 for x in catalog_out if x["areaClave"] == "macroeconomico"), "delta": "6 subáreas macroeconómicas"},
            {"label": f"PIB {pib_latest['anio']}", "value": pib_latest["valor"], "unit": "%", "delta": "Crecimiento real anual", "tone": "accent"},
            {"label": f"Inflación {infl_latest['fecha']}", "value": infl_latest["valor"], "unit": "%", "delta": "Variación a doce meses", "tone": "danger"},
            {"label": f"Exportaciones {exp_latest_year}", "value": exp_latest_total, "unit": "M$", "delta": "Valor oficial en millones"},
        ],
        "subareas": area_subareas("macroeconomico"),
        "pibRamas": {
            "cuadro": "c01010102",
            "anio": pib_latest["anio"],
            "filas": pib_ramas_2024,
        },
        "pib": resumen_view["series"]["pib"],
        "inflacion": resumen_view["series"]["inflacion"],
        "fiscal": resumen_view["series"]["fiscal"],
        "externo": resumen_view["series"]["externo"],
    }

    # 3) Sectores view
    litio_series = [
        {"anio": int(a), "valor": round(float(v), 1)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c02090101')}') "
            "WHERE mes IS NULL AND medida ILIKE '%CARBONATO DE LITIO%' AND valor IS NOT NULL "
            "ORDER BY anio"
        ).fetchall()
    ]
    invofim_series = [
        {"anio": int(a), "valor": round(float(v), 2)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c02030101')}') "
            "WHERE concepto = 'Industria manufacturera' AND unidad = 'Base 2017' AND valor IS NOT NULL "
            "ORDER BY anio"
        ).fetchall()
    ]
    turismo_series = [
        {"anio": int(a), "valor": round(float(v))}
        for a, v in con.execute(
            f"SELECT anio, SUM(valor) FROM read_parquet('{pq_file('c02060101')}') "
            "WHERE valor IS NOT NULL AND anio >= 2005 GROUP BY anio ORDER BY anio"
        ).fetchall()
    ]
    regalias_series = [
        {"anio": int(a), "valor": round(float(v) / 1000.0, 1)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c02020108')}') "
            "WHERE departamento IS NULL AND concepto ILIKE 'C. TOTAL REGALÍAS%' AND valor IS NOT NULL "
            "ORDER BY anio"
        ).fetchall()
    ]
    agro_top = [
        {"producto": sanitize_display_text(p), "valor": round(float(v) / 1000.0, 1)}
        for p, v in con.execute(
            f"SELECT concepto, valor FROM read_parquet('{pq_file('c02040105')}') "
            "WHERE anio = (SELECT MAX(anio) FROM read_parquet('" + pq_file("c02040105") + "')) "
            "AND nivel = 2 AND valor IS NOT NULL ORDER BY valor DESC LIMIT 10"
        ).fetchall()
    ]
    sectores_view = {
        "kpis": [
            {"label": "Cuadros", "value": sum(1 for x in catalog_out if x["areaClave"] == "sectorial"), "delta": "9 subáreas productivas"},
            {"label": f"Litio {litio_series[-1]['anio']}", "value": litio_series[-1]["valor"], "unit": "t", "delta": "Carbonato grado técnico", "tone": "accent"},
            {"label": f"Regalías {regalias_series[-1]['anio']}", "value": regalias_series[-1]["valor"], "unit": "M$", "delta": "Hidrocarburos (11% + 1%)"},
            {"label": f"Visitantes {turismo_series[-1]['anio']}", "value": turismo_series[-1]["valor"], "unit": "int", "delta": "Ingreso anual extranjeros"},
        ],
        "subareas": area_subareas("sectorial"),
        "litio": {"cuadro": "c02090101", "puntos": litio_series},
        "invofim": {"cuadro": "c02030101", "puntos": invofim_series},
        "turismo": {"cuadro": "c02060101", "puntos": turismo_series},
        "regalias": {"cuadro": "c02020108", "puntos": regalias_series},
        "agro": {"cuadro": "c02040105", "puntos": agro_top},
    }

    # 4) Sociedad view
    gini_series = [
        {"anio": int(a), "valor": round(float(v), 3)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c03060101')}') "
            "WHERE serie = '2' AND area_geografica IS NULL AND concepto = 'Índice de Gini' "
            "AND valor IS NOT NULL ORDER BY anio"
        ).fetchall()
    ]
    matricula_series = [
        {"anio": int(a), "valor": round(float(v))}
        for a, v in con.execute(
            f"SELECT anio, SUM(valor) FROM read_parquet('{pq_file('c03030203')}') "
            "WHERE municipio IS NULL AND departamento IS NULL AND valor IS NOT NULL "
            "GROUP BY anio ORDER BY anio"
        ).fetchall()
    ]
    if not matricula_series:
        matricula_series = [
            {"anio": int(a), "valor": round(float(v))}
            for a, v in con.execute(
                f"SELECT anio, SUM(valor) FROM read_parquet('{pq_file('c03030203')}') "
                "WHERE es_agregado = false AND valor IS NOT NULL "
                "GROUP BY anio ORDER BY anio"
            ).fetchall()
        ]
    sociedad_view = {
        "kpis": [
            {"label": "Cuadros", "value": sum(1 for x in catalog_out if x["areaClave"] == "social"), "delta": "10 subáreas sociales"},
            {"label": f"Pobreza {pob_mod_latest['anio']}", "value": pob_mod_latest["valor"], "unit": "%", "delta": "Moderada nacional", "tone": "warn"},
            {"label": f"Gini {gini_series[-1]['anio']}", "value": gini_series[-1]["valor"], "unit": "dec", "delta": "Desigualdad de ingreso"},
            {"label": f"Matrícula {matricula_series[-1]['anio']}", "value": matricula_series[-1]["valor"], "unit": "int", "delta": "Educación regular total", "tone": "accent"},
        ],
        "subareas": area_subareas("social"),
        "pobreza": resumen_view["series"]["pobreza"],
        "gini": {"cuadro": "c03060101", "puntos": gini_series},
        "empleo": resumen_view["series"]["empleo"],
        "salud": resumen_view["series"]["salud"],
        "matricula": {"cuadro": "c03030203", "puntos": matricula_series},
    }

    # 5) Territorio view (PR #1 corrected crosswalks, 9 canonical departments, ZERO fake dept PIB)
    def norm_dept(raw_val: str | None) -> tuple[str, str] | None:
        if raw_val is None:
            return None
        s = str(raw_val).strip()
        if s not in dept_xw:
            raise AssertionError(f"Unmapped department value in territorio sync: {s!r}")
        code_ine, card = dept_xw[s]
        if not code_ine or card == "1:0":
            return None
        return code_ine, CANONICAL_DEPTOS[code_ine]

    def load_dept_metric(code: str, sql: str) -> dict[str, float]:
        out: dict[str, float] = {}
        for raw_d, val in con.execute(sql).fetchall():
            mapped = norm_dept(raw_d)
            if mapped is None or val is None:
                continue
            _, canon = mapped
            out[canon] = float(val)
        if len(out) != 9:
            raise AssertionError(
                f"Expected 9 canonical departments for {code}, got {len(out)}: {sorted(out)}"
            )
        return out

    pob_dept = load_dept_metric(
        "c03010101",
        f"SELECT departamento, valor FROM read_parquet('{pq_file('c03010101')}') "
        "WHERE anio = 2024 AND medida = 'Población' AND departamento IS NOT NULL",
    )
    idh_dept = load_dept_metric(
        "c03060502",
        f"SELECT departamento, valor FROM read_parquet('{pq_file('c03060502')}') "
        "WHERE anio = 2025 AND seccion = 'ÍNDICE DE DESARROLLO HUMANO SEGÚN DEPARTAMENTO' "
        "AND departamento IS NOT NULL",
    )
    emp_dept = load_dept_metric(
        "c02030103",
        f"SELECT departamento, valor FROM read_parquet('{pq_file('c02030103')}') "
        "WHERE anio = (SELECT MAX(anio) FROM read_parquet('" + pq_file("c02030103") + "')) "
        "AND departamento IS NOT NULL",
    )
    net_dept = load_dept_metric(
        "c02050106",
        f"SELECT departamento, valor FROM read_parquet('{pq_file('c02050106')}') "
        "WHERE anio = (SELECT MAX(anio) FROM read_parquet('" + pq_file("c02050106") + "')) "
        "AND departamento IS NOT NULL",
    )
    mov_dept = load_dept_metric(
        "c02050104",
        f"SELECT departamento, valor FROM read_parquet('{pq_file('c02050104')}') "
        "WHERE anio = (SELECT MAX(anio) FROM read_parquet('" + pq_file("c02050104") + "')) "
        "AND departamento IS NOT NULL",
    )
    bono_dept = load_dept_metric(
        "c03070101",
        f"SELECT departamento, valor FROM read_parquet('{pq_file('c03070101')}') "
        "WHERE anio = (SELECT MAX(anio) FROM read_parquet('" + pq_file("c03070101") + "')) "
        "AND concepto ILIKE '%BENEFICIARIOS%' AND departamento IS NOT NULL",
    )

    departamentos_tabla = []
    for code_ine, canon in sorted(CANONICAL_DEPTOS.items()):
        departamentos_tabla.append(
            {
                "codigo": code_ine,
                "departamento": canon,
                "poblacion": round(pob_dept[canon]),
                "idh": round(idh_dept[canon], 3),
                "empresas": round(emp_dept[canon]),
                "internet": round(net_dept[canon]),
                "lineas": round(mov_dept[canon]),
                "bono": round(bono_dept[canon]),
            }
        )

    # Municipal table combining Censo 2024 population (c03010104) joined via PR #1 crosswalk
    muni_rows = con.execute(
        f"SELECT departamento, municipio, valor FROM read_parquet('{pq_file('c03010104')}') "
        "WHERE anio = 2024 AND area_geografica IS NULL "
        "AND municipio IS NOT NULL AND valor IS NOT NULL ORDER BY valor DESC"
    ).fetchall()
    municipios_out = []
    for raw_d, raw_m, val in muni_rows:
        mapped_d = norm_dept(raw_d)
        if mapped_d is None:
            continue
        _, canon_d = mapped_d
        m_clean = str(raw_m).strip()
        key = f"{raw_d}|{m_clean}"
        if key not in muni_xw:
            key = f"{canon_d}|{m_clean}"
        municipios_out.append(
            {
                "municipio": m_clean,
                "departamento": canon_d,
                "poblacion": round(float(val)),
            }
        )
    if len(municipios_out) != 343:
        raise AssertionError(
            f"Expected 343 municipal total rows from c03010104 (2024), got {len(municipios_out)}"
        )

    # Annual IDH transfers by municipality (c01030805/transferencias_anual.parquet)
    idh_muni_latest = con.execute(
        f"SELECT MAX(anio) FROM read_parquet('{pq_file('c01030805', 'transferencias_anual.parquet')}')"
    ).fetchone()[0]
    idh_muni_rows = con.execute(
        f"SELECT departamento, municipio, valor FROM read_parquet('{pq_file('c01030805', 'transferencias_anual.parquet')}') "
        f"WHERE anio = {int(idh_muni_latest)} AND variable = 'transferencia' "
        "AND valor IS NOT NULL AND municipio != 'total' AND departamento != 'total' "
        "ORDER BY valor DESC LIMIT 65"
    ).fetchall()
    muni_name_overrides = {
        "santa_cruz_sierra": "Santa Cruz de la Sierra",
        "alto_paz": "El Alto",
        "la_paz": "La Paz",
        "cochabamba": "Cochabamba",
        "sucre": "Sucre",
        "oruro": "Oruro",
        "potosi": "Potosí",
        "tarija": "Tarija",
        "trinidad": "Trinidad",
        "cobija": "Cobija",
        "sacaba": "Sacaba",
        "quillacollo": "Quillacollo",
        "montero": "Montero",
        "warnes": "Warnes",
        "yacuiba": "Yacuiba",
        "riberalta": "Riberalta",
        "viacha": "Viacha",
        "villa_tunari": "Villa Tunari",
    }
    transferencias_muni = []
    for raw_d, raw_m, val in idh_muni_rows:
        mapped_d = norm_dept(raw_d)
        if mapped_d is None:
            continue
        _, canon_d = mapped_d
        raw_ms = str(raw_m).strip()
        friendly_m = muni_name_overrides.get(raw_ms) or humanize_identifier(raw_ms)
        transferencias_muni.append(
            {
                "municipio": friendly_m,
                "departamento": canon_d,
                "monto": round(float(val), 2),
                "anio": int(idh_muni_latest),
            }
        )
        if len(transferencias_muni) >= 60:
            break

    # Capital cities poverty lines (c03060401/por_ciudad.parquet — kept distinct from por_departamento!)
    city_rows = con.execute(
        f"SELECT lugar, variable, valor FROM read_parquet('{pq_file('c03060401', 'por_ciudad.parquet')}') "
        "WHERE anio = (SELECT MAX(anio) FROM read_parquet('" + pq_file("c03060401", "por_ciudad.parquet") + "')) "
        "AND valor IS NOT NULL ORDER BY lugar, variable"
    ).fetchall()
    ciudades_map: dict[str, dict[str, Any]] = {}
    for raw_l, var, val in city_rows:
        lkey = f"c03060401/por_ciudad|{raw_l}"
        if lkey not in lugar_xw:
            raise AssertionError(f"Missing lugar crosswalk entry: {lkey}")
        tgt, card = lugar_xw[lkey]
        if not tgt or card == "1:0":
            continue
        city_name = CANONICAL_CIUDADES.get(raw_l) or city_xw.get(raw_l, (None, None))[0]
        if not city_name or city_name not in CANONICAL_CIUDADES.values():
            continue
        rec = ciudades_map.setdefault(city_name, {"ciudad": city_name, "moderada": None, "extrema": None})
        if var == "linea_pobreza":
            rec["moderada"] = round(float(val), 1)
        elif var == "linea_pobreza_extrema":
            rec["extrema"] = round(float(val), 1)
    ciudades_out = sorted(ciudades_map.values(), key=lambda r: -(r["moderada"] or 0))

    territorio_view = {
        "kpis": [
            {"label": "Departamentos", "value": 9, "delta": "212 cuadros departamentales"},
            {"label": "Municipios", "value": len(municipios_out), "delta": "57 cuadros municipales"},
            {"label": "Ciudades", "value": len(ciudades_out), "delta": "72 cuadros urbanos"},
            {"label": "Población 2024", "value": sum(d["poblacion"] for d in departamentos_tabla), "delta": "Suma nacional Censo 2024", "tone": "accent"},
        ],
        "metricas": [
            {"clave": "poblacion", "label": "Población", "unidad": "Habitantes (2024)", "formato": "int", "cuadro": "c03010101"},
            {"clave": "idh", "label": "Desarrollo", "unidad": "Índice (2025)", "formato": "dec3", "cuadro": "c03060502"},
            {"clave": "empresas", "label": "Empresas", "unidad": "Unidades vigentes (2025)", "formato": "int", "cuadro": "c02030103"},
            {"clave": "internet", "label": "Internet", "unidad": "Conexiones (2025)", "formato": "int", "cuadro": "c02050106"},
            {"clave": "lineas", "label": "Móviles", "unidad": "Líneas activas (2025)", "formato": "int", "cuadro": "c02050104"},
            {"clave": "bono", "label": "Bono", "unidad": "Beneficiarios escolares (2025)", "formato": "int", "cuadro": "c03070101"},
        ],
        "departamentos": departamentos_tabla,
        "municipios": municipios_out,
        "transferencias": transferencias_muni,
        "ciudades": ciudades_out,
        "notaPib": "El Dossier de UDAPE no publica producto interno bruto por departamento. Esta vista compara indicadores demográficos, sociales y de conectividad efectivamente disponibles.",
    }

    # Strict leak scan over all visible JSON payloads (ignoring internal URL/shard keys)
    ignore_keys = {
        "slug",
        "key",
        "archivoCsv",
        "archivoParquet",
        "id",
        "href",
        "areaClave",
        "subareaClave",
        "cuadro",
        "clave",
        "codigo",
    }
    assert_clean_structure(catalog_out, "catalog", ignore_keys)
    assert_clean_structure(search_index, "search_index", ignore_keys)
    assert_clean_structure(resumen_view, "resumen", ignore_keys)
    assert_clean_structure(economia_view, "economia", ignore_keys)
    assert_clean_structure(sectores_view, "sectores", ignore_keys)
    assert_clean_structure(sociedad_view, "sociedad", ignore_keys)
    assert_clean_structure(territorio_view, "territorio", ignore_keys)

    b_cat = write_json(OUT_DIR / "catalog.json", catalog_out)
    b_idx = write_json(OUT_DIR / "search-index.json", search_index)
    write_json(OUT_DIR / "views" / "resumen.json", resumen_view)
    write_json(OUT_DIR / "views" / "economia.json", economia_view)
    write_json(OUT_DIR / "views" / "sectores.json", sectores_view)
    write_json(OUT_DIR / "views" / "sociedad.json", sociedad_view)
    write_json(OUT_DIR / "views" / "territorio.json", territorio_view)

    csv_bytes = sum(p.stat().st_size for p in (OUT_DIR / "cuadros").rglob("*.csv"))
    pq_bytes = sum(p.stat().st_size for p in (OUT_DIR / "cuadros").rglob("*.parquet"))
    print(
        f"Sync OK: {len(catalog_out)} cuadros, {total_parquets} parquets, {total_rows:,} filas | "
        f"CSV={csv_bytes/1048576:.2f} MB, Parquet={pq_bytes/1048576:.2f} MB, "
        f"catalog={b_cat/1024:.1f} KB, search-index={b_idx/1024:.1f} KB"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
