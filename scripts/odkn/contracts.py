"""Strict fail-fast input loaders, encoding guards, and contract checks."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import pathlib
import re
from dataclasses import dataclass
from typing import Any

import duckdb
import pyarrow as pa
import pyarrow.parquet as pq

from scripts.odkn.errors import FailFastError

CATALOGO_COLUMNS = [
    "paquete",
    "titulo",
    "area",
    "subarea",
    "actividad",
    "unidad",
    "anio_inicial",
    "anio_final",
    "frecuencia",
    "territorio",
    "desglose",
    "ejemplos",
    "filas",
    "revisar",
    "codigo",
    "texto",
]

ETIQUETAS_COLUMNS = ["paquete", "columna", "etiqueta", "texto"]

EXPECTED_CATALOGO_ROWS = 705
EXPECTED_SUBAREAS = 25
EXPECTED_AREAS = ("macroeconomico", "sectorial", "social")
EXPECTED_SUBAREAS_BY_AREA: dict[str, frozenset[str]] = {
    "macroeconomico": frozenset({"externo", "financiero", "fiscal", "monetario", "precios", "real"}),
    "sectorial": frozenset(
        {
            "agropecuario_y_forestal",
            "electricidad",
            "hidrocarburos",
            "industria",
            "minero",
            "recursos_evaporiticos",
            "telecomunicaciones",
            "transporte",
            "turismo",
        }
    ),
    "social": frozenset(
        {
            "ciudadania",
            "demografia",
            "educacion",
            "empleo_y_salarios",
            "gasto_social",
            "justicia_y_seguridad",
            "pobreza_y_desigualdad",
            "proteccion_social",
            "salud",
            "vivienda",
        }
    ),
}
EXPECTED_TERRITORIOS = frozenset({"nacional", "departamento", "ciudad", "municipio", "país"})
EXPECTED_FRECUENCIAS = frozenset(
    {"", "anual", "anual y trimestral", "mensual", "trimestral", "por periodos de dos semanas"}
)
EXPECTED_TOTAL_ROWS = 1_543_766
EXPECTED_ETIQUETAS_ROWS = 42_671
EXPECTED_REVISAR_CODES = ("c01060802",)
EXPECTED_STD_PKGS = 622
EXPECTED_MODEL_PKGS = 83
EXPECTED_PARQUET_RESOURCES = 768

CODIGO_RE = re.compile(r"c\d{8}")
URL_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
IPI_CHARS = ("\ufeff", "\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u061c", "\u2060")
BIDI_RANGES = ((0x202A, 0x202E), (0x2066, 0x2069), (0xE0000, 0xE007F))

INTEGER_DUCK_TYPES = frozenset(
    {"TINYINT", "SMALLINT", "INTEGER", "BIGINT", "HUGEINT", "UTINYINT", "USMALLINT", "UINTEGER", "UBIGINT"}
)
NUMBER_DUCK_TYPES = frozenset({"FLOAT", "DOUBLE", *INTEGER_DUCK_TYPES})

VALIDATOR_PINNED_SHA256 = "7f92df7d6a2118a5b7e5c388aa97de48f6ad31b942abc9e2fc7d344830661f49"
RAW_GITHUB_BASE = "https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main"
REF_HASHES_PATH = pathlib.Path(__file__).resolve().parent / "ref_hashes.json"


def sql_quote_path(path: pathlib.Path) -> str:
    """Return a SQL-safe single-quoted literal path for DuckDB."""
    return path.as_posix().replace("'", "''")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def assert_clean_bytes(
    raw: bytes,
    label: str,
    *,
    forbid_html_comments: bool = True,
    require_trailing_lf: bool = True,
) -> str:
    """Assert UTF-8 without BOM, LF-only endings, trailing LF, and no hidden IPI/HTML comments."""
    digest = sha256_bytes(raw)
    if raw.startswith(b"\xef\xbb\xbf"):
        raise FailFastError(
            code="ENCODING_BOM",
            file=label,
            sha256=digest,
            expected="UTF-8 without BOM",
            observed="leading EF BB BF",
        )
    if b"\r" in raw:
        cr_count = raw.count(b"\r")
        raise FailFastError(
            code="ENCODING_CRLF",
            file=label,
            sha256=digest,
            expected="LF-only line endings (no CR bytes)",
            observed=f"found {cr_count} CR bytes",
        )
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise FailFastError(
            code="ENCODING_UTF8",
            file=label,
            sha256=digest,
            expected="valid UTF-8 text",
            observed=str(exc),
        ) from exc

    for ch in IPI_CHARS:
        if ch in text:
            raise FailFastError(
                code="IPI_CHAR",
                file=label,
                sha256=digest,
                expected="no zero-width, directional mark, word-joiner, or BOM codepoints",
                observed=f"U+{ord(ch):04X}",
            )
    for ch in text:
        cp = ord(ch)
        for lo, hi in BIDI_RANGES:
            if lo <= cp <= hi:
                raise FailFastError(
                    code="IPI_BIDI_OR_TAG",
                    file=label,
                    sha256=digest,
                    expected="no BiDi override or Unicode tag characters",
                    observed=f"U+{cp:04X}",
                )
    if forbid_html_comments and ("<!--" in text or HTML_COMMENT_RE.search(text)):
        raise FailFastError(
            code="IPI_HTML_COMMENT",
            file=label,
            sha256=digest,
            expected="no HTML comments or unclosed <!-- markers",
            observed="matched <!--",
        )
    if require_trailing_lf and raw and not raw.endswith(b"\n"):
        raise FailFastError(
            code="ENCODING_MISSING_TRAILING_LF",
            file=label,
            sha256=digest,
            expected="trailing LF newline (0x0A)",
            observed=f"last byte 0x{raw[-1]:02x}",
        )
    return text


def read_strict_csv(
    path: pathlib.Path,
    expected_columns: list[str],
    *,
    min_rows: int = 1,
    exact_rows: int | None = None,
    label: str | None = None,
) -> tuple[list[dict[str, str]], str, int]:
    """Read a BOM-free LF CSV and strictly assert exact headers and row counts."""
    lbl = label or str(path)
    if not path.is_file():
        raise FailFastError(
            code="FILE_MISSING",
            file=lbl,
            expected="existing regular CSV file",
            observed="missing",
        )
    raw = path.read_bytes()
    digest = sha256_bytes(raw)
    text = assert_clean_bytes(raw, lbl, forbid_html_comments=True)
    reader = csv.reader(io.StringIO(text, newline=""))
    try:
        header = next(reader)
    except StopIteration as exc:
        raise FailFastError(
            code="CSV_EMPTY",
            file=lbl,
            sha256=digest,
            expected=f"header {expected_columns}",
            observed="empty file",
        ) from exc
    if header != expected_columns:
        raise FailFastError(
            code="CSV_SCHEMA_DRIFT",
            file=lbl,
            sha256=digest,
            expected=str(expected_columns),
            observed=str(header),
        )
    rows: list[dict[str, str]] = []
    for idx, values in enumerate(reader, start=2):
        if len(values) != len(expected_columns):
            raise FailFastError(
                code="CSV_ROW_WIDTH",
                file=lbl,
                sha256=digest,
                expected=f"{len(expected_columns)} columns on line {idx}",
                observed=f"{len(values)} columns: {values!r}",
            )
        rows.append(dict(zip(expected_columns, values, strict=True)))
    if len(rows) < min_rows:
        raise FailFastError(
            code="CSV_TOO_FEW_ROWS",
            file=lbl,
            sha256=digest,
            expected=f">= {min_rows} data rows",
            observed=len(rows),
        )
    if exact_rows is not None and len(rows) != exact_rows:
        raise FailFastError(
            code="CSV_ROW_COUNT_MISMATCH",
            file=lbl,
            sha256=digest,
            expected=exact_rows,
            observed=len(rows),
        )
    return rows, digest, len(raw)


def write_clean_csv(path: pathlib.Path, columns: list[str], rows: list[dict[str, str]]) -> tuple[str, int]:
    """Write a deterministic BOM-free LF UTF-8 CSV and verify cleanliness."""
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=columns, lineterminator="\n", extrasaction="raise")
    writer.writeheader()
    for row in rows:
        for col in columns:
            val = row[col]
            if not isinstance(val, str):
                raise FailFastError(
                    code="CSV_NON_STRING",
                    file=str(path),
                    expected=f"str for column {col!r}",
                    observed=f"{type(val).__name__}: {val!r}",
                )
        writer.writerow(row)
    raw = buf.getvalue().encode("utf-8")
    assert_clean_bytes(raw, str(path), forbid_html_comments=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return sha256_bytes(raw), len(raw)


def write_parquet_mirror_from_csv(
    csv_path: pathlib.Path,
    parquet_path: pathlib.Path,
    columns: list[str],
) -> tuple[str, int]:
    """Convert a clean UTF-8 CSV to a string-typed Parquet mirror and verify exact parity."""
    rows, csv_sha, _ = read_strict_csv(csv_path, columns, min_rows=1)
    arrays = {col: pa.array([r[col] for r in rows], type=pa.string()) for col in columns}
    table = pa.table(arrays)
    parquet_path.parent.mkdir(parents=True, exist_ok=True)
    pq.write_table(table, parquet_path, compression="snappy")

    # Verify round-trip parity strictly
    rt = pq.read_table(parquet_path)
    if rt.column_names != columns or rt.num_rows != len(rows):
        raise FailFastError(
            code="PARQUET_PARITY_MISMATCH",
            file=str(parquet_path),
            sha256=csv_sha,
            expected=f"cols={columns}, rows={len(rows)}",
            observed=f"cols={rt.column_names}, rows={rt.num_rows}",
        )
    for col in columns:
        rt_vals = rt.column(col).to_pylist()
        src_vals = [r[col] for r in rows]
        if rt_vals != src_vals:
            raise FailFastError(
                code="PARQUET_VALUE_MISMATCH",
                file=str(parquet_path),
                sha256=csv_sha,
                expected=f"exact match for column {col!r}",
                observed="values diverged on round-trip",
            )
    raw = parquet_path.read_bytes()
    return sha256_bytes(raw), len(raw)


@dataclass(frozen=True)
class ParquetResourceInfo:
    codigo: str
    paquete: str
    name: str
    rel_path: str  # relative to repo root, e.g. datos/.../datos.parquet
    sha256: str
    byte_size: int
    row_count: int
    schema_fields: list[dict[str, Any]]
    duckdb_columns: list[tuple[str, str]]
    x_variables: list[dict[str, Any]]
    x_identidades: list[dict[str, Any]]
    primary_key: list[str]
    is_model: bool


@dataclass(frozen=True)
class CuadroInfo:
    row: dict[str, str]
    datapackage: dict[str, Any]
    is_model: bool
    resources: list[ParquetResourceInfo]
    dp_sha256: str
    dp_bytes: int
    readme_sha256: str
    readme_bytes: int


@dataclass(frozen=True)
class VerifiedDatos:
    catalogo_rows: list[dict[str, str]]
    catalogo_sha256: str
    catalogo_bytes: int
    etiquetas_sha256: str
    etiquetas_bytes: int
    etiquetas_row_count: int
    etiquetas_distinct_paquetes: int
    etiquetas_distinct_columnas: int
    cuadros: list[CuadroInfo]
    total_rows: int
    subareas: list[tuple[str, str]]
    std_count: int
    model_count: int
    resource_count: int
    es_agregado_pkgs: list[str]
    oculta_std_counts: dict[str, tuple[int, int]]  # codigo -> (true, false)
    oculta_model_vars: int
    serie_pkgs: list[str]
    identidades_total: int
    identidades_fail_count: int
    identidades_fail_pkgs: list[str]


def verify_sha256_match(path: pathlib.Path, expected_sha: str, label: str) -> bytes:
    if not path.is_file():
        raise FailFastError(
            code="FILE_MISSING",
            file=label,
            expected=f"file with sha256={expected_sha}",
            observed="missing",
        )
    raw = path.read_bytes()
    actual = sha256_bytes(raw)
    if actual != expected_sha:
        raise FailFastError(
            code="SHA256_MISMATCH",
            file=label,
            sha256=actual,
            expected=expected_sha,
            observed=actual,
        )
    return raw


def _assert_safe_rel_path(
    raw_path: Any,
    base_dir: pathlib.Path,
    label: str,
) -> pathlib.Path:
    """Reject traversal, absolute paths, backslashes, URL schemes, NULs, and symlink escapes."""
    if not isinstance(raw_path, str) or not raw_path:
        raise FailFastError(
            code="PATH_TRAVERSAL",
            file=label,
            expected=f"non-empty relative path inside {base_dir.name}/",
            observed=raw_path,
        )
    if (
        "\x00" in raw_path
        or "\\" in raw_path
        or raw_path.startswith("/")
        or URL_SCHEME_RE.match(raw_path) is not None
    ):
        raise FailFastError(
            code="PATH_TRAVERSAL",
            file=label,
            expected=f"safe POSIX relative path inside {base_dir.name}/",
            observed=raw_path,
        )
    pure = pathlib.PurePosixPath(raw_path)
    if pure.is_absolute() or ".." in pure.parts or "." in pure.parts:
        raise FailFastError(
            code="PATH_TRAVERSAL",
            file=label,
            expected=f"relative path without '.' or '..' segments inside {base_dir.name}/",
            observed=raw_path,
        )
    resolved_base = base_dir.resolve()
    resolved_target = (base_dir / pathlib.Path(*pure.parts)).resolve()
    if not resolved_target.is_relative_to(resolved_base) or resolved_target == resolved_base:
        raise FailFastError(
            code="PATH_TRAVERSAL",
            file=label,
            expected=f"path resolving inside {resolved_base.as_posix()}",
            observed=resolved_target.as_posix(),
        )
    return resolved_target


def _assert_frictionless_type_matches(
    field_name: str,
    fr_type: Any,
    duck_type: str,
    file_label: str,
    sha256: str,
) -> None:
    """Assert Frictionless field type is compatible with actual DuckDB/Parquet dtype."""
    if not isinstance(fr_type, str) or not fr_type:
        raise FailFastError(
            code="PARQUET_TYPE_MISMATCH",
            file=file_label,
            sha256=sha256,
            expected=f"non-empty Frictionless type for column {field_name!r}",
            observed=fr_type,
        )
    ft = fr_type.lower()
    dt_upper = duck_type.upper()
    ok = (
        (ft == "string" and dt_upper == "VARCHAR")
        or (ft == "boolean" and dt_upper == "BOOLEAN")
        or (ft == "date" and dt_upper == "DATE")
        or (ft == "integer" and dt_upper in INTEGER_DUCK_TYPES)
        or (ft == "number" and (dt_upper in NUMBER_DUCK_TYPES or dt_upper.startswith("DECIMAL(")))
        or (ft == "datetime" and dt_upper.startswith("TIMESTAMP"))
        or (ft == "time" and dt_upper == "TIME")
    )
    if not ok:
        raise FailFastError(
            code="PARQUET_TYPE_MISMATCH",
            file=file_label,
            sha256=sha256,
            expected=f"column {field_name!r} Frictionless type {ft!r} compatible with Parquet dtype",
            observed=duck_type,
        )


def load_and_verify_ine_dpa_refs(
    repo_root: pathlib.Path,
    ref_hashes_path: pathlib.Path = REF_HASHES_PATH,
) -> tuple[dict[str, list[dict[str, str]]], dict[str, dict[str, Any]]]:
    """Load and SHA-256-verify all pinned local LF ine-dpa reference CSVs."""
    if not ref_hashes_path.is_file():
        raise FailFastError(
            code="REF_MANIFEST_MISSING",
            file=str(ref_hashes_path),
            expected="ref_hashes.json present",
            observed="missing",
        )
    raw_manifest = ref_hashes_path.read_bytes()
    manifest_sha = sha256_bytes(raw_manifest)
    manifest_text = assert_clean_bytes(raw_manifest, str(ref_hashes_path), forbid_html_comments=True)
    try:
        ref_meta = json.loads(manifest_text)
    except json.JSONDecodeError as exc:
        raise FailFastError(
            code="REF_MANIFEST_INVALID",
            file=str(ref_hashes_path),
            sha256=manifest_sha,
            expected="valid JSON object",
            observed=str(exc),
        ) from exc
    if not isinstance(ref_meta, dict):
        raise FailFastError(
            code="REF_MANIFEST_INVALID",
            file=str(ref_hashes_path),
            sha256=manifest_sha,
            expected="JSON object mapping filename -> metadata",
            observed=type(ref_meta).__name__,
        )
    expected_files = [
        "departamentos.csv",
        "provincias.csv",
        "municipios.csv",
        "nombres_a_ine.csv",
        "provincias_a_ine.csv",
        "municipios_a_ine.csv",
    ]
    if sorted(ref_meta.keys()) != sorted(expected_files):
        raise FailFastError(
            code="REF_MANIFEST_DRIFT",
            file=str(ref_hashes_path),
            sha256=manifest_sha,
            expected=str(sorted(expected_files)),
            observed=str(sorted(ref_meta.keys())),
        )
    required_meta_keys = (
        "upstream_url",
        "upstream_sha256",
        "local_sha256",
        "local_bytes",
        "row_count",
        "columns",
        "normalized_crlf_to_lf",
    )
    ref_dir = repo_root / "knowledge" / "references" / "ine-dpa"
    loaded: dict[str, list[dict[str, str]]] = {}
    for fname in expected_files:
        meta = ref_meta[fname]
        if not isinstance(meta, dict):
            raise FailFastError(
                code="REF_MANIFEST_INVALID",
                file=str(ref_hashes_path),
                sha256=manifest_sha,
                expected=f"metadata object for {fname}",
                observed=type(meta).__name__,
            )
        for req_key in required_meta_keys:
            if req_key not in meta:
                raise FailFastError(
                    code="REF_MANIFEST_INVALID",
                    file=str(ref_hashes_path),
                    sha256=manifest_sha,
                    expected=f"required key {req_key!r} for {fname}",
                    observed=sorted(meta.keys()),
                )
        fpath = ref_dir / fname
        verify_sha256_match(fpath, meta["local_sha256"], f"knowledge/references/ine-dpa/{fname}")
        rows, _, _ = read_strict_csv(
            fpath,
            meta["columns"],
            exact_rows=meta["row_count"],
            label=f"knowledge/references/ine-dpa/{fname}",
        )
        loaded[fname] = rows
    return loaded, ref_meta


def load_and_verify_datos(
    repo_root: pathlib.Path,
    *,
    strict_counts: bool = True,
) -> VerifiedDatos:
    """Strictly validate datos/catalogo.csv, datos/etiquetas.parquet, and every cuadro."""
    datos_dir = repo_root / "datos"
    cat_path = datos_dir / "catalogo.csv"
    cat_rows, cat_sha, cat_bytes = read_strict_csv(
        cat_path,
        CATALOGO_COLUMNS,
        min_rows=1,
        exact_rows=EXPECTED_CATALOGO_ROWS if strict_counts else None,
        label="datos/catalogo.csv",
    )

    etiq_path = datos_dir / "etiquetas.parquet"
    if not etiq_path.is_file():
        raise FailFastError(
            code="FILE_MISSING",
            file="datos/etiquetas.parquet",
            expected="existing Parquet file",
            observed="missing",
        )
    etiq_sha = sha256_file(etiq_path)
    etiq_bytes = etiq_path.stat().st_size
    etiq_sql_path = sql_quote_path(etiq_path)

    cuadros: list[CuadroInfo] = []
    seen_codigos: set[str] = set()
    seen_paquetes: set[str] = set()
    subarea_set: set[tuple[str, str]] = set()
    revisar_codes: list[str] = []
    total_rows = 0
    std_count = 0
    model_count = 0
    resource_count = 0
    es_agregado_pkgs: list[str] = []
    oculta_std_counts: dict[str, tuple[int, int]] = {}
    oculta_model_vars = 0
    serie_pkgs: list[str] = []
    identidades_total = 0
    identidades_fail_count = 0
    identidades_fail_pkgs: set[str] = set()

    with duckdb.connect() as con:
        etiq_desc = con.execute(f"DESCRIBE SELECT * FROM '{etiq_sql_path}'").fetchall()
        etiq_cols = [d[0] for d in etiq_desc]
        if etiq_cols != ETIQUETAS_COLUMNS:
            raise FailFastError(
                code="PARQUET_SCHEMA_DRIFT",
                file="datos/etiquetas.parquet",
                sha256=etiq_sha,
                expected=str(ETIQUETAS_COLUMNS),
                observed=str(etiq_cols),
            )
        for col_name, col_type, *_ in etiq_desc:
            if col_type.upper() != "VARCHAR":
                raise FailFastError(
                    code="PARQUET_TYPE_MISMATCH",
                    file="datos/etiquetas.parquet",
                    sha256=etiq_sha,
                    expected=f"column {col_name!r} dtype VARCHAR",
                    observed=col_type,
                )
        etiq_row_count, etiq_pkgs, etiq_distinct_cols = con.execute(
            f"SELECT COUNT(*), COUNT(DISTINCT paquete), COUNT(DISTINCT columna) FROM '{etiq_sql_path}'"
        ).fetchone()
        if etiq_row_count == 0 or (strict_counts and etiq_row_count != EXPECTED_ETIQUETAS_ROWS):
            raise FailFastError(
                code="PARQUET_ROW_COUNT_MISMATCH",
                file="datos/etiquetas.parquet",
                sha256=etiq_sha,
                expected=EXPECTED_ETIQUETAS_ROWS if strict_counts else "> 0",
                observed=etiq_row_count,
            )

        for row in cat_rows:
            codigo = row["codigo"]
            paquete = row["paquete"]
            area = row["area"]
            subarea = row["subarea"]
            frecuencia = row["frecuencia"]
            territorio = row["territorio"]
            if not CODIGO_RE.fullmatch(codigo):
                raise FailFastError(
                    code="CATALOGO_INVALID_CODIGO",
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected="^c\\d{8}$",
                    observed=codigo,
                )
            if codigo in seen_codigos:
                raise FailFastError(
                    code="CATALOGO_DUPLICATE_CODIGO",
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected="unique codigo",
                    observed=codigo,
                )
            seen_codigos.add(codigo)
            if paquete in seen_paquetes:
                raise FailFastError(
                    code="CATALOGO_DUPLICATE_PAQUETE",
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected="unique paquete path",
                    observed=paquete,
                )
            seen_paquetes.add(paquete)
            if area not in EXPECTED_AREAS:
                raise FailFastError(
                    code="CATALOGO_UNKNOWN_AREA",
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected=str(EXPECTED_AREAS),
                    observed=area,
                )
            if subarea not in EXPECTED_SUBAREAS_BY_AREA[area]:
                raise FailFastError(
                    code="CATALOGO_UNKNOWN_SUBAREA",
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected=str(sorted(EXPECTED_SUBAREAS_BY_AREA[area])),
                    observed=f"{area}/{subarea}",
                )
            if territorio not in EXPECTED_TERRITORIOS:
                raise FailFastError(
                    code="CATALOGO_UNKNOWN_TERRITORIO",
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected=str(sorted(EXPECTED_TERRITORIOS)),
                    observed=f"{codigo}: {territorio!r}",
                )
            if frecuencia not in EXPECTED_FRECUENCIAS:
                raise FailFastError(
                    code="CATALOGO_UNKNOWN_FRECUENCIA",
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected=str(sorted(EXPECTED_FRECUENCIAS)),
                    observed=f"{codigo}: {frecuencia!r}",
                )
            subarea_set.add((area, subarea))
            if row["revisar"] == "si":
                revisar_codes.append(codigo)
            elif row["revisar"] != "no":
                raise FailFastError(
                    code="CATALOGO_INVALID_REVISAR",
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected="'si' or 'no'",
                    observed=f"{codigo}: {row['revisar']!r}",
                )

            if not paquete.startswith("datos/"):
                raise FailFastError(
                    code="PATH_TRAVERSAL",
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected="paquete starting with 'datos/'",
                    observed=paquete,
                )
            pkg_dir = _assert_safe_rel_path(paquete[len("datos/") :], datos_dir, "datos/catalogo.csv")
            dp_path = pkg_dir / "datapackage.json"
            rm_path = pkg_dir / "readme.md"
            if not dp_path.is_file() or not rm_path.is_file():
                raise FailFastError(
                    code="PACKAGE_FILE_MISSING",
                    file=paquete,
                    expected="datapackage.json and readme.md present",
                    observed=f"dp={dp_path.is_file()}, readme={rm_path.is_file()}",
                )
            dp_raw = dp_path.read_bytes()
            dp_sha = sha256_bytes(dp_raw)
            dp_text = assert_clean_bytes(
                dp_raw,
                f"{paquete}/datapackage.json",
                forbid_html_comments=True,
                require_trailing_lf=True,
            )
            try:
                dp = json.loads(dp_text)
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise FailFastError(
                    code="DATAPACKAGE_INVALID_JSON",
                    file=f"{paquete}/datapackage.json",
                    sha256=dp_sha,
                    expected="valid JSON",
                    observed=str(exc),
                ) from exc
            if not isinstance(dp, dict):
                raise FailFastError(
                    code="DATAPACKAGE_INVALID_JSON",
                    file=f"{paquete}/datapackage.json",
                    sha256=dp_sha,
                    expected="JSON object",
                    observed=type(dp).__name__,
                )
            for req_key in ("name", "title", "resources", "sources", "x-cuadro", "x-filas"):
                if req_key not in dp:
                    raise FailFastError(
                        code="DATAPACKAGE_MISSING_KEY",
                        file=f"{paquete}/datapackage.json",
                        sha256=dp_sha,
                        expected=f"required key {req_key!r}",
                        observed=sorted(dp.keys()),
                    )
            x_cuadro = dp["x-cuadro"]
            if not isinstance(x_cuadro, dict):
                raise FailFastError(
                    code="DATAPACKAGE_MISSING_KEY",
                    file=f"{paquete}/datapackage.json",
                    sha256=dp_sha,
                    expected="x-cuadro JSON object",
                    observed=type(x_cuadro).__name__,
                )
            if x_cuadro.get("codigo") != codigo:
                raise FailFastError(
                    code="DATAPACKAGE_CODIGO_MISMATCH",
                    file=f"{paquete}/datapackage.json",
                    sha256=dp_sha,
                    expected=codigo,
                    observed=x_cuadro.get("codigo"),
                )
            for xc_key in ("actualizado_en_fuente", "sha256_htm"):
                if xc_key not in x_cuadro or not isinstance(x_cuadro[xc_key], str):
                    raise FailFastError(
                        code="DATAPACKAGE_MISSING_KEY",
                        file=f"{paquete}/datapackage.json",
                        sha256=dp_sha,
                        expected=f"x-cuadro.{xc_key} string",
                        observed=x_cuadro.get(xc_key),
                    )
            dp_x_filas = dp["x-filas"]
            if not isinstance(dp_x_filas, int) or isinstance(dp_x_filas, bool):
                raise FailFastError(
                    code="DATAPACKAGE_X_FILAS_MISMATCH",
                    file=f"{paquete}/datapackage.json",
                    sha256=dp_sha,
                    expected="integer x-filas",
                    observed=dp_x_filas,
                )

            rm_raw = rm_path.read_bytes()
            rm_sha = sha256_bytes(rm_raw)
            assert_clean_bytes(
                rm_raw,
                f"{paquete}/readme.md",
                forbid_html_comments=True,
                require_trailing_lf=True,
            )

            is_model = "x-modelo" in dp
            if is_model:
                model_count += 1
            else:
                std_count += 1

            try:
                expected_filas = int(row["filas"])
            except ValueError as exc:
                raise FailFastError(
                    code="CATALOGO_INVALID_FILAS",
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected="integer filas",
                    observed=f"{codigo}: {row['filas']!r}",
                ) from exc

            pkg_rows = 0
            res_infos: list[ParquetResourceInfo] = []
            seen_res_names: set[str] = set()
            resources = dp["resources"]
            if not isinstance(resources, list) or not resources:
                raise FailFastError(
                    code="DATAPACKAGE_EMPTY_RESOURCES",
                    file=f"{paquete}/datapackage.json",
                    sha256=dp_sha,
                    expected=">= 1 resource",
                    observed=0 if not resources else type(resources).__name__,
                )
            for res in resources:
                if not isinstance(res, dict) or not isinstance(res.get("name"), str) or not res["name"]:
                    raise FailFastError(
                        code="DATAPACKAGE_MISSING_KEY",
                        file=f"{paquete}/datapackage.json",
                        sha256=dp_sha,
                        expected="resource object with non-empty string 'name'",
                        observed=res,
                    )
                res_name = res["name"]
                if res_name in seen_res_names:
                    raise FailFastError(
                        code="DATAPACKAGE_DUPLICATE_RESOURCE_NAME",
                        file=f"{paquete}/datapackage.json",
                        sha256=dp_sha,
                        expected="unique resource name inside datapackage.json",
                        observed=res_name,
                    )
                seen_res_names.add(res_name)
                if "path" not in res:
                    raise FailFastError(
                        code="DATAPACKAGE_MISSING_KEY",
                        file=f"{paquete}/datapackage.json#{res_name}",
                        sha256=dp_sha,
                        expected="resource 'path' field",
                        observed=sorted(res.keys()),
                    )
                pq_path = _assert_safe_rel_path(
                    res["path"],
                    pkg_dir,
                    f"{paquete}/datapackage.json#{res_name}",
                )
                res_rel = f"{paquete}/{res['path']}"
                if not pq_path.is_file():
                    raise FailFastError(
                        code="PARQUET_MISSING",
                        file=res_rel,
                        expected="existing Parquet file",
                        observed="missing",
                    )
                pq_sha = sha256_file(pq_path)
                pq_bytes = pq_path.stat().st_size
                pq_sql_path = sql_quote_path(pq_path)
                desc = con.execute(f"DESCRIBE SELECT * FROM '{pq_sql_path}'").fetchall()
                duck_cols = [(d[0], d[1]) for d in desc]
                duck_type_map = {d[0]: d[1] for d in desc}
                col_names = [d[0] for d in desc]
                rc = con.execute(f"SELECT COUNT(*) FROM '{pq_sql_path}'").fetchone()[0]
                if rc <= 0:
                    raise FailFastError(
                        code="PARQUET_EMPTY",
                        file=res_rel,
                        sha256=pq_sha,
                        expected="> 0 rows",
                        observed=rc,
                    )
                schema = res.get("schema", {})
                fields = schema.get("fields", [])
                if not isinstance(fields, list) or not fields:
                    raise FailFastError(
                        code="RESOURCE_SCHEMA_EMPTY",
                        file=f"{paquete}/datapackage.json#{res_name}",
                        sha256=dp_sha,
                        expected="non-empty schema.fields",
                        observed=fields,
                    )
                for f in fields:
                    if not isinstance(f, dict) or not isinstance(f.get("name"), str) or not f["name"]:
                        raise FailFastError(
                            code="INVALID_FIELD_SPEC",
                            file=f"{paquete}/datapackage.json#{res_name}",
                            sha256=dp_sha,
                            expected="field object with non-empty string 'name'",
                            observed=f,
                        )
                field_names = [f["name"] for f in fields]
                if field_names != col_names:
                    raise FailFastError(
                        code="PARQUET_VS_DATAPACKAGE_SCHEMA_DRIFT",
                        file=res_rel,
                        sha256=pq_sha,
                        expected=str(field_names),
                        observed=str(col_names),
                    )
                for f in fields:
                    _assert_frictionless_type_matches(
                        f["name"],
                        f.get("type"),
                        duck_type_map[f["name"]],
                        res_rel,
                        pq_sha,
                    )

                pk = schema.get("primaryKey", [])
                if isinstance(pk, str):
                    pk = [pk]
                xv = res.get("x-variables")
                xi = res.get("x-identidades")
                if is_model:
                    if not isinstance(xv, list) or not xv:
                        raise FailFastError(
                            code="MODEL_EMPTY_X_VARIABLES",
                            file=f"{paquete}/datapackage.json#{res_name}",
                            sha256=dp_sha,
                            expected="non-empty x-variables list on model resource",
                            observed=xv,
                        )
                    for v in xv:
                        if "oculta_en_fuente" in v:
                            val = v["oculta_en_fuente"]
                            if not isinstance(val, bool):
                                raise FailFastError(
                                    code="INVALID_OCULTA_EN_FUENTE_TYPE",
                                    file=f"{paquete}/datapackage.json#{res_name}",
                                    sha256=dp_sha,
                                    expected="boolean oculta_en_fuente",
                                    observed=f"{type(val).__name__}: {val!r}",
                                )
                            if val:
                                oculta_model_vars += 1
                    xi_list = xi if isinstance(xi, list) else []
                    identidades_total += len(xi_list)
                    for ident in xi_list:
                        if ident.get("no_cumple"):
                            identidades_fail_count += 1
                            identidades_fail_pkgs.add(codigo)
                    xv_list = xv
                else:
                    xv_list = xv if isinstance(xv, list) else []
                    xi_list = xi if isinstance(xi, list) else []
                    if "es_agregado" in col_names:
                        es_agregado_pkgs.append(codigo)
                    if "oculta_en_fuente" in col_names:
                        counts = dict(
                            con.execute(
                                f"SELECT oculta_en_fuente, COUNT(*) FROM '{pq_sql_path}' GROUP BY 1"
                            ).fetchall()
                        )
                        if None in counts:
                            raise FailFastError(
                                code="PARQUET_NULL_OCULTA_EN_FUENTE",
                                file=res_rel,
                                sha256=pq_sha,
                                expected="non-null boolean values in oculta_en_fuente",
                                observed=f"{counts[None]} NULL rows",
                            )
                        oculta_std_counts[codigo] = (int(counts.get(True, 0)), int(counts.get(False, 0)))
                    if "serie" in col_names:
                        serie_pkgs.append(codigo)

                pkg_rows += rc
                resource_count += 1
                res_infos.append(
                    ParquetResourceInfo(
                        codigo=codigo,
                        paquete=paquete,
                        name=res_name,
                        rel_path=res_rel,
                        sha256=pq_sha,
                        byte_size=pq_bytes,
                        row_count=rc,
                        schema_fields=fields,
                        duckdb_columns=duck_cols,
                        x_variables=xv_list,
                        x_identidades=xi_list,
                        primary_key=pk,
                        is_model=is_model,
                    )
                )

            if pkg_rows != expected_filas:
                raise FailFastError(
                    code="ROW_COUNT_MISMATCH",
                    file=paquete,
                    sha256=cat_sha,
                    expected=f"catalogo.csv filas={expected_filas}",
                    observed=f"parquet sum={pkg_rows}",
                )
            if dp_x_filas != pkg_rows:
                raise FailFastError(
                    code="DATAPACKAGE_X_FILAS_MISMATCH",
                    file=f"{paquete}/datapackage.json",
                    sha256=dp_sha,
                    expected=f"x-filas={pkg_rows}",
                    observed=f"x-filas={dp_x_filas}",
                )
            total_rows += pkg_rows
            cuadros.append(
                CuadroInfo(
                    row=row,
                    datapackage=dp,
                    is_model=is_model,
                    resources=res_infos,
                    dp_sha256=dp_sha,
                    dp_bytes=len(dp_raw),
                    readme_sha256=rm_sha,
                    readme_bytes=len(rm_raw),
                )
            )

    subareas = sorted(subarea_set)
    if strict_counts:
        checks = [
            ("SUBAREA_COUNT", len(subareas), EXPECTED_SUBAREAS),
            ("TOTAL_ROWS", total_rows, EXPECTED_TOTAL_ROWS),
            ("STD_PKG_COUNT", std_count, EXPECTED_STD_PKGS),
            ("MODEL_PKG_COUNT", model_count, EXPECTED_MODEL_PKGS),
            ("PARQUET_RESOURCE_COUNT", resource_count, EXPECTED_PARQUET_RESOURCES),
            ("REVISAR_CODES", tuple(sorted(revisar_codes)), EXPECTED_REVISAR_CODES),
        ]
        for code_name, obs, exp in checks:
            if obs != exp:
                raise FailFastError(
                    code=code_name,
                    file="datos/catalogo.csv",
                    sha256=cat_sha,
                    expected=exp,
                    observed=obs,
                )

    return VerifiedDatos(
        catalogo_rows=cat_rows,
        catalogo_sha256=cat_sha,
        catalogo_bytes=cat_bytes,
        etiquetas_sha256=etiq_sha,
        etiquetas_bytes=etiq_bytes,
        etiquetas_row_count=int(etiq_row_count),
        etiquetas_distinct_paquetes=int(etiq_pkgs),
        etiquetas_distinct_columnas=int(etiq_distinct_cols),
        cuadros=cuadros,
        total_rows=total_rows,
        subareas=subareas,
        std_count=std_count,
        model_count=model_count,
        resource_count=resource_count,
        es_agregado_pkgs=sorted(es_agregado_pkgs),
        oculta_std_counts=oculta_std_counts,
        oculta_model_vars=oculta_model_vars,
        serie_pkgs=sorted(serie_pkgs),
        identidades_total=identidades_total,
        identidades_fail_count=identidades_fail_count,
        identidades_fail_pkgs=sorted(identidades_fail_pkgs),
    )
