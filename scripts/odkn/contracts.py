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
EXPECTED_TOTAL_ROWS = 1_543_766
EXPECTED_ETIQUETAS_ROWS = 42_671
EXPECTED_REVISAR_CODES = ("c01060802",)
EXPECTED_STD_PKGS = 622
EXPECTED_MODEL_PKGS = 83
EXPECTED_PARQUET_RESOURCES = 768

HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->")
IPI_CHARS = ("\ufeff", "\u200b", "\u200c", "\u200d")
BIDI_RANGES = ((0x202A, 0x202E), (0x2066, 0x2069), (0xE0000, 0xE007F))

VALIDATOR_PINNED_SHA256 = "7f92df7d6a2118a5b7e5c388aa97de48f6ad31b942abc9e2fc7d344830661f49"
RAW_GITHUB_BASE = "https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main"
REF_HASHES_PATH = pathlib.Path(__file__).resolve().parent / "ref_hashes.json"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def assert_clean_bytes(raw: bytes, label: str, *, forbid_html_comments: bool = True) -> str:
    """Assert UTF-8 without BOM, LF-only endings, and no hidden IPI/HTML comments."""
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
                expected="no zero-width or BOM codepoints",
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
    if forbid_html_comments and HTML_COMMENT_RE.search(text):
        raise FailFastError(
            code="IPI_HTML_COMMENT",
            file=label,
            sha256=digest,
            expected="no HTML comments (<!-- ... -->)",
            observed="matched HTML comment",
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
    ref_meta = json.loads(ref_hashes_path.read_text(encoding="utf-8"))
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
            expected=str(sorted(expected_files)),
            observed=str(sorted(ref_meta.keys())),
        )
    ref_dir = repo_root / "knowledge" / "references" / "ine-dpa"
    loaded: dict[str, list[dict[str, str]]] = {}
    for fname in expected_files:
        meta = ref_meta[fname]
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

    con = duckdb.connect()
    etiq_desc = con.execute(f"DESCRIBE SELECT * FROM '{etiq_path.as_posix()}'").fetchall()
    etiq_cols = [d[0] for d in etiq_desc]
    if etiq_cols != ETIQUETAS_COLUMNS:
        raise FailFastError(
            code="PARQUET_SCHEMA_DRIFT",
            file="datos/etiquetas.parquet",
            sha256=etiq_sha,
            expected=str(ETIQUETAS_COLUMNS),
            observed=str(etiq_cols),
        )
    etiq_row_count, etiq_pkgs, etiq_distinct_cols = con.execute(
        f"SELECT COUNT(*), COUNT(DISTINCT paquete), COUNT(DISTINCT columna) FROM '{etiq_path.as_posix()}'"
    ).fetchone()
    if etiq_row_count == 0 or (strict_counts and etiq_row_count != EXPECTED_ETIQUETAS_ROWS):
        raise FailFastError(
            code="PARQUET_ROW_COUNT_MISMATCH",
            file="datos/etiquetas.parquet",
            sha256=etiq_sha,
            expected=EXPECTED_ETIQUETAS_ROWS if strict_counts else "> 0",
            observed=etiq_row_count,
        )

    cuadros: list[CuadroInfo] = []
    seen_codigos: set[str] = set()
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

    for row in cat_rows:
        codigo = row["codigo"]
        paquete = row["paquete"]
        area = row["area"]
        subarea = row["subarea"]
        if codigo in seen_codigos:
            raise FailFastError(
                code="CATALOGO_DUPLICATE_CODIGO",
                file="datos/catalogo.csv",
                sha256=cat_sha,
                expected="unique codigo",
                observed=codigo,
            )
        seen_codigos.add(codigo)
        if area not in EXPECTED_AREAS:
            raise FailFastError(
                code="CATALOGO_UNKNOWN_AREA",
                file="datos/catalogo.csv",
                sha256=cat_sha,
                expected=str(EXPECTED_AREAS),
                observed=area,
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

        pkg_dir = repo_root / paquete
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
        try:
            dp = json.loads(dp_raw.decode("utf-8"))
        except Exception as exc:
            raise FailFastError(
                code="DATAPACKAGE_INVALID_JSON",
                file=f"{paquete}/datapackage.json",
                sha256=dp_sha,
                expected="valid JSON",
                observed=str(exc),
            ) from exc
        for req_key in ("name", "title", "resources", "sources", "x-cuadro", "x-filas"):
            if req_key not in dp:
                raise FailFastError(
                    code="DATAPACKAGE_MISSING_KEY",
                    file=f"{paquete}/datapackage.json",
                    sha256=dp_sha,
                    expected=f"required key {req_key!r}",
                    observed=sorted(dp.keys()),
                )

        rm_raw = rm_path.read_bytes()
        rm_sha = sha256_bytes(rm_raw)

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
        resources = dp["resources"]
        if not resources:
            raise FailFastError(
                code="DATAPACKAGE_EMPTY_RESOURCES",
                file=f"{paquete}/datapackage.json",
                sha256=dp_sha,
                expected=">= 1 resource",
                observed=0,
            )
        for res in resources:
            res_rel = f"{paquete}/{res['path']}"
            pq_path = repo_root / res_rel
            if not pq_path.is_file():
                raise FailFastError(
                    code="PARQUET_MISSING",
                    file=res_rel,
                    expected="existing Parquet file",
                    observed="missing",
                )
            pq_sha = sha256_file(pq_path)
            pq_bytes = pq_path.stat().st_size
            desc = con.execute(f"DESCRIBE SELECT * FROM '{pq_path.as_posix()}'").fetchall()
            duck_cols = [(d[0], d[1]) for d in desc]
            col_names = [d[0] for d in desc]
            rc = con.execute(f"SELECT COUNT(*) FROM '{pq_path.as_posix()}'").fetchone()[0]
            if rc <= 0:
                raise FailFastError(
                    code="PARQUET_EMPTY",
                    file=res_rel,
                    sha256=pq_sha,
                    expected="> 0 rows",
                    observed=rc,
                )
            # Check Frictionless schema matches actual Parquet columns strictly
            schema = res.get("schema", {})
            fields = schema.get("fields", [])
            if not fields:
                raise FailFastError(
                    code="RESOURCE_SCHEMA_EMPTY",
                    file=f"{paquete}/datapackage.json#{res['name']}",
                    sha256=dp_sha,
                    expected="non-empty schema.fields",
                    observed=fields,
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
            pk = schema.get("primaryKey", [])
            if isinstance(pk, str):
                pk = [pk]
            xv = res.get("x-variables", [])
            xi = res.get("x-identidades", [])
            if is_model:
                oculta_model_vars += sum(1 for v in xv if v.get("oculta_en_fuente"))
                identidades_total += len(xi)
                for ident in xi:
                    if ident.get("no_cumple"):
                        identidades_fail_count += 1
                        identidades_fail_pkgs.add(codigo)
            else:
                if "es_agregado" in col_names:
                    es_agregado_pkgs.append(codigo)
                if "oculta_en_fuente" in col_names:
                    counts = dict(
                        con.execute(
                            f"SELECT oculta_en_fuente, COUNT(*) FROM '{pq_path.as_posix()}' GROUP BY 1"
                        ).fetchall()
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
                    name=res["name"],
                    rel_path=res_rel,
                    sha256=pq_sha,
                    byte_size=pq_bytes,
                    row_count=rc,
                    schema_fields=fields,
                    duckdb_columns=duck_cols,
                    x_variables=xv,
                    x_identidades=xi,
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
