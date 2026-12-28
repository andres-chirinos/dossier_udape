#!/usr/bin/env python3
"""Read-only sync pipeline: converts datos/ + knowledge/ into dashboard/public/data/.

Strict fail-fast assertions ensure exact counts (705 cuadros, 768 resource parquets,
1,543,766 rows), clean UTF-8 LF CSV shards, byte-for-byte Parquet copies, normalized
territorial keys via PR #1's corrected crosswalks, and zero jargon/snake_case leaks
in visible metadata or search strings.
"""

from __future__ import annotations

import csv
import datetime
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
    "ifd": "IFD",
    "tramite": "Trámite",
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
    r"\b[a-z][a-z0-9]*_[a-z0-9_]+\b",
    r"\bdatapackage\b",
    r"descarga/",
    r"codigo/",
    r"\banio\b",
    r"\[[^\]]+\]\(",
    r"\]\(",
    r"Generado con",
    r"Actualizado en la fuente",
    r"Cada valor se identifica por",
    r"Valores de departamento:",
    r"\bchuquisaca\s*\(",
    r"\.(?:parquet|csv|json|ya?ml|md)\b",
    r"https?://",
    r"\(\s*\)",
    r"`",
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


# Display-only orthography fixes verified across datos/catalogo.csv (read-only upstream).
TITLE_TYPOS: list[tuple[str, str]] = [
    (r"\bautoreguladas\b", "autorreguladas"),
    (r"\bsexo,por\b", "sexo, por"),
    (r"\bhumanistico\b", "humanístico"),
    (r"\bMatricula\b", "Matrícula"),
    (r"\bmatricula\b", "matrícula"),
    (r"\bPoblacion\b", "Población"),
    (r"\bpoblacion\b", "población"),
    (r"\bsegun\b", "según"),
    (r"\batentidos\b", "atendidos"),
    (r"\brecaidas\b", "recaídas"),
    (r"\baños\s+,", "años,"),
    (r"\bÍndicadores\b", "Indicadores"),
]

UNIT_TYPOS: list[tuple[str, str]] = [
    (r"\bEn porcetaje\b", "En porcentaje"),
    (
        r"\bEn miles de Dólares Americanos y Porcentaje\b",
        "En miles de dólares y porcentaje",
    ),
    (r"\bPROMEDIO MENSUAL\b", "Promedio mensual"),
]

# Explicit acronym restoration AFTER optional sentence-casing (avoids Spanish words like "sin"/"can").
ACRONYM_TOKENS: list[tuple[str, str]] = [
    (r"\bd\.e\.g\.", "DEG"),
    (r"\be\.c\.u\./euro\b", "ECU/euro"),
    (r"\be\.c\.u\.", "ECU"),
    (r"\bvih\s*/\s*sida\b", "VIH/SIDA"),
    (r"\brc\s*-\s*iva\b", "RC-IVA"),
    (r"\bex\s*-\s*enaf\b", "ex-ENAF"),
    (r"\bhipc\s+ii\b", "HIPC II"),
    (r"\bhipc\s+i\b", "HIPC I"),
    (r"\bifds\b", "IFD"),
    (r"\b(afp|aladi|anb|aps|asfi|abc|bbva|bcb|bcg|bid|bm|boa|caf|ciiu|comibol|cuci|cuode|enaf|ende|enfe|entel|fgt|fmi|ga|glp|hipc|ibc|idh|iehd|ifd|ina|ine|invofim|it|itf|iue|iva|lab|mdri|mercosur|nbi|ods|pib|rin|safci|sida|sip|siprunpcd|sspam|sumi|tgn|udape|ufv|unasur|unibol|vih|wti|ypfb)\b", ""),
]

# Explicit proper-noun phrase map (never blind Title Case).
PROPER_NOUN_PHRASES: list[tuple[str, str]] = [
    (r"\bministerio de trabajo, empleo y previsión social\b", "Ministerio de Trabajo, Empleo y Previsión Social"),
    (r"\bservicio plurinacional de defensa pública\b", "Servicio Plurinacional de Defensa Pública"),
    (r"\bgestora pública de la seguridad social de largo plazo\b", "Gestora Pública de la Seguridad Social de Largo Plazo"),
    (r"\byacimientos petrolíferos fiscales bolivianos\b", "Yacimientos Petrolíferos Fiscales Bolivianos"),
    (r"\badministradora boliviana de carreteras\b", "Administradora Boliviana de Carreteras"),
    (r"\bempresa nacional de ferrocarriles\b", "Empresa Nacional de Ferrocarriles"),
    (r"\bempresa nacional de electricidad\b", "Empresa Nacional de Electricidad"),
    (r"\bcorporación minera de bolivia\b", "Corporación Minera de Bolivia"),
    (r"\binstituto boliviano de ceguera\b", "Instituto Boliviano de Ceguera"),
    (r"\bobjetivos de desarrollo sostenible\b", "Objetivos de Desarrollo Sostenible"),
    (r"\btesoro general de la nación\b", "Tesoro General de la Nación"),
    (r"\btesoro general\b", "Tesoro General"),
    (r"\bbanco central de bolivia\b", "Banco Central de Bolivia"),
    (r"\bbanco central\b", "Banco Central"),
    (r"\bAFP futuro de bolivia\b", "AFP Futuro de Bolivia"),
    (r"\bAFP previsión BBVA\b", "AFP Previsión BBVA"),
    (r"\bpolicía boliviana\b", "Policía Boliviana"),
    (r"\bley del diálogo 2000\b", "Ley del Diálogo 2000"),
    (r"\bley 843\b", "Ley 843"),
    (r"\bfoster,?\s+greer y thorbecke\b", "Foster, Greer y Thorbecke"),
    (r"\bjuancito pinto\b", "Juancito Pinto"),
    (r"\bjuana azurduy\b", "Juana Azurduy"),
    (r"\brenta dignidad\b", "Renta Dignidad"),
    (r"\bmi salud\b", "Mi Salud"),
    (r"\bsanta cruz de la sierra\b", "Santa Cruz de la Sierra"),
    (r"\bsanta cruz\b", "Santa Cruz"),
    (r"\bchuquisaca\b", "Chuquisaca"),
    (r"\bla paz\b", "La Paz"),
    (r"\bel alto\b", "El Alto"),
    (r"\bcochabamba\b", "Cochabamba"),
    (r"\boruro\b", "Oruro"),
    (r"\bpotosí\b", "Potosí"),
    (r"\btarija\b", "Tarija"),
    (r"\bbeni\b", "Beni"),
    (r"\bpando\b", "Pando"),
    (r"\bsucre\b", "Sucre"),
    (r"\btrinidad\b", "Trinidad"),
    (r"\bcobija\b", "Cobija"),
    (r"\bvinto\b", "Vinto"),
    (r"\bbolivia\b", "Bolivia"),
]

SERIE_METHODOLOGY: dict[str, dict[str, str]] = {
    "c01050108": {},
    "c01050113": {},
    "c02070102": {},
    "c02070103": {},
    "c03020202": {"1": "base 1995", "2": "base 2017"},
    "c03060101": {"1": "canasta 1990/1997", "2": "canasta 2015–2016"},
    "c03060102": {"1": "canasta 1990/1997", "2": "canasta 2015–2016"},
    "c03060103": {"1": "canasta 1990/1997", "2": "canasta 2015–2016"},
    "c03060218": {"1": "canasta 1990/1997", "2": "canasta 2015–2016"},
    "c03060219": {"1": "canasta 1990/1997", "2": "canasta 2015–2016"},
    "c03060220": {"1": "canasta 1990/1997", "2": "canasta 2015–2016"},
    "c03060301": {"1": "canasta 1990/1997", "2": "canasta 2015–2016"},
}

ACTIVIDAD_SHORT_LABELS: dict[str, str] = {
    "Agricultura, ganadería, silvicultura y pesca": "Agricultura y ganadería",
    "Actividades de alojamiento y de servicio de comidas y bebidas": "Alojamiento y comidas",
    "Enseñanza": "Enseñanza",
    "Comunicación e informaciones": "Comunicaciones",
    "Administración pública": "Administración pública",
    "Actividades artísticas, de entretenimiento, recreativas y otros servicios": "Otros servicios y cultura",
    "Industrias manufactureras": "Industria manufacturera",
    "Actividades de atención de la salud humana y de asistencia social": "Salud y asistencia social",
    "Suministro de electricidad, agua y recolección de desechos sólidos": "Electricidad y agua",
    "Comercio; reparación de vehículos automotores y motocicletas": "Comercio",
    "Transporte y almacenamiento": "Transporte y almacenamiento",
    "Actividades inmobiliarias, empresariales y de alquiler": "Inmobiliarias y alquiler",
    "Actividades financieras y de seguros": "Finanzas y seguros",
    "Actividad extractiva": "Actividad extractiva",
    "Impuestos a los productos netos de subvenciones": "Impuestos netos",
    "Construcción": "Construcción",
}

TOTAL_ROTULO_RE = re.compile(
    r"\b(total|subtotal|resultado|utilidad|d[eé]ficit|super[aá]vit|ahorro\s+(?:corriente|neto|p[uú]blico|interno|externo|nacional|total)|saldo|flujo neto|pasivo y patrimonio|patrimonio neto)\b",
    re.IGNORECASE,
)


def _sentence_case_if_caps(text: str) -> str:
    letters = [c for c in text if c.isalpha()]
    if len(letters) < 6:
        return text
    if sum(c.isupper() for c in letters) / len(letters) < 0.70:
        return text
    lowered = list(text.lower())
    for i, ch in enumerate(lowered):
        if ch.isalpha():
            lowered[i] = ch.upper()
            break
    return "".join(lowered)


def normalize_editorial_title(raw: str | None) -> str:
    s = sanitize_display_text(raw)
    if not s:
        return ""
    s = _sentence_case_if_caps(s)
    for pat, repl in TITLE_TYPOS:
        s = re.sub(pat, repl, s)
    for pat, repl in ACRONYM_TOKENS:
        if repl:
            s = re.sub(pat, repl, s, flags=re.IGNORECASE)
        else:
            s = re.sub(pat, lambda m: m.group(1).upper(), s, flags=re.IGNORECASE)
    for pat, repl in PROPER_NOUN_PHRASES:
        s = re.sub(pat, repl, s, flags=re.IGNORECASE)
    # Restore "SAFCI-Mi Salud" hyphen capitalization cleanly
    s = re.sub(r"\bsafci\s*-\s*mi salud\b", "SAFCI-Mi Salud", s, flags=re.IGNORECASE)
    # Normalize spaced hyphen before acronyms like "ex - ENAF" already handled, clean duplicate spaces
    s = re.sub(r"\s+", " ", s).strip()
    return s


def normalize_editorial_unit(raw: str | None) -> str:
    s = sanitize_display_text(raw)
    if not s:
        return "Unidad según serie"
    for pat, repl in UNIT_TYPOS:
        s = re.sub(pat, repl, s, flags=re.IGNORECASE)
    s = re.sub(r"\b(mmpc|mpc|paf|pib|safi)\b", lambda m: m.group(1).upper(), s, flags=re.IGNORECASE)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def compact_unit(unidad: str) -> str:
    if len(unidad) <= 48:
        return unidad
    if ";" in unidad:
        first = unidad.split(";", 1)[0].strip()
        if 4 <= len(first) <= 44:
            return f"{first}…"
        return "Múltiples unidades"
    return unidad[:45].rsplit(" ", 1)[0].rstrip(" ,;·") + "…"


def unit_rank(unidad: str) -> int:
    u = strip_accents(unidad.lower())
    if "variacion porcentual" in u or ("variacion" in u and "%" in u) or "tasa de variacion" in u:
        return 3
    if any(
        k in u
        for k in (
            "estructura porcentual",
            "composicion porcentual",
            "distribucion porcentual",
            "participacion porcentual",
        )
    ):
        return 2
    if u in ("en porcentaje", "porcentaje", "unidad segun serie"):
        return 1
    return 0


def is_total_variable(v_tipo: str, v_rot: str) -> bool:
    return v_tipo in ("compuesta", "parcial") or bool(TOTAL_ROTULO_RE.search(v_rot))


def compute_accounting_levels(
    x_vars: list[dict[str, Any]], x_idents: list[dict[str, Any]]
) -> dict[str, int]:
    """Derive safe top-down visual indentation levels (0..4) for accounting variables.

    Only uses strict preceding additive parent->child links (pos[parent] < pos[child])
    from x-identidades and parte_de, excluding cross-block balance/difference equations
    so Pasivo is never indented under Activo and Ingresos totales never under sup_def_global.
    """
    order = [str(v.get("nombre") or "").strip() for v in x_vars]
    order = [n for n in order if n]
    pos = {name: idx for idx, name in enumerate(order)}
    candidates: dict[str, list[str]] = {name: [] for name in order}

    excluded_prefixes = ("sup_def_", "def_", "saldo_", "resultado_", "ahorro_", "brecha_")
    balance_lhs = {"activo", "total_activo", "activos"}
    cross_block_lhs = balance_lhs | {"oferta_final"}
    cross_block_rhs = {"demanda_final", "pasivo_patrimonio"}

    for ident in x_idents:
        formula = str(ident.get("formula") or "").strip()
        if formula.count("=") != 1:
            continue
        lhs_raw, rhs_raw = formula.split("=", 1)
        lhs = lhs_raw.strip()
        if lhs not in pos or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", lhs):
            continue
        if "/" in rhs_raw or "*" in rhs_raw:
            continue
        lhs_low = lhs.lower()
        if lhs_low.startswith(excluded_prefixes):
            continue
        if lhs_low == "financiamiento" and any(
            tok in rhs_raw.lower() for tok in ("sup_def", "def_")
        ):
            continue
        rhs_tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]*", rhs_raw)
        if not rhs_tokens:
            continue
        if len(rhs_tokens) == 1 and (
            lhs_low in cross_block_lhs or rhs_tokens[0].lower() in cross_block_rhs
        ):
            continue
        rhs_low_set = {t.lower() for t in rhs_tokens}
        if lhs_low in balance_lhs and any(
            ("pasivo" in t or "patrimonio" in t) for t in rhs_low_set
        ):
            continue
        if "pasivo" in lhs_low and "patrimonio" in lhs_low:
            continue
        for child in rhs_tokens:
            if child != lhs and child in pos and pos[lhs] < pos[child]:
                candidates[child].append(lhs)

    for v in x_vars:
        child = str(v.get("nombre") or "").strip()
        parent = str(v.get("parte_de") or "").strip()
        if (
            child
            and parent
            and child != parent
            and child in pos
            and parent in pos
            and pos[parent] < pos[child]
        ):
            candidates[child].append(parent)

    parent_of: dict[str, str] = {}
    for child, parents in candidates.items():
        if parents:
            # Nearest preceding valid parent yields exact nested statement indentation
            parent_of[child] = max(set(parents), key=lambda p: pos[p])

    memo: dict[str, int] = {}

    def depth(node: str, stack: set[str]) -> int:
        if node in memo:
            return memo[node]
        p = parent_of.get(node)
        if not p or p in stack:
            memo[node] = 0
            return 0
        stack.add(node)
        val = min(4, depth(p, stack) + 1)
        stack.remove(node)
        memo[node] = val
        return val

    return {name: depth(name, set()) for name in order}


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
    # 1. Strip parenthesized footnote markers (*) before removing bare asterisks (avoids empty "()")
    s = re.sub(r"\s*\(\*+\)", "", s)
    # 2. Unwrap Markdown links [label](url) BEFORE stripping URLs, paths, or extensions
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    # 3. Strip URLs, internal repo paths, and quadro codes
    s = re.sub(r"https?://\S+", "", s)
    s = re.sub(r"\b(?:datos|codigo|descarga)/\S*", "", s)
    s = CODE_RE.sub("", s)
    # 4. Strip Markdown formatting chars and file extensions
    s = s.replace("`", "").replace("**", "").replace("*", "")
    s = re.sub(r"\.(?:parquet|csv|json|ya?ml|md)\b", "", s, flags=re.IGNORECASE)
    # 5. Humanize digit-inclusive age brackets and snake_case tokens
    s = re.sub(r"\be(\d+)_(\d+)\b", r"\1 a \2 años", s)
    s = re.sub(
        r"\b[a-z0-9]+_[a-z0-9_]+\b",
        lambda m: humanize_identifier(m.group(0)),
        s,
    )
    # 6. Normalize standalone ASCII "anio" to Spanish "año"
    s = re.sub(r"\banio\b", "año", s, flags=re.IGNORECASE)
    # 7. Collapse whitespace and trim trailing/leading punctuation artifacts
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


def _translate_backtick_col(match: re.Match[str]) -> str:
    tok = match.group(1).strip()
    label = COLUMN_LABELS.get(tok)
    if label:
        return label.lower()
    return humanize_identifier(tok).lower()


def extract_clean_resumen(readme_path: Path, codigo: str) -> str:
    if not readme_path.exists():
        raise FileNotFoundError(f"Missing readme.md for {codigo}: {readme_path}")
    text = readme_path.read_text(encoding="utf-8")
    # Remove fenced code blocks
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)

    section: str | None = None
    que_es_lines: list[str] = []
    fuente_lines: list[str] = []
    stop_que_es = False

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line.startswith("## "):
            heading = strip_accents(line[3:].strip().lower())
            if heading == "que es":
                section = "que_es"
                stop_que_es = False
            elif heading == "de donde viene":
                section = "fuente"
            else:
                section = "other"
            continue
        if line.startswith("### "):
            if section == "que_es":
                stop_que_es = True
            continue
        if not line:
            continue

        if section == "que_es" and not stop_que_es:
            if line.startswith(("|", "-", "*", ">", "[", "!")):
                continue
            translated = re.sub(r"`([^`]+)`", _translate_backtick_col, line)
            cleaned = sanitize_display_text(translated)
            if not cleaned:
                continue
            hit = contains_forbidden(cleaned)
            if hit:
                raise AssertionError(
                    f"Forbidden token '{hit}' in 'Qué es' of {codigo}: {cleaned!r}"
                )
            que_es_lines.append(cleaned)
        elif section == "fuente" and re.match(r"^-\s*Fuente\s*:", line, re.IGNORECASE):
            raw_f = re.sub(r"^-\s*", "", line)
            cleaned_f = sanitize_display_text(raw_f)
            if cleaned_f and not contains_forbidden(cleaned_f):
                fuente_lines.append(cleaned_f)

    if not que_es_lines:
        raise AssertionError(f"Empty or missing '## Qué es' section in {readme_path}")

    excerpt = " ".join(que_es_lines)
    if fuente_lines:
        candidate_fuente = fuente_lines[0].rstrip(".") + "."
        if len(excerpt) + 1 + len(candidate_fuente) <= 420:
            excerpt = f"{excerpt} {candidate_fuente}"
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


def load_ine_municipios() -> dict[str, str]:
    """Load canonical municipal display names from INE DPA reference (343 rows)."""
    path = KNOWLEDGE_DIR / "references" / "ine-dpa" / "municipios.csv"
    if not path.exists():
        raise FileNotFoundError(f"Missing INE DPA municipios reference: {path}")
    out: dict[str, str] = {}
    with path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            code = (row["codigo_ine"] or "").strip()
            muni = (row["municipio"] or "").strip()
            alias = (row["alias"] or "").strip()
            if not code or not muni:
                raise AssertionError(f"Invalid row in {path}: {row!r}")
            # Prefer concise official alias for La Paz, homonyms, and AIOC/TIOC entries;
            # keep full official name 'Santa Cruz de la Sierra' for 070101.
            if alias and code != "070101":
                out[code] = alias
            else:
                out[code] = muni
    if len(out) != 343:
        raise AssertionError(f"Expected 343 INE DPA municipalities, got {len(out)}")
    return out


def load_ine_municipios_full() -> dict[str, str]:
    """Load official full INE DPA municipality names (343 rows) for search labels."""
    path = KNOWLEDGE_DIR / "references" / "ine-dpa" / "municipios.csv"
    if not path.exists():
        raise FileNotFoundError(f"Missing INE DPA municipios reference: {path}")
    out: dict[str, str] = {}
    with path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            code = (row["codigo_ine"] or "").strip()
            muni = (row["municipio"] or "").strip()
            if not code or not muni:
                raise AssertionError(f"Invalid row in {path}: {row!r}")
            out[code] = muni
    if len(out) != 343:
        raise AssertionError(f"Expected 343 INE DPA municipalities, got {len(out)}")
    return out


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
    ine_munis = load_ine_municipios()
    ine_munis_full = load_ine_municipios_full()

    muni_targets_by_raw: dict[str, set[str]] = {}
    for src_key, (tgt, card) in muni_xw.items():
        if not tgt or card == "1:0" or "|" not in src_key:
            continue
        _, raw_m_part = src_key.split("|", 1)
        muni_targets_by_raw.setdefault(raw_m_part.strip(), set()).add(tgt)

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
    paquete_by_code: dict[str, str] = {}
    contable_muni_parquets: list[Path] = []
    all_parquet_years: set[int] = set()
    serie_tables_count = 0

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
        paquete_by_code[codigo] = paquete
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

        titulo_clean = normalize_editorial_title(row["titulo"])
        unidad_clean = normalize_editorial_unit(row["unidad"])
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
            pq_sql_escaped = str(pq_path).replace("'", "''")
            schema_rows = con.execute(
                f"DESCRIBE SELECT * FROM read_parquet('{pq_sql_escaped}')"
            ).fetchall()
            col_names = {cn for cn, *_ in schema_rows}
            has_variable_col = "variable" in col_names
            if "anio" in col_names:
                ys = con.execute(
                    f"SELECT DISTINCT TRY_CAST(anio AS INT) FROM read_parquet('{pq_sql_escaped}') "
                    "WHERE TRY_CAST(anio AS INT) IS NOT NULL"
                ).fetchall()
                all_parquet_years.update(int(y[0]) for y in ys)
            if is_model and "departamento" in col_names and "municipio" in col_names:
                contable_muni_parquets.append(pq_path)

            serie_labels: dict[str, str] | None = None
            if "serie" in col_names:
                serie_tables_count += 1
                method_map = SERIE_METHODOLOGY.get(codigo, {})
                s_rows = con.execute(
                    f"SELECT CAST(serie AS VARCHAR), MIN(TRY_CAST(anio AS INT)), MAX(TRY_CAST(anio AS INT)) "
                    f"FROM read_parquet('{pq_sql_escaped}') WHERE serie IS NOT NULL "
                    "GROUP BY serie ORDER BY serie"
                ).fetchall()
                serie_labels = {}
                for s_val, y_min, y_max in s_rows:
                    s_key = str(s_val).strip()
                    if y_min is not None and y_max is not None:
                        span = f"{y_min}" if y_min == y_max else f"{y_min}–{y_max}"
                    else:
                        span = ""
                    method = method_map.get(s_key, "")
                    if span and method:
                        serie_labels[s_key] = f"Serie {s_key} ({span}, {method})"
                    elif span:
                        serie_labels[s_key] = f"Serie {s_key} ({span})"
                    elif method:
                        serie_labels[s_key] = f"Serie {s_key} ({method})"
                    else:
                        serie_labels[s_key] = f"Serie {s_key}"
                if not serie_labels:
                    raise AssertionError(f"Empty serieLabels for {codigo}/{table_id}")

            columnas_out = []
            for col_name, col_type, *_ in schema_rows:
                is_internal = col_name in INTERNAL_COLUMNS or col_name.endswith("_ruta")
                if col_name == "concepto" and has_variable_col:
                    friendly_col = "Operación"
                else:
                    friendly_col = humanize_identifier(col_name)
                bad_col = contains_forbidden(friendly_col)
                if bad_col:
                    raise AssertionError(
                        f"Forbidden token '{bad_col}' in column label for {codigo}/{table_id}.{col_name}: {friendly_col!r}"
                    )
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

            x_vars = res.get("x-variables") or []
            identidades = res.get("x-identidades") or []
            var_levels = compute_accounting_levels(x_vars, identidades) if is_model else {}

            variables_out = []
            for var in x_vars:
                v_name = str(var.get("nombre") or "").strip()
                raw_rot = str(var.get("rotulo") or "")
                # Source x-identidades confirm leading "() " markers represent subtracted items (c01060303)
                raw_rot = re.sub(r"^\s*\(\s*\)\s*", "(−) ", raw_rot)
                v_rot = sanitize_display_text(raw_rot)
                if not v_rot:
                    v_rot = humanize_identifier(v_name)
                bad_var = contains_forbidden(v_rot)
                if bad_var:
                    raise AssertionError(
                        f"Forbidden token '{bad_var}' in variable label for {codigo}/{table_id}.{v_name}: {v_rot!r}"
                    )
                v_tipo = str(var.get("tipo") or "").strip().lower()
                tipo_label = {
                    "basica": "Básica",
                    "compuesta": "Compuesta",
                    "parcial": "Parcial",
                    "indicador": "Indicador",
                }.get(v_tipo, "Partida")
                if v_name:
                    res_var_map[v_name] = v_rot
                    var_entry: dict[str, Any] = {
                        "key": v_name,
                        "rotulo": v_rot,
                        "tipo": tipo_label,
                    }
                    if is_model:
                        var_entry["nivel"] = var_levels.get(v_name, 0)
                        var_entry["esTotal"] = is_total_variable(v_tipo, v_rot)
                    variables_out.append(var_entry)

            diff_count = 0
            for ident in identidades:
                nc = ident.get("no_cumple")
                if nc:
                    diff_count += len(nc) if isinstance(nc, list) else 1

            tabla_entry: dict[str, Any] = {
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
            if serie_labels is not None:
                tabla_entry["serieLabels"] = serie_labels
            tablas_out.append(tabla_entry)

        expected_row_count = int(row["filas"]) if row["filas"] else pkg_rows
        if pkg_rows != expected_row_count:
            raise AssertionError(
                f"Row count mismatch for {codigo}: parquets={pkg_rows} catalogo={expected_row_count}"
            )

        var_rotulo_by_pkg[paquete] = res_var_map
        entry = {
            "slug": codigo,
            "titulo": titulo_clean,
            "subtitulo": "",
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
            "tieneBalance": is_model,
            "enRevision": revisar,
            "notaRevision": (
                "Cifras marcadas para revisión de fuente. Se recomienda contrastar con la publicación oficial antes de citar."
                if revisar
                else None
            ),
            "resumen": extract_clean_resumen(pkg_dir / "readme.md", codigo),
            "tablas": tablas_out,
        }
        catalog_out.append(entry)
        pkg_meta_by_paquete[paquete] = entry

    if total_parquets != EXPECTED_PARQUETS:
        raise AssertionError(f"Expected {EXPECTED_PARQUETS} parquets, got {total_parquets}")
    if total_rows != EXPECTED_ROWS:
        raise AssertionError(f"Expected {EXPECTED_ROWS} total rows, got {total_rows}")

    # Disambiguate duplicate visible titles so all 705 (titulo, subtitulo) pairs are strictly unique
    def _dim_signature(item: dict[str, Any]) -> str:
        skip = {"anio", "gestion", "mes", "trimestre", "semestre", "periodo", "fecha", "inicio", "fin", "valor", "preliminar", "serie", "unidad"}
        labels = [
            col["label"].lower()
            for col in item["tablas"][0]["columnas"]
            if not col["interna"] and col["tipo"] == "string" and col["key"] not in skip
        ]
        if not labels:
            return ""
        if len(labels) == 1:
            return f"por {labels[0]}"
        return f"por {', '.join(labels[:-1])} y {labels[-1]}"

    by_title: dict[str, list[dict[str, Any]]] = {}
    for item in catalog_out:
        by_title.setdefault(item["titulo"], []).append(item)

    for grp in by_title.values():
        if len(grp) <= 1:
            continue
        for item in grp:
            parts = [item["periodo"]]
            if item["unidad"] != "Unidad según serie":
                parts.append(item["unidad"])
            item["subtitulo"] = " · ".join(parts)

        # Resolve any remaining collisions inside this title group
        sub_counts: dict[str, list[dict[str, Any]]] = {}
        for item in grp:
            sub_counts.setdefault(item["subtitulo"], []).append(item)
        for sub_grp in sub_counts.values():
            if len(sub_grp) <= 1:
                continue
            sigs = {_dim_signature(it) for it in sub_grp}
            if len(sigs) == len(sub_grp):
                for it in sub_grp:
                    sig = _dim_signature(it)
                    if sig:
                        it["subtitulo"] = f"{it['subtitulo']} · {sig}"
                continue
            row_counts = {it["filas"] for it in sub_grp}
            if len(row_counts) == len(sub_grp) and len(sub_grp) == 2:
                ordered = sorted(sub_grp, key=lambda x: x["filas"])
                ordered[0]["subtitulo"] = f"{ordered[0]['subtitulo']} · agregado"
                ordered[1]["subtitulo"] = f"{ordered[1]['subtitulo']} · desagregado"
                continue
            if any("copia_de_" in paquete_by_code[it["slug"]] for it in sub_grp):
                for it in sub_grp:
                    suffix = (
                        "copia de referencia en la fuente"
                        if "copia_de_" in paquete_by_code[it["slug"]]
                        else "serie principal"
                    )
                    it["subtitulo"] = f"{it['subtitulo']} · {suffix}"
                continue
            # Generic deterministic fallback if future upstream adds identical duplicate tables
            for idx, it in enumerate(sorted(sub_grp, key=lambda x: x["slug"]), start=1):
                it["subtitulo"] = f"{it['subtitulo']} · versión {idx}"

    unique_pairs = {(c["titulo"], c["subtitulo"]) for c in catalog_out}
    if len(unique_pairs) != EXPECTED_CUADROS:
        raise AssertionError(
            f"Duplicate (titulo, subtitulo) pairs remain: {len(unique_pairs)} != {EXPECTED_CUADROS}"
        )

    # Build sanitized search-index.json (uncapped so all municipalities/products remain searchable)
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

        if re.fullmatch(r"#+", val_str):
            val_str = "Sin especificar"
        elif col_low == "variable":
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
        elif col_low == "municipio":
            tgts = muni_targets_by_raw.get(val_str)
            if tgts and len(tgts) == 1:
                only_tgt = next(iter(tgts))
                val_str = ine_munis_full.get(only_tgt, sanitize_display_text(val_str))
            else:
                val_str = sanitize_display_text(val_str)
        else:
            val_str = sanitize_display_text(val_str)

        if not val_str or contains_forbidden(val_str):
            continue

        norm_key = strip_accents(val_str.lower())
        seen = seen_kw_by_pkg.setdefault(paquete, set())
        if norm_key in seen:
            continue
        cur_list = kw_by_pkg.setdefault(paquete, [])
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
        paquete = paquete_by_code[entry["slug"]]
        kw_tokens = kw_by_pkg.get(paquete, [])
        kw_str = " ".join(kw_tokens)
        unit_short = compact_unit(entry["unidad"])
        if entry["subtitulo"]:
            detail = f"{entry['area']} · {entry['subarea']} · {entry['subtitulo']} · {entry['territorio']}"
        elif unit_short and unit_short != "Unidad según serie":
            detail = f"{entry['area']} · {entry['subarea']} · {entry['periodo']} · {unit_short} · {entry['territorio']}"
        else:
            detail = f"{entry['area']} · {entry['subarea']} · {entry['periodo']} · {entry['territorio']}"
        search_index.append(
            {
                "label": entry["titulo"],
                "detail": detail,
                "kind": entry["frecuencia"],
                "href": f"datos/?cuadro={entry['slug']}",
                "keywords": f"{entry['subarea']} {entry['territorio']} {entry['frecuencia']} {unit_short} {kw_str}".strip(),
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
                "nota": "2020 T2–T4 no disponibles; 2024 T3 ausente en la fuente; 2023 T3 usa la primera serie publicada (2,7% frente a 2,6%).",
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

    if serie_tables_count < 12:
        raise AssertionError(f"Expected >=12 serie-column tables, got {serie_tables_count}")
    if not all_parquet_years:
        raise AssertionError("No integer years found across parquets")

    anio_min_all = min(all_parquet_years)
    anio_max_all = max(all_parquet_years)
    current_year = datetime.date.today().year
    anio_max_obs = max(y for y in all_parquet_years if y <= current_year)

    # Helper: subarea catalog summaries per area (deduplicated by base title)
    def area_subareas(area_key: str) -> list[dict[str, Any]]:
        grouped: dict[str, list[dict[str, Any]]] = {}
        for item in catalog_out:
            if item["areaClave"] == area_key:
                grouped.setdefault(item["subareaClave"], []).append(item)
        out = []
        for sk, items in sorted(grouped.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            years_max = max((x["anioFin"] or 0) for x in items)
            years_min = min((x["anioInicio"] or 9999) for x in items if x["anioInicio"])
            ranked = sorted(
                items,
                key=lambda i: (
                    -(i["anioFin"] or 0),
                    unit_rank(i["unidad"]),
                    -((i["anioFin"] - i["anioInicio"]) if i["anioFin"] and i["anioInicio"] else 0),
                    -i["filas"],
                    i["slug"],
                ),
            )
            picked: list[dict[str, Any]] = []
            skipped: list[dict[str, Any]] = []
            seen_base: set[str] = set()
            for x in ranked:
                base_key = strip_accents(re.sub(r"\s+", " ", x["titulo"].lower()).strip())
                if base_key not in seen_base and len(picked) < 5:
                    seen_base.add(base_key)
                    picked.append(x)
                else:
                    skipped.append(x)
            # Backfill from secondary variants ONLY when the subárea has fewer than 5 unique base titles
            if len(picked) < 5 and len(seen_base) < 5:
                for x in skipped:
                    picked.append(x)
                    if len(picked) >= 5:
                        break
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
                            "unidad": compact_unit(x["unidad"]),
                            "territorio": x["territorio"],
                        }
                        for x in picked
                    ],
                }
            )
        return out

    # 2) Economía view (4 distinct macro charts — ZERO overlap with Resumen)
    act_latest_yr = int(
        con.execute(
            f"SELECT MAX(anio) FROM read_parquet('{pq_file('c01010130')}') WHERE valor IS NOT NULL"
        ).fetchone()[0]
    )
    act_pib_row = con.execute(
        f"SELECT valor FROM read_parquet('{pq_file('c01010130')}') "
        f"WHERE anio = {act_latest_yr} AND nivel = 1 AND concepto = 'PRODUCTO INTERNO BRUTO'"
    ).fetchone()
    if act_pib_row is None or act_pib_row[0] is None:
        raise AssertionError(f"Missing PIB total row in c01010130 for {act_latest_yr}")
    act_pib_val = round(float(act_pib_row[0]), 2)
    act_rows = [
        {
            "rama": ACTIVIDAD_SHORT_LABELS.get(str(c).strip(), sanitize_display_text(c)),
            "detalle": sanitize_display_text(c),
            "valor": round(float(v), 2),
        }
        for c, v in con.execute(
            f"SELECT concepto, valor FROM read_parquet('{pq_file('c01010130')}') "
            f"WHERE anio = {act_latest_yr} AND nivel = 2 AND valor IS NOT NULL "
            "ORDER BY valor DESC, concepto ASC"
        ).fetchall()
    ]
    if len(act_rows) != 16:
        raise AssertionError(f"Expected 16 nivel=2 activities in c01010130 ({act_latest_yr}), got {len(act_rows)}")

    # Deuda pública externa por acreedor (c01020401) + interna del TGN (c01030901) — BOTH verified in Millones de dólares
    deuda_recon = con.execute(
        f"SELECT anio, "
        "MAX(CASE WHEN variable = 'total' THEN valor END) AS tot, "
        "SUM(CASE WHEN variable = 'multilateral' THEN valor ELSE 0 END) AS multi, "
        "SUM(CASE WHEN variable = 'bilateral' THEN valor ELSE 0 END) AS bilat, "
        "SUM(CASE WHEN variable IN ('privados','titulos_deuda','fmi','fmi_asignaciones','moneda_depositos') THEN valor ELSE 0 END) AS otros "
        f"FROM read_parquet('{pq_file('c01020401', 'deuda.parquet')}') "
        "WHERE concepto = 'saldo_final' AND valor IS NOT NULL "
        "GROUP BY anio ORDER BY anio"
    ).fetchall()
    if not deuda_recon:
        raise AssertionError("Empty deuda externa series from c01020401")
    deuda_ext_puntos: list[dict[str, Any]] = []
    deuda_ext_totales: list[dict[str, Any]] = []
    for yr, tot, multi, bilat, otros in deuda_recon:
        if tot is None:
            raise AssertionError(f"Missing total saldo_final in c01020401 for {yr}")
        comp_sum = float(multi) + float(bilat) + float(otros)
        if abs(float(tot) - comp_sum) > 1.0:
            raise AssertionError(
                f"c01020401 saldo_final mismatch in {yr}: total={tot} vs components={comp_sum}"
            )
        deuda_ext_totales.append({"anio": int(yr), "valor": round(float(tot), 1)})
        deuda_ext_puntos.append({"anio": int(yr), "categoria": "Multilateral", "valor": round(float(multi), 1)})
        deuda_ext_puntos.append({"anio": int(yr), "categoria": "Bilateral", "valor": round(float(bilat), 1)})
        deuda_ext_puntos.append({"anio": int(yr), "categoria": "Títulos y otros", "valor": round(float(otros), 1)})

    deuda_int_series = [
        {"anio": int(a), "valor": round(float(v), 1)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c01030901', 'stock.parquet')}') "
            "WHERE variable = 'total' AND valor IS NOT NULL ORDER BY anio"
        ).fetchall()
    ]
    if not deuda_int_series:
        raise AssertionError("Empty deuda interna TGN series from c01030901")

    # Recaudación de renta interna por tipo de impuesto (c01030401, miles Bs -> millones Bs)
    trib_raw = con.execute(
        f"SELECT anio, "
        "MAX(CASE WHEN nivel = 1 AND concepto = 'Total' THEN valor END) AS tot, "
        "SUM(CASE WHEN nivel = 2 AND concepto IN ('Valor Agregado (M.Int.)', 'Valor Agregado (Imp.)') THEN valor ELSE 0 END) AS iva, "
        "SUM(CASE WHEN nivel = 2 AND concepto = 'Impuesto a las Utilidades de las Empresas' THEN valor ELSE 0 END) AS iue, "
        "SUM(CASE WHEN nivel = 2 AND concepto = 'Transacciones' THEN valor ELSE 0 END) AS it, "
        "SUM(CASE WHEN nivel = 2 AND concepto IN ('Impuesto Directo a los Hidrocarburos', 'Impuesto Especial a los Hidrocarburos y su Derivados') THEN valor ELSE 0 END) AS idh_iehd "
        f"FROM read_parquet('{pq_file('c01030401')}') "
        "WHERE valor IS NOT NULL GROUP BY anio ORDER BY anio"
    ).fetchall()
    if len(trib_raw) < 35:
        raise AssertionError(f"Unexpected row count in c01030401: {len(trib_raw)}")
    tributos_puntos: list[dict[str, Any]] = []
    tributos_totales: list[dict[str, Any]] = []
    for yr, tot, iva, iue, it_val, idh_iehd in trib_raw:
        if tot is None:
            raise AssertionError(f"Missing Total row in c01030401 for {yr}")
        otros_val = float(tot) - (float(iva) + float(iue) + float(it_val) + float(idh_iehd))
        if otros_val < -1.0:
            raise AssertionError(f"Negative Otros residual in c01030401 for {yr}: {otros_val}")
        otros_val = max(0.0, otros_val)
        tributos_totales.append({"anio": int(yr), "valor": round(float(tot) / 1000.0, 1)})
        tributos_puntos.append({"anio": int(yr), "categoria": "IVA", "valor": round(float(iva) / 1000.0, 1)})
        tributos_puntos.append({"anio": int(yr), "categoria": "IUE", "valor": round(float(iue) / 1000.0, 1)})
        tributos_puntos.append({"anio": int(yr), "categoria": "IT", "valor": round(float(it_val) / 1000.0, 1)})
        tributos_puntos.append({"anio": int(yr), "categoria": "IDH e IEHD", "valor": round(float(idh_iehd) / 1000.0, 1)})
        tributos_puntos.append({"anio": int(yr), "categoria": "Otros", "valor": round(otros_val / 1000.0, 1)})

    # Sistema de intermediación financiera: cartera y depósitos (c01060101 / c01060102, miles Bs -> millones Bs)
    cartera_rows = con.execute(
        f"SELECT anio, valor FROM read_parquet('{pq_file('c01060101')}') "
        "WHERE nivel = 1 AND concepto = 'Total' AND valor IS NOT NULL ORDER BY anio"
    ).fetchall()
    depositos_rows = con.execute(
        f"SELECT anio, valor FROM read_parquet('{pq_file('c01060102')}') "
        "WHERE nivel = 1 AND concepto = 'Total' AND valor IS NOT NULL ORDER BY anio"
    ).fetchall()
    if len(cartera_rows) != 15 or len(depositos_rows) != 15:
        raise AssertionError(
            f"Expected 15 years in c01060101/c01060102, got {len(cartera_rows)}/{len(depositos_rows)}"
        )
    finanzas_puntos = [
        {"anio": int(a), "categoria": "Cartera", "valor": round(float(v) / 1000.0, 1)}
        for a, v in cartera_rows
    ] + [
        {"anio": int(a), "categoria": "Depósitos", "valor": round(float(v) / 1000.0, 1)}
        for a, v in depositos_rows
    ]
    finanzas_puntos.sort(key=lambda r: (r["anio"], r["categoria"]))
    cartera_latest = {"anio": int(cartera_rows[-1][0]), "valor": round(float(cartera_rows[-1][1]) / 1000.0, 1)}
    depositos_latest = {"anio": int(depositos_rows[-1][0]), "valor": round(float(depositos_rows[-1][1]) / 1000.0, 1)}

    economia_view = {
        "kpis": [
            {
                "label": "Cuadros",
                "value": sum(1 for x in catalog_out if x["areaClave"] == "macroeconomico"),
                "delta": "6 subáreas macroeconómicas",
            },
            {
                "label": f"PIB {act_latest_yr}",
                "value": act_pib_val,
                "unit": "%",
                "delta": "Variación real (base 2017)",
                "tone": "accent",
            },
            {
                "label": f"Deuda {deuda_ext_totales[-1]['anio']}",
                "value": deuda_ext_totales[-1]["valor"],
                "unit": "M$",
                "delta": "Externa de mediano y largo plazo",
                "tone": "danger",
            },
            {
                "label": f"Tributos {tributos_totales[-1]['anio']}",
                "value": tributos_totales[-1]["valor"],
                "unit": "MBs",
                "delta": "Recaudación de renta interna",
            },
        ],
        "subareas": area_subareas("macroeconomico"),
        "actividades": {
            "cuadro": "c01010130",
            "titulo": "Variación real por actividad económica",
            "unidad": "Variación porcentual anual (base 2017)",
            "anio": act_latest_yr,
            "ultimo": {"anio": act_latest_yr, "valor": act_pib_val},
            "filas": act_rows,
        },
        "deuda": {
            "cuadro": "c01020401",
            "cuadroInterna": "c01030901",
            "titulo": "Deuda pública externa por acreedor e interna del Tesoro",
            "unidad": "Millones de dólares",
            "nota": "Saldo de cierre de gestión en millones de dólares. La línea de deuda interna muestra el total publicado del Tesoro General (cuyo desglose presenta diferencias menores en la fuente en 1998, 1999, 2005, 2006, 2011 y 2012).",
            "ultimo": {
                "anio": deuda_ext_totales[-1]["anio"],
                "valor": deuda_ext_totales[-1]["valor"],
                "interna": deuda_int_series[-1]["valor"],
            },
            "puntos": deuda_ext_puntos,
            "totales": deuda_ext_totales,
            "interna": deuda_int_series,
        },
        "tributos": {
            "cuadro": "c01030401",
            "titulo": "Recaudación de renta interna por tipo de impuesto",
            "unidad": "Millones de bolivianos",
            "nota": "Otros agrupa valores fiscales, consumo específico, utilidades mineras, régimen complementario y demás conceptos sin duplicar subtotales.",
            "ultimo": tributos_totales[-1],
            "puntos": tributos_puntos,
            "totales": tributos_totales,
        },
        "finanzas": {
            "cuadro": "c01060101",
            "cuadroDepositos": "c01060102",
            "titulo": "Cartera y depósitos del sistema de intermediación financiera",
            "unidad": "Millones de bolivianos",
            "ultimo": {
                "anio": cartera_latest["anio"],
                "cartera": cartera_latest["valor"],
                "depositos": depositos_latest["valor"],
                "valor": cartera_latest["valor"],
            },
            "puntos": finanzas_puntos,
        },
    }

    # 3) Sectores view (4 distinct sectoral charts, including Minería)
    regalias_series = [
        {"anio": int(a), "valor": round(float(v) / 1000.0, 1)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c02020108')}') "
            "WHERE departamento IS NULL AND concepto ILIKE 'C. TOTAL REGALÍAS%' AND valor IS NOT NULL "
            "ORDER BY anio"
        ).fetchall()
    ]

    # CRITICAL: filter strictly trimestre IS NULL AND valor IS NOT NULL (NOT es_agregado = true!)
    mineria_raw = con.execute(
        f"SELECT anio, "
        "SUM(valor) AS tot, "
        "SUM(CASE WHEN medida = 'ORO' THEN valor ELSE 0 END) AS oro, "
        "SUM(CASE WHEN medida = 'PLATA' THEN valor ELSE 0 END) AS plata, "
        "SUM(CASE WHEN medida = 'ZINC' THEN valor ELSE 0 END) AS zinc, "
        "SUM(CASE WHEN medida = 'ESTAÑO' THEN valor ELSE 0 END) AS estano, "
        "SUM(CASE WHEN medida NOT IN ('ORO', 'PLATA', 'ZINC', 'ESTAÑO') THEN valor ELSE 0 END) AS otros "
        f"FROM read_parquet('{pq_file('c02080107')}') "
        "WHERE trimestre IS NULL AND valor IS NOT NULL "
        "GROUP BY anio ORDER BY anio"
    ).fetchall()
    if len(mineria_raw) < 30:
        raise AssertionError(f"Unexpected year count in c02080107: {len(mineria_raw)}")
    mineria_puntos: list[dict[str, Any]] = []
    mineria_totales: list[dict[str, Any]] = []
    for yr, tot, oro, plata, zinc, estano, otros in mineria_raw:
        if abs(float(tot) - (float(oro) + float(plata) + float(zinc) + float(estano) + float(otros))) > 0.5:
            raise AssertionError(f"c02080107 mineral sum mismatch in {yr}")
        mineria_totales.append({"anio": int(yr), "valor": round(float(tot) / 1000.0, 1)})
        mineria_puntos.append({"anio": int(yr), "categoria": "Oro", "valor": round(float(oro) / 1000.0, 1)})
        mineria_puntos.append({"anio": int(yr), "categoria": "Plata", "valor": round(float(plata) / 1000.0, 1)})
        mineria_puntos.append({"anio": int(yr), "categoria": "Zinc", "valor": round(float(zinc) / 1000.0, 1)})
        mineria_puntos.append({"anio": int(yr), "categoria": "Estaño", "valor": round(float(estano) / 1000.0, 1)})
        mineria_puntos.append({"anio": int(yr), "categoria": "Otros", "valor": round(float(otros) / 1000.0, 1)})

    litio_series = [
        {"anio": int(a), "valor": round(float(v), 1)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c02090101')}') "
            "WHERE mes IS NULL AND medida ILIKE '%CARBONATO DE LITIO%' AND valor IS NOT NULL "
            "ORDER BY anio"
        ).fetchall()
    ]
    agro_latest_yr = int(
        con.execute(f"SELECT MAX(anio) FROM read_parquet('{pq_file('c02040105')}')").fetchone()[0]
    )
    agro_top = [
        {"producto": sanitize_display_text(p), "valor": round(float(v) / 1000.0, 1)}
        for p, v in con.execute(
            f"SELECT concepto, valor FROM read_parquet('{pq_file('c02040105')}') "
            f"WHERE anio = {agro_latest_yr} AND nivel = 2 AND valor IS NOT NULL "
            "ORDER BY valor DESC LIMIT 10"
        ).fetchall()
    ]
    sectores_view = {
        "kpis": [
            {
                "label": "Cuadros",
                "value": sum(1 for x in catalog_out if x["areaClave"] == "sectorial"),
                "delta": "9 subáreas productivas",
            },
            {
                "label": f"Minería {mineria_totales[-1]['anio']}",
                "value": mineria_totales[-1]["valor"],
                "unit": "M$",
                "delta": "Valor de producción mineral",
                "tone": "accent",
            },
            {
                "label": f"Litio {litio_series[-1]['anio']}",
                "value": litio_series[-1]["valor"],
                "unit": "t",
                "delta": "Carbonato grado técnico",
            },
            {
                "label": f"Regalías {regalias_series[-1]['anio']}",
                "value": regalias_series[-1]["valor"],
                "unit": "M$",
                "delta": "Hidrocarburos (11% + 1%)",
            },
        ],
        "subareas": area_subareas("sectorial"),
        "regalias": {
            "cuadro": "c02020108",
            "titulo": "Regalías hidrocarburíferas totales",
            "unidad": "Millones de dólares",
            "ultimo": regalias_series[-1],
            "puntos": regalias_series,
        },
        "mineria": {
            "cuadro": "c02080107",
            "titulo": "Valor de la producción nacional de minerales",
            "unidad": "Millones de dólares",
            "ultimo": mineria_totales[-1],
            "puntos": mineria_puntos,
            "totales": mineria_totales,
        },
        "litio": {
            "cuadro": "c02090101",
            "titulo": "Producción de carbonato de litio",
            "unidad": "Toneladas métricas",
            "ultimo": litio_series[-1],
            "puntos": litio_series,
        },
        "agro": {
            "cuadro": "c02040105",
            "titulo": "Principales cultivos por volumen producido",
            "unidad": "Miles de toneladas métricas",
            "anio": agro_latest_yr,
            "ultimo": {"anio": agro_latest_yr, "producto": agro_top[0]["producto"], "valor": agro_top[0]["valor"]},
            "puntos": agro_top,
        },
    }

    # 4) Sociedad view (4 distinct social charts — ZERO overlap with Resumen or KPI #6 c03040101)
    gini_method = SERIE_METHODOLOGY["c03060102"]
    gini_bounds = {
        str(s): (int(y0), int(y1))
        for s, y0, y1 in con.execute(
            f"SELECT CAST(serie AS VARCHAR), MIN(anio), MAX(anio) FROM read_parquet('{pq_file('c03060102')}') "
            "WHERE area_geografica IS NULL AND concepto = 'Índice de Gini' AND valor IS NOT NULL "
            "GROUP BY serie ORDER BY serie"
        ).fetchall()
    }
    gini_series_labels = {
        s: f"Serie {s} ({y0}–{y1}, {gini_method[s]})" if s in gini_method else f"Serie {s} ({y0}–{y1})"
        for s, (y0, y1) in gini_bounds.items()
    }
    gini_puntos = [
        {
            "anio": int(a),
            "serie": str(s),
            "serieLabel": gini_series_labels[str(s)],
            "valor": round(float(v), 3),
        }
        for s, a, v in con.execute(
            f"SELECT CAST(serie AS VARCHAR), anio, valor FROM read_parquet('{pq_file('c03060102')}') "
            "WHERE area_geografica IS NULL AND concepto = 'Índice de Gini' AND valor IS NOT NULL "
            "ORDER BY serie, anio"
        ).fetchall()
    ]
    gini_latest = [p for p in gini_puntos if p["serie"] == "2"][-1]

    salarios_series = [
        {"anio": int(a), "valor": round(float(v), 1)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c03020201')}') "
            "WHERE valor IS NOT NULL ORDER BY anio"
        ).fetchall()
    ]
    if len(salarios_series) < 30:
        raise AssertionError(f"Unexpected row count in c03020201: {len(salarios_series)}")

    matricula_series = [
        {"anio": int(a), "valor": round(float(v))}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c03030203')}') "
            "WHERE municipio IS NULL AND departamento IS NULL AND es_agregado = true "
            "AND valor IS NOT NULL ORDER BY anio"
        ).fetchall()
    ]
    if len(matricula_series) != 26:
        raise AssertionError(
            f"Expected 26 annual total rows from c03030203, got {len(matricula_series)}"
        )

    vacunacion_series = [
        {"anio": int(a), "valor": round(float(v), 1)}
        for a, v in con.execute(
            f"SELECT anio, valor FROM read_parquet('{pq_file('c03040302')}') "
            "WHERE departamento IS NULL AND municipio IS NULL AND provincia IS NULL "
            "AND valor IS NOT NULL ORDER BY anio"
        ).fetchall()
    ]
    if len(vacunacion_series) != 24:
        raise AssertionError(
            f"Expected 24 annual national rows from c03040302, got {len(vacunacion_series)}"
        )

    sociedad_view = {
        "kpis": [
            {
                "label": "Cuadros",
                "value": sum(1 for x in catalog_out if x["areaClave"] == "social"),
                "delta": "10 subáreas sociales",
            },
            {
                "label": f"Gini {gini_latest['anio']}",
                "value": gini_latest["valor"],
                "unit": "dec",
                "delta": "Desigualdad de ingreso nacional",
                "tone": "warn",
            },
            {
                "label": f"Salario {salarios_series[-1]['anio']}",
                "value": round(salarios_series[-1]["valor"]),
                "unit": "Bs",
                "delta": "Salario mínimo nacional mensual",
            },
            {
                "label": f"Matrícula {matricula_series[-1]['anio']}",
                "value": matricula_series[-1]["valor"],
                "unit": "int",
                "delta": "Educación regular total",
                "tone": "accent",
            },
        ],
        "subareas": area_subareas("social"),
        "desigualdad": {
            "cuadro": "c03060102",
            "titulo": "Índice de Gini nacional",
            "unidad": "Índice (0 a 1)",
            "nota": "Se presentan ambas series por cambio de canasta alimentaria (2016–2018 coinciden).",
            "ultimo": {"anio": gini_latest["anio"], "valor": gini_latest["valor"], "serie": gini_latest["serieLabel"]},
            "puntos": gini_puntos,
        },
        "salarios": {
            "cuadro": "c03020201",
            "titulo": "Salario mínimo nacional",
            "unidad": "Bolivianos mensuales",
            "ultimo": salarios_series[-1],
            "puntos": salarios_series,
        },
        "educacion": {
            "cuadro": "c03030203",
            "titulo": "Estudiantes matriculados en educación regular",
            "unidad": "Estudiantes",
            "ultimo": matricula_series[-1],
            "puntos": matricula_series,
        },
        "vacunacion": {
            "cuadro": "c03040302",
            "titulo": "Cobertura de vacuna pentavalente (tercera dosis)",
            "unidad": "Porcentaje (menores de 1 año)",
            "nota": "Cifra preliminar para 2025.",
            "ultimo": vacunacion_series[-1],
            "puntos": vacunacion_series,
        },
    }

    # 5) Datos view metadata (keeps catalog.json as a top-level array for compatibility)
    datos_view = {
        "cuadros": EXPECTED_CUADROS,
        "registros": total_rows,
        "subareas": len(SUBAREA_LABELS),
        "anioMin": anio_min_all,
        "anioMax": anio_max_all,
        "anioMaxObservado": anio_max_obs,
        "kpis": [
            {"label": "Cuadros", "value": EXPECTED_CUADROS, "delta": "Catálogo completo"},
            {"label": "Registros", "value": total_rows, "delta": "Observaciones publicadas"},
            {"label": "Subáreas", "value": len(SUBAREA_LABELS), "delta": "3 áreas temáticas"},
            {
                "label": "Cobertura",
                "value": f"{anio_min_all}–{anio_max_all}",
                "delta": f"Observado hasta {anio_max_obs} · meta {anio_max_all}",
            },
        ],
    }

    # 6) Territorio view (6 ámbitos, 25 multi-year indicators, 343 municipios w/ idh2025, 10 ciudades w/ visitantes; ZERO notaPib)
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

    def lookup_muni_code(raw_d: str, canon_d: str, raw_m: str) -> str | None:
        m_clean = str(raw_m).strip()
        key = f"{raw_d}|{m_clean}"
        if key not in muni_xw:
            key = f"{canon_d}|{m_clean}"
        if key not in muni_xw:
            raise AssertionError(
                f"Unmapped municipal key in municipios_a_ine.csv: raw=({raw_d!r}, {m_clean!r}), canon_d={canon_d!r}"
            )
        tgt, card = muni_xw[key]
        if not tgt or card == "1:0":
            return None
        if tgt not in ine_munis:
            raise AssertionError(
                f"Crosswalk target {tgt!r} for {key!r} missing from ine-dpa/municipios.csv"
            )
        return tgt

    def lookup_muni_ine(raw_d: str, canon_d: str, raw_m: str) -> str | None:
        tgt = lookup_muni_code(raw_d, canon_d, raw_m)
        return ine_munis[tgt] if tgt is not None else None

    def _fmt_num(val: float, fmt: str) -> int | float:
        if fmt == "int":
            return round(val)
        if fmt in ("dec1", "pct1"):
            return round(val, 1)
        if fmt == "dec2":
            return round(val, 2)
        if fmt == "dec3":
            return round(val, 3)
        raise AssertionError(f"Unknown territorio formato: {fmt!r}")

    def build_indicator(
        ind_id: str,
        ambito: str,
        label: str,
        cuadro: str,
        unidad: str,
        formato: str,
        escala: str,
        dept_sql: str,
        *,
        parquet_name: str = "datos.parquet",
        nacional_sql: str | None = None,
        nacional_label: str = "Total nacional",
        expected_depts: int = 9,
        empty_label: str = "Sin dato",
        nota: str | None = None,
        titulo_override: str | None = None,
    ) -> dict[str, Any]:
        pq = pq_file(cuadro, parquet_name)
        rows = con.execute(dept_sql.format(pq=pq)).fetchall()
        by_year_dept: dict[int, dict[str, float]] = {}
        for yr_raw, raw_d, val in rows:
            if yr_raw is None or val is None:
                continue
            mapped = norm_dept(raw_d)
            if mapped is None:
                continue
            code_ine, _ = mapped
            yr = int(yr_raw)
            ymap = by_year_dept.setdefault(yr, {})
            if code_ine in ymap:
                raise AssertionError(
                    f"Duplicate ({yr}, {code_ine}) in territorio indicator {ind_id} ({cuadro})"
                )
            ymap[code_ine] = float(val)
        anios = sorted(by_year_dept)
        if not anios:
            raise AssertionError(f"Zero years for territorio indicator {ind_id} ({cuadro})")
        for yr in anios:
            if len(by_year_dept[yr]) != expected_depts:
                raise AssertionError(
                    f"Expected {expected_depts} depts for {ind_id} ({cuadro}) year {yr}, "
                    f"got {len(by_year_dept[yr])}: {sorted(by_year_dept[yr])}"
                )

        valores: dict[str, list[int | float | None]] = {c: [] for c in sorted(CANONICAL_DEPTOS)}
        for yr in anios:
            ymap = by_year_dept[yr]
            for c in sorted(CANONICAL_DEPTOS):
                v = ymap.get(c)
                valores[c].append(_fmt_num(v, formato) if v is not None else None)

        nacional: list[int | float | None] = []
        if nacional_sql is not None:
            nat_map: dict[int, float] = {}
            for yr_raw, val in con.execute(nacional_sql.format(pq=pq)).fetchall():
                if yr_raw is None or val is None:
                    continue
                yr = int(yr_raw)
                if yr in nat_map:
                    raise AssertionError(
                        f"Duplicate national row for {yr} in {ind_id} ({cuadro})"
                    )
                nat_map[yr] = float(val)
            for yr in anios:
                nv = nat_map.get(yr)
                nacional.append(_fmt_num(nv, formato) if nv is not None else None)
        else:
            for yr in anios:
                nacional.append(_fmt_num(sum(by_year_dept[yr].values()), formato))

        titulo = titulo_override or pkg_meta_by_paquete[paquete_by_code[cuadro]]["titulo"]
        return {
            "id": ind_id,
            "ambito": ambito,
            "label": label,
            "titulo": titulo,
            "unidad": unidad,
            "formato": formato,
            "escala": escala,
            "emptyLabel": empty_label,
            "cuadro": cuadro,
            "nota": nota,
            "anios": anios,
            "nacional": nacional,
            "nacionalLabel": nacional_label,
            "valores": valores,
        }

    indicadores_territorio: list[dict[str, Any]] = [
        # Fiscal (5)
        build_indicator(
            "renta",
            "fiscal",
            "Renta",
            "c01030402",
            "Miles de bolivianos",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND concepto IS NULL AND medida IS NULL AND valor IS NOT NULL",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE departamento IS NULL AND concepto = 'Total' AND medida = 'Total' AND valor IS NOT NULL"
            ),
            nota="Cifras preliminares para 2019–2025. La suma departamental excluye importaciones y recaudación sin dependencia.",
            titulo_override="Recaudación de renta interna por departamento",
        ),
        build_indicator(
            "inversion",
            "fiscal",
            "Inversión",
            "c01030703",
            "Miles de dólares",
            "dec1",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND departamento != 'Nacional sin departamento' AND valor IS NOT NULL",
            nacional_label="Suma departamental",
            nota="Cifras preliminares para 2020–2025. No incluye inversión nacional sin departamento asignado.",
            titulo_override="Inversión pública ejecutada por departamento",
        ),
        build_indicator(
            "coparticipacion",
            "fiscal",
            "Coparticipación",
            "c01030802",
            "Millones de bolivianos",
            "dec1",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND concepto IS NULL AND valor IS NOT NULL",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE departamento IS NULL AND concepto = 'TOTAL MUNICIPIOS' AND valor IS NOT NULL"
            ),
            nota="Cifras preliminares para 2024–2025.",
            titulo_override="Coparticipación tributaria a municipios por departamento",
        ),
        build_indicator(
            "transferencias",
            "fiscal",
            "Transferencias",
            "c01030805",
            "Millones de bolivianos",
            "dec2",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE variable = 'transferencia' AND departamento != 'total' AND municipio = 'total' AND valor IS NOT NULL",
            parquet_name="transferencias_anual.parquet",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE variable = 'transferencia' AND departamento = 'total' AND municipio = 'total' AND valor IS NOT NULL"
            ),
            titulo_override="Transferencias IDH a gobiernos municipales por departamento",
        ),
        build_indicator(
            "regalias",
            "fiscal",
            "Regalías",
            "c02020108",
            "Miles de dólares",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL "
            "AND concepto IN ('A. TOTAL REGALÍA 11%', 'B. TOTAL REGALÍA NAL.COMPENSATORIA 1%') "
            "AND valor IS NOT NULL",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE departamento IS NULL AND concepto = 'C. TOTAL REGALÍAS (11% + 1%) (A+B)' AND valor IS NOT NULL"
            ),
            expected_depts=6,
            empty_label="No percibe",
            nota="Solo 6 departamentos perciben regalías hidrocarburíferas (4 productoras al 11% y Beni y Pando al 1% compensatorio).",
            titulo_override="Regalías hidrocarburíferas por departamento",
        ),
        # Demografía (4)
        build_indicator(
            "poblacion",
            "demografia",
            "Población",
            "c03010101",
            "Habitantes",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND medida = 'Población' AND valor IS NOT NULL",
            nacional_label="Total nacional",
            nota="Resultados censales de 1976, 1992, 2001, 2012 y 2024.",
            titulo_override="Población total por departamento",
        ),
        build_indicator(
            "densidad",
            "demografia",
            "Densidad",
            "c03010103",
            "Habitantes por km²",
            "dec1",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND medida = 'Densidad de la población (hab/Km2)' AND valor IS NOT NULL",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE departamento IS NULL AND medida = 'Densidad de la población (hab/Km2)' AND valor IS NOT NULL"
            ),
            nacional_label="Densidad nacional",
            nota="Años censales 1976, 1992, 2001, 2012 y 2024.",
            titulo_override="Densidad poblacional por departamento",
        ),
        build_indicator(
            "nacimientos",
            "demografia",
            "Nacimientos",
            "c03010201",
            "Nacimientos",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND sexo IS NULL AND valor IS NOT NULL",
            nota="Cifras preliminares para 2024–2025; reflejan año de inscripción en registro civil.",
            titulo_override="Nacimientos inscritos por departamento",
        ),
        build_indicator(
            "defunciones",
            "demografia",
            "Defunciones",
            "c03010206",
            "Defunciones",
            "int",
            "seq_danger",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND valor IS NOT NULL",
            nota="Cifras preliminares para 2025.",
            titulo_override="Defunciones registradas por departamento",
        ),
        # Educación (4)
        build_indicator(
            "matricula",
            "educacion",
            "Matrícula",
            "c03030201",
            "Estudiantes",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND concepto = 'Total' AND sexo IS NULL AND valor IS NOT NULL",
            nota="Cifras preliminares para 2025.",
            titulo_override="Estudiantes matriculados en educación regular",
        ),
        build_indicator(
            "abandono",
            "educacion",
            "Abandono",
            "c03030204",
            "Porcentaje",
            "pct1",
            "seq_danger",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND concepto = 'Total' AND sexo IS NULL AND valor IS NOT NULL",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE departamento IS NULL AND concepto = 'Total' AND sexo IS NULL AND valor IS NOT NULL"
            ),
            nacional_label="Promedio nacional",
            nota="No se registró información en 2020 debido a la clausura del año escolar. Cifra preliminar para 2025.",
            titulo_override="Tasa de abandono escolar en educación regular",
        ),
        build_indicator(
            "unidades",
            "educacion",
            "Escuelas",
            "c03030243",
            "Unidades educativas",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND concepto IS NULL AND valor IS NOT NULL",
            nota="Cifras preliminares para 2025.",
            titulo_override="Unidades educativas de educación regular",
        ),
        build_indicator(
            "bono",
            "educacion",
            "Bono",
            "c03070101",
            "Beneficiarios",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND concepto = 'NÚMERO DE NIÑAS, NIÑOS Y ADOLESCENTES BENEFICIARIOS' "
            "AND valor IS NOT NULL",
            titulo_override="Beneficiarios del Bono Juancito Pinto",
        ),
        # Salud (4)
        build_indicator(
            "partos",
            "salud",
            "Partos",
            "c03040219",
            "Porcentaje",
            "pct1",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND municipio IS NULL AND provincia IS NULL AND valor IS NOT NULL",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE departamento IS NULL AND municipio IS NULL AND provincia IS NULL AND valor IS NOT NULL"
            ),
            nacional_label="Promedio nacional",
            nota="Cifras preliminares para 2025. Valores superiores al 100% obedecen a denominadores proyectados de población.",
            titulo_override="Cobertura de partos atendidos institucionalmente",
        ),
        build_indicator(
            "vacunacion",
            "salud",
            "Vacunación",
            "c03040302",
            "Porcentaje",
            "pct1",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND municipio IS NULL AND provincia IS NULL AND valor IS NOT NULL",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE departamento IS NULL AND municipio IS NULL AND provincia IS NULL AND valor IS NOT NULL"
            ),
            nacional_label="Promedio nacional",
            nota="Cifras preliminares para 2025. Valores superiores al 100% en 2007–2011 obedecen a denominadores proyectados.",
            titulo_override="Cobertura de vacuna pentavalente (tercera dosis)",
        ),
        build_indicator(
            "prenatal",
            "salud",
            "Prenatal",
            "c03040217",
            "Porcentaje",
            "pct1",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND municipio IS NULL AND provincia IS NULL AND valor IS NOT NULL",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE departamento IS NULL AND municipio IS NULL AND provincia IS NULL AND valor IS NOT NULL"
            ),
            nacional_label="Promedio nacional",
            nota="Cifras preliminares para 2025.",
            titulo_override="Cobertura del cuarto control prenatal",
        ),
        build_indicator(
            "establecimientos",
            "salud",
            "Establecimientos",
            "c03040102",
            "Establecimientos",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND concepto LIKE 'Total%' AND valor IS NOT NULL",
            titulo_override="Establecimientos de salud del sistema nacional",
        ),
        # Vivienda (4)
        build_indicator(
            "carencias",
            "vivienda",
            "Carencias",
            "c03060501",
            "Porcentaje",
            "pct1",
            "seq_danger",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND municipio IS NULL AND area_geografica IS NULL AND valor IS NOT NULL",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE departamento IS NULL AND municipio IS NULL AND area_geografica IS NULL AND valor IS NOT NULL"
            ),
            nacional_label="Promedio nacional",
            nota="Necesidades básicas insatisfechas en años censales 1976, 1992, 2001, 2012 y 2024.",
            titulo_override="Población con necesidades básicas insatisfechas",
        ),
        build_indicator(
            "viviendas",
            "vivienda",
            "Viviendas",
            "c03050107",
            "Viviendas",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND concepto IS NULL AND valor IS NOT NULL",
            nota="Cifras preliminares para 2025. Los primeros años presentan ceros en departamentos sin entregas registradas.",
            titulo_override="Viviendas concluidas por departamento",
        ),
        build_indicator(
            "ejecucion",
            "vivienda",
            "Ejecución",
            "c03050108",
            "Millones de bolivianos",
            "dec1",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND concepto IS NULL AND valor IS NOT NULL",
            nota="Cifras preliminares para 2025.",
            titulo_override="Ejecución financiera en vivienda por departamento",
        ),
        build_indicator(
            "desarrollo",
            "vivienda",
            "Desarrollo",
            "c03060502",
            "Índice (0 a 1)",
            "dec3",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND seccion = 'ÍNDICE DE DESARROLLO HUMANO SEGÚN DEPARTAMENTO' "
            "AND valor IS NOT NULL",
            nacional_sql=(
                "SELECT anio, valor FROM read_parquet('{pq}') "
                "WHERE departamento IS NULL AND seccion = 'ÍNDICE DE DESARROLLO HUMANO SEGÚN DEPARTAMENTO' "
                "AND valor IS NOT NULL"
            ),
            nacional_label="Índice nacional",
            titulo_override="Índice de desarrollo humano por departamento",
        ),
        # Conectividad (4)
        build_indicator(
            "internet",
            "conectividad",
            "Internet",
            "c02050106",
            "Conexiones",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND valor IS NOT NULL",
            nota="Cifras preliminares para 2023–2025.",
            titulo_override="Conexiones a internet por departamento",
        ),
        build_indicator(
            "lineas",
            "conectividad",
            "Móviles",
            "c02050104",
            "Líneas",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND valor IS NOT NULL",
            nacional_label="Suma departamental",
            nota="Cifras preliminares para 2023–2025.",
            titulo_override="Líneas móviles activas por departamento",
        ),
        build_indicator(
            "empresas",
            "conectividad",
            "Empresas",
            "c02030103",
            "Empresas",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND valor IS NOT NULL",
            titulo_override="Base empresarial vigente por departamento",
        ),
        build_indicator(
            "nuevas",
            "conectividad",
            "Nuevas",
            "c03020301",
            "Empresas",
            "int",
            "seq_blue",
            "SELECT anio, departamento, valor FROM read_parquet('{pq}') "
            "WHERE departamento IS NOT NULL AND valor IS NOT NULL",
            titulo_override="Nuevas empresas registradas por departamento",
        ),
    ]

    if len(indicadores_territorio) != 25:
        raise AssertionError(f"Expected 25 territorio indicators, got {len(indicadores_territorio)}")

    ambitos_territorio = [
        {"id": "fiscal", "label": "Fiscal", "defaultIndicador": "renta"},
        {"id": "demografia", "label": "Demografía", "defaultIndicador": "poblacion"},
        {"id": "educacion", "label": "Educación", "defaultIndicador": "matricula"},
        {"id": "salud", "label": "Salud", "defaultIndicador": "partos"},
        {"id": "vivienda", "label": "Vivienda", "defaultIndicador": "carencias"},
        {"id": "conectividad", "label": "Conectividad", "defaultIndicador": "internet"},
    ]
    # Validate every indicator ambito & single-word label
    single_word_re = re.compile(r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+$")
    ambito_ids = {a["id"] for a in ambitos_territorio}
    for amb in ambitos_territorio:
        if not single_word_re.fullmatch(amb["label"]):
            raise AssertionError(f"Ambito label is not a single word: {amb['label']!r}")
    for ind in indicadores_territorio:
        if ind["ambito"] not in ambito_ids:
            raise AssertionError(f"Unknown ambito {ind['ambito']!r} in indicator {ind['id']}")
        if not single_word_re.fullmatch(ind["label"]):
            raise AssertionError(f"Indicator label is not a single word: {ind['label']!r}")

    # Municipal table: 343 municipalities joining Censo 2024 + Censo 2012 (c03010104) + ALL 336 IDH 2025 (c01030805)
    pob2012_by_code: dict[str, int] = {}
    for raw_d, raw_m, val in con.execute(
        f"SELECT departamento, municipio, valor FROM read_parquet('{pq_file('c03010104')}') "
        "WHERE anio = 2012 AND area_geografica IS NULL AND municipio IS NOT NULL AND valor IS NOT NULL"
    ).fetchall():
        mapped_d = norm_dept(raw_d)
        if mapped_d is None:
            continue
        _, canon_d = mapped_d
        code_m = lookup_muni_code(str(raw_d).strip(), canon_d, str(raw_m))
        if code_m is None:
            raise AssertionError(f"Unexpected 1:0 municipality in c03010104 (2012): ({raw_d!r}, {raw_m!r})")
        pob2012_by_code[code_m] = round(float(val))

    idh_muni_latest = int(
        con.execute(
            f"SELECT MAX(anio) FROM read_parquet('{pq_file('c01030805', 'transferencias_anual.parquet')}')"
        ).fetchone()[0]
    )
    idh_by_code: dict[str, float] = {}
    for raw_d, raw_m, val in con.execute(
        f"SELECT departamento, municipio, valor FROM read_parquet('{pq_file('c01030805', 'transferencias_anual.parquet')}') "
        f"WHERE anio = {idh_muni_latest} AND variable = 'transferencia' "
        "AND valor IS NOT NULL AND municipio != 'total' AND departamento != 'total'"
    ).fetchall():
        mapped_d = norm_dept(raw_d)
        if mapped_d is None:
            continue
        _, canon_d = mapped_d
        code_m = lookup_muni_code(str(raw_d).strip(), canon_d, str(raw_m))
        if code_m is None:
            raise AssertionError(
                f"Unexpected 1:0 municipality in c01030805 ({idh_muni_latest}): ({raw_d!r}, {raw_m!r})"
            )
        if code_m in idh_by_code:
            raise AssertionError(f"Duplicate municipal IDH transfer code {code_m}")
        idh_by_code[code_m] = round(float(val), 2)

    muni_rows = con.execute(
        f"SELECT departamento, municipio, valor FROM read_parquet('{pq_file('c03010104')}') "
        "WHERE anio = 2024 AND area_geografica IS NULL "
        "AND municipio IS NOT NULL AND valor IS NOT NULL "
        "ORDER BY valor DESC, departamento ASC, municipio ASC"
    ).fetchall()
    municipios_out: list[dict[str, Any]] = []
    seen_muni_codes: set[str] = set()
    for raw_d, raw_m, val in muni_rows:
        mapped_d = norm_dept(raw_d)
        if mapped_d is None:
            continue
        code_d, canon_d = mapped_d
        code_m = lookup_muni_code(str(raw_d).strip(), canon_d, str(raw_m))
        if code_m is None:
            raise AssertionError(
                f"Unexpected 1:0 aggregate municipality in c03010104 (2024): ({raw_d!r}, {raw_m!r})"
            )
        if code_m[:2] != code_d:
            raise AssertionError(f"Muni code {code_m} does not match dept {code_d}")
        if code_m in seen_muni_codes:
            raise AssertionError(f"Duplicate municipio code in c03010104 (2024): {code_m}")
        seen_muni_codes.add(code_m)
        municipios_out.append(
            {
                "codigo": code_m,
                "municipio": ine_munis[code_m],
                "deptoCodigo": code_d,
                "departamento": canon_d,
                "poblacion": round(float(val)),
                "pob2012": pob2012_by_code.get(code_m),
                "idh2025": idh_by_code.get(code_m),
            }
        )
    if len(municipios_out) != 343:
        raise AssertionError(
            f"Expected 343 municipal total rows from c03010104 (2024), got {len(municipios_out)}"
        )
    unmatched_idh = set(idh_by_code) - seen_muni_codes
    if unmatched_idh:
        raise AssertionError(f"IDH transfer municipal codes missing from Censo 2024: {sorted(unmatched_idh)}")
    idh_non_null = sum(1 for m in municipios_out if m["idh2025"] is not None)
    if idh_non_null != 336:
        raise AssertionError(f"Expected 336 non-null idh2025 municipalities, got {idh_non_null}")

    # Build municipios-map.json covering ALL Contable (departamento, municipio) pairs
    municipios_map: dict[str, str] = {}
    for pq_path in contable_muni_parquets:
        pq_sql = str(pq_path).replace("'", "''")
        pairs = con.execute(
            f"SELECT DISTINCT departamento, municipio FROM read_parquet('{pq_sql}') "
            "WHERE departamento IS NOT NULL AND municipio IS NOT NULL"
        ).fetchall()
        for raw_d, raw_m in pairs:
            rd = str(raw_d).strip()
            rm = str(raw_m).strip()
            key = f"{rd}|{rm}"
            if key in municipios_map:
                continue
            mapped_d = norm_dept(rd)
            if mapped_d is None:
                if rm.lower() == "total":
                    municipios_map[key] = "Total"
                    continue
                raise AssertionError(
                    f"Non-total municipality under aggregate department in {pq_path.name}: {key!r}"
                )
            _, canon_d = mapped_d
            canon_m = lookup_muni_ine(rd, canon_d, rm)
            if canon_m is None:
                if rm.lower() == "total":
                    municipios_map[key] = "Total"
                else:
                    raise AssertionError(
                        f"Unexpected non-total 1:0 municipality in {pq_path.name}: {key!r}"
                    )
            else:
                municipios_map[key] = canon_m
    if len(municipios_map) != 360:
        raise AssertionError(
            f"Expected 360 distinct Contable (departamento, municipio) pairs, got {len(municipios_map)}"
        )

    # Capital cities + El Alto: poverty lines (c03060401/por_ciudad.parquet) + hotel visitors (c02060106)
    ciudad_depto_code = {
        "Sucre": "01",
        "La Paz": "02",
        "El Alto": "02",
        "Cochabamba": "03",
        "Oruro": "04",
        "Potosí": "05",
        "Tarija": "06",
        "Santa Cruz": "07",
        "Trinidad": "08",
        "Cobija": "09",
    }
    ciudades_anio = int(
        con.execute(
            f"SELECT MAX(anio) FROM read_parquet('{pq_file('c03060401', 'por_ciudad.parquet')}')"
        ).fetchone()[0]
    )
    vis_concept_map = {
        "COBIJA": "Cobija",
        "EL ALTO": "El Alto",
        "SANTA CRUZ DE LA SIERRA": "Santa Cruz",
        "SUCRE": "Sucre",
        "TRINIDAD": "Trinidad",
    }
    vis_by_city: dict[str, int] = {}
    vis_tot_row = con.execute(
        f"SELECT valor FROM read_parquet('{pq_file('c02060106')}') "
        f"WHERE anio = {ciudades_anio} AND departamento IS NULL AND concepto = 'Total'"
    ).fetchone()
    if vis_tot_row is None or vis_tot_row[0] is None:
        raise AssertionError(f"Missing published Total in c02060106 for {ciudades_anio}")
    for dep_v, con_v, val in con.execute(
        f"SELECT departamento, concepto, valor FROM read_parquet('{pq_file('c02060106')}') "
        f"WHERE anio = {ciudades_anio} AND valor IS NOT NULL "
        "AND ((departamento IS NOT NULL AND concepto IS NULL) OR (departamento IS NULL AND nivel = 1))"
    ).fetchall():
        if dep_v is not None:
            mapped_d = norm_dept(dep_v)
            if mapped_d is None:
                continue
            cname = mapped_d[1]
            if cname in ciudad_depto_code:
                vis_by_city[cname] = round(float(val))
        elif con_v in vis_concept_map:
            vis_by_city[vis_concept_map[con_v]] = round(float(val))
    if len(vis_by_city) != 10 or sum(vis_by_city.values()) != round(float(vis_tot_row[0])):
        raise AssertionError(
            f"c02060106 city sum mismatch for {ciudades_anio}: count={len(vis_by_city)}, "
            f"sum={sum(vis_by_city.values())} vs total={vis_tot_row[0]}"
        )

    city_rows = con.execute(
        f"SELECT lugar, variable, valor FROM read_parquet('{pq_file('c03060401', 'por_ciudad.parquet')}') "
        f"WHERE anio = {ciudades_anio} AND valor IS NOT NULL ORDER BY lugar, variable"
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
        if not city_name or city_name not in ciudad_depto_code:
            continue
        depto_c = ciudad_depto_code[city_name]
        rec = ciudades_map.setdefault(
            city_name,
            {
                "ciudad": city_name,
                "deptoCodigo": depto_c,
                "departamento": CANONICAL_DEPTOS[depto_c],
                "moderada": None,
                "extrema": None,
                "visitantes": vis_by_city.get(city_name),
            },
        )
        if var == "linea_pobreza":
            rec["moderada"] = round(float(val), 1)
        elif var == "linea_pobreza_extrema":
            rec["extrema"] = round(float(val), 1)
    ciudades_out = sorted(ciudades_map.values(), key=lambda r: -(r["moderada"] or 0))
    if len(ciudades_out) != 10:
        raise AssertionError(f"Expected 10 ciudades, got {len(ciudades_out)}")

    omitted_idh = len(municipios_out) - idh_non_null
    territorio_view = {
        "kpis": [
            {"label": "Departamentos", "value": 9, "delta": "212 cuadros departamentales"},
            {"label": "Indicadores", "value": len(indicadores_territorio), "delta": "6 ámbitos · series históricas"},
            {"label": "Municipios", "value": len(municipios_out), "delta": "57 cuadros municipales"},
            {"label": "Ciudades", "value": len(ciudades_out), "delta": "Capitales y El Alto"},
        ],
        "departamentos": [
            {"codigo": code_ine, "departamento": canon}
            for code_ine, canon in sorted(CANONICAL_DEPTOS.items())
        ],
        "ambitos": ambitos_territorio,
        "indicadores": indicadores_territorio,
        "municipios": municipios_out,
        "notaTransferencias": (
            f"{idh_non_null} de {len(municipios_out)} municipios con registro de transferencias IDH en {idh_muni_latest} "
            f"({omitted_idh} autonomías indígenas no figuran desagregadas en la fuente)."
            if omitted_idh > 0
            else f"{idh_non_null} de {len(municipios_out)} municipios con registro de transferencias IDH en {idh_muni_latest}."
        ),
        "ciudades": ciudades_out,
        "ciudadesAnio": ciudades_anio,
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
        "cuadroInterna",
        "cuadroDepositos",
        "clave",
        "codigo",
        "deptoCodigo",
        "defaultIndicador",
        "escala",
        "formato",
    }
    assert_clean_structure(catalog_out, "catalog", ignore_keys)
    assert_clean_structure(search_index, "search_index", ignore_keys)
    assert_clean_structure(resumen_view, "resumen", ignore_keys)
    assert_clean_structure(economia_view, "economia", ignore_keys)
    assert_clean_structure(sectores_view, "sectores", ignore_keys)
    assert_clean_structure(sociedad_view, "sociedad", ignore_keys)
    assert_clean_structure(datos_view, "datos", ignore_keys)
    assert_clean_structure(territorio_view, "territorio", ignore_keys)
    assert_clean_structure(list(municipios_map.values()), "municipios_map", set())

    b_cat = write_json(OUT_DIR / "catalog.json", catalog_out)
    b_idx = write_json(OUT_DIR / "search-index.json", search_index)
    b_muni = write_json(OUT_DIR / "municipios-map.json", dict(sorted(municipios_map.items())))
    write_json(OUT_DIR / "views" / "resumen.json", resumen_view)
    b_eco = write_json(OUT_DIR / "views" / "economia.json", economia_view)
    b_sec = write_json(OUT_DIR / "views" / "sectores.json", sectores_view)
    b_soc = write_json(OUT_DIR / "views" / "sociedad.json", sociedad_view)
    write_json(OUT_DIR / "views" / "datos.json", datos_view)
    b_ter = write_json(OUT_DIR / "views" / "territorio.json", territorio_view)

    csv_bytes = sum(p.stat().st_size for p in (OUT_DIR / "cuadros").rglob("*.csv"))
    pq_bytes = sum(p.stat().st_size for p in (OUT_DIR / "cuadros").rglob("*.parquet"))
    print(
        f"Sync OK: {len(catalog_out)} cuadros, {total_parquets} parquets, {total_rows:,} filas, "
        f"{serie_tables_count} tablas con serie, cobertura {anio_min_all}–{anio_max_all} (obs. {anio_max_obs}) | "
        f"CSV={csv_bytes/1048576:.2f} MB, Parquet={pq_bytes/1048576:.2f} MB, "
        f"catalog={b_cat/1024:.1f} KB, search-index={b_idx/1024:.1f} KB, "
        f"economia={b_eco/1024:.1f} KB, sectores={b_sec/1024:.1f} KB, sociedad={b_soc/1024:.1f} KB, "
        f"territorio={b_ter/1024:.1f} KB, municipios-map={b_muni/1024:.1f} KB ({len(municipios_map)} pares)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
