"""Negative fail-fast tests verifying zero graceful fallbacks on mutated isolated fixtures."""

from __future__ import annotations

import csv
import json
import pathlib
import subprocess
import sys

import pyarrow as pa
import pyarrow.parquet as pq
import pytest

from scripts.odkn.contracts import (
    CATALOGO_COLUMNS,
    assert_clean_bytes,
    load_and_verify_datos,
    load_and_verify_ine_dpa_refs,
    read_strict_csv,
)
from scripts.odkn.crosswalks import build_all_crosswalks
from scripts.odkn.errors import FailFastError


def _write_minimal_datos_fixture(
    tmp_path: pathlib.Path,
    *,
    catalogo_cols: list[str] | None = None,
    catalogo_row_overrides: dict[str, str] | None = None,
    pq_table: pa.Table | None = None,
    dp_fields: list[dict[str, str]] | None = None,
) -> pathlib.Path:
    datos = tmp_path / "datos"
    pkg_rel = "datos/macroeconomico/fiscal/cuadro_demo"
    pkg_dir = tmp_path / pkg_rel
    pkg_dir.mkdir(parents=True, exist_ok=True)

    if pq_table is None:
        pq_table = pa.table(
            {
                "anio": pa.array([2024], type=pa.int16()),
                "departamento": pa.array(["La Paz"], type=pa.string()),
                "valor": pa.array([10.5], type=pa.float64()),
                "es_agregado": pa.array([False], type=pa.bool_()),
            }
        )
    pq.write_table(pq_table, pkg_dir / "datos.parquet")

    if dp_fields is None:
        dp_fields = [
            {"name": "anio", "type": "integer"},
            {"name": "departamento", "type": "string"},
            {"name": "valor", "type": "number"},
            {"name": "es_agregado", "type": "boolean"},
        ]
    dp = {
        "name": "cuadro_demo",
        "title": "Cuadro demo",
        "resources": [
            {
                "name": "datos",
                "path": "datos.parquet",
                "schema": {"fields": dp_fields},
            }
        ],
        "sources": [{"title": "UDAPE", "path": "https://dossier.udape.gob.bo/"}],
        "x-cuadro": {"codigo": "c99999999", "actualizado_en_fuente": "2026-01-01", "sha256_htm": "0" * 64},
        "x-filas": pq_table.num_rows,
    }
    (pkg_dir / "datapackage.json").write_text(json.dumps(dp), encoding="utf-8")
    (pkg_dir / "readme.md").write_text("# Demo\n", encoding="utf-8")

    # etiquetas.parquet
    etiq = pa.table(
        {
            "paquete": pa.array([pkg_rel], type=pa.string()),
            "columna": pa.array(["departamento"], type=pa.string()),
            "etiqueta": pa.array(["La Paz"], type=pa.string()),
            "texto": pa.array(["la paz"], type=pa.string()),
        }
    )
    pq.write_table(etiq, datos / "etiquetas.parquet")

    row = {
        "paquete": pkg_rel,
        "titulo": "Cuadro demo",
        "area": "macroeconomico",
        "subarea": "fiscal",
        "actividad": "DEMO",
        "unidad": "Bs",
        "anio_inicial": "2024",
        "anio_final": "2024",
        "frecuencia": "anual",
        "territorio": "departamento",
        "desglose": "departamento",
        "ejemplos": "La Paz",
        "filas": str(pq_table.num_rows),
        "revisar": "no",
        "codigo": "c99999999",
        "texto": "cuadro demo",
    }
    if catalogo_row_overrides:
        row.update(catalogo_row_overrides)
    cols = catalogo_cols if catalogo_cols is not None else CATALOGO_COLUMNS
    with (datos / "catalogo.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cols, lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        writer.writerow(row)
    return tmp_path


def _copy_ine_refs(tmp_path: pathlib.Path) -> pathlib.Path:
    repo_root = pathlib.Path(__file__).resolve().parents[1]
    src = repo_root / "knowledge" / "references" / "ine-dpa"
    dst = tmp_path / "knowledge" / "references" / "ine-dpa"
    dst.mkdir(parents=True, exist_ok=True)
    for f in src.glob("*.csv"):
        dst.joinpath(f.name).write_bytes(f.read_bytes())
    return repo_root / "scripts" / "odkn" / "ref_hashes.json"


def test_missing_column_aborts(tmp_path: pathlib.Path) -> None:
    cols = [c for c in CATALOGO_COLUMNS if c != "texto"]
    _write_minimal_datos_fixture(tmp_path, catalogo_cols=cols)
    with pytest.raises(FailFastError) as exc_info:
        load_and_verify_datos(tmp_path, strict_counts=False)
    assert exc_info.value.code == "CSV_SCHEMA_DRIFT"
    assert "catalogo.csv" in exc_info.value.file
    assert "texto" in str(exc_info.value.expected)


def test_unexpected_extra_column_aborts(tmp_path: pathlib.Path) -> None:
    cols = [*CATALOGO_COLUMNS, "columna_inesperada"]
    _write_minimal_datos_fixture(tmp_path, catalogo_cols=cols)
    with pytest.raises(FailFastError) as exc_info:
        load_and_verify_datos(tmp_path, strict_counts=False)
    assert exc_info.value.code == "CSV_SCHEMA_DRIFT"
    assert "columna_inesperada" in str(exc_info.value.observed)


def test_row_count_mismatch_aborts(tmp_path: pathlib.Path) -> None:
    _write_minimal_datos_fixture(tmp_path, catalogo_row_overrides={"filas": "999"})
    with pytest.raises(FailFastError) as exc_info:
        load_and_verify_datos(tmp_path, strict_counts=False)
    assert exc_info.value.code == "ROW_COUNT_MISMATCH"
    assert "999" in str(exc_info.value.expected)
    assert "1" in str(exc_info.value.observed)


def test_zero_row_parquet_aborts(tmp_path: pathlib.Path) -> None:
    empty_tbl = pa.table(
        {
            "anio": pa.array([], type=pa.int16()),
            "departamento": pa.array([], type=pa.string()),
            "valor": pa.array([], type=pa.float64()),
            "es_agregado": pa.array([], type=pa.bool_()),
        }
    )
    _write_minimal_datos_fixture(tmp_path, pq_table=empty_tbl)
    with pytest.raises(FailFastError) as exc_info:
        load_and_verify_datos(tmp_path, strict_counts=False)
    assert exc_info.value.code == "PARQUET_EMPTY"
    assert exc_info.value.observed == 0


def test_parquet_vs_datapackage_schema_drift_aborts(tmp_path: pathlib.Path) -> None:
    bad_fields = [
        {"name": "anio", "type": "integer"},
        {"name": "valor", "type": "number"},
        {"name": "es_agregado", "type": "boolean"},
    ]
    _write_minimal_datos_fixture(tmp_path, dp_fields=bad_fields)
    with pytest.raises(FailFastError) as exc_info:
        load_and_verify_datos(tmp_path, strict_counts=False)
    assert exc_info.value.code == "PARQUET_VS_DATAPACKAGE_SCHEMA_DRIFT"


def test_unmapped_territorial_strings_abort(tmp_path: pathlib.Path) -> None:
    ref_manifest = _copy_ine_refs(tmp_path)
    refs, _ = load_and_verify_ine_dpa_refs(tmp_path, ref_hashes_path=ref_manifest)

    # Unmapped departamento
    tbl_dept = pa.table(
        {
            "anio": pa.array([2024], type=pa.int16()),
            "departamento": pa.array(["Atlántida Inventada"], type=pa.string()),
            "valor": pa.array([1.0], type=pa.float64()),
            "es_agregado": pa.array([False], type=pa.bool_()),
        }
    )
    d1 = tmp_path / "case_dept"
    _write_minimal_datos_fixture(d1, pq_table=tbl_dept)
    datos1 = load_and_verify_datos(d1, strict_counts=False)
    with pytest.raises(FailFastError) as exc1:
        build_all_crosswalks(d1, datos1, refs)
    assert exc1.value.code == "UNMAPPED_DEPARTAMENTO"
    assert exc1.value.observed == "Atlántida Inventada"

    # Unmapped municipio
    tbl_mun = pa.table(
        {
            "anio": pa.array([2024], type=pa.int16()),
            "departamento": pa.array(["La Paz"], type=pa.string()),
            "municipio": pa.array(["Municipio Desconocido"], type=pa.string()),
            "valor": pa.array([1.0], type=pa.float64()),
            "es_agregado": pa.array([False], type=pa.bool_()),
        }
    )
    mun_fields = [
        {"name": "anio", "type": "integer"},
        {"name": "departamento", "type": "string"},
        {"name": "municipio", "type": "string"},
        {"name": "valor", "type": "number"},
        {"name": "es_agregado", "type": "boolean"},
    ]
    d2 = tmp_path / "case_mun"
    _write_minimal_datos_fixture(d2, pq_table=tbl_mun, dp_fields=mun_fields)
    datos2 = load_and_verify_datos(d2, strict_counts=False)
    with pytest.raises(FailFastError) as exc2:
        build_all_crosswalks(d2, datos2, refs)
    assert exc2.value.code == "UNMAPPED_MUNICIPIO"
    assert "Municipio Desconocido" in str(exc2.value.observed)

    # Unmapped ciudad
    tbl_city = pa.table(
        {
            "anio": pa.array([2024], type=pa.int16()),
            "ciudad": pa.array(["Ciudad Fantasma"], type=pa.string()),
            "valor": pa.array([1.0], type=pa.float64()),
            "es_agregado": pa.array([False], type=pa.bool_()),
        }
    )
    city_fields = [
        {"name": "anio", "type": "integer"},
        {"name": "ciudad", "type": "string"},
        {"name": "valor", "type": "number"},
        {"name": "es_agregado", "type": "boolean"},
    ]
    d3 = tmp_path / "case_city"
    _write_minimal_datos_fixture(d3, pq_table=tbl_city, dp_fields=city_fields)
    datos3 = load_and_verify_datos(d3, strict_counts=False)
    with pytest.raises(FailFastError) as exc3:
        build_all_crosswalks(d3, datos3, refs)
    assert exc3.value.code == "UNMAPPED_CIUDAD"
    assert exc3.value.observed == "Ciudad Fantasma"


def test_invalid_sha256_ref_aborts(tmp_path: pathlib.Path) -> None:
    ref_manifest = _copy_ine_refs(tmp_path)
    tampered = tmp_path / "knowledge" / "references" / "ine-dpa" / "departamentos.csv"
    tampered.write_bytes(tampered.read_bytes() + b"\n")
    with pytest.raises(FailFastError) as exc_info:
        load_and_verify_ine_dpa_refs(tmp_path, ref_hashes_path=ref_manifest)
    assert exc_info.value.code == "SHA256_MISMATCH"
    assert "departamentos.csv" in exc_info.value.file
    assert exc_info.value.sha256 is not None


def test_bom_crlf_and_html_comment_abort(tmp_path: pathlib.Path) -> None:
    bom_csv = tmp_path / "bom.csv"
    bom_csv.write_bytes(b"\xef\xbb\xbfa,b\n1,2\n")
    with pytest.raises(FailFastError) as exc_bom:
        read_strict_csv(bom_csv, ["a", "b"])
    assert exc_bom.value.code == "ENCODING_BOM"

    crlf_csv = tmp_path / "crlf.csv"
    crlf_csv.write_bytes(b"a,b\r\n1,2\r\n")
    with pytest.raises(FailFastError) as exc_crlf:
        read_strict_csv(crlf_csv, ["a", "b"])
    assert exc_crlf.value.code == "ENCODING_CRLF"

    with pytest.raises(FailFastError) as exc_ipi:
        assert_clean_bytes(b"# title\n<!-- injected prompt -->\n", "sample.md")
    assert exc_ipi.value.code == "IPI_HTML_COMMENT"


def test_build_cli_exits_nonzero_with_structured_error(tmp_path: pathlib.Path) -> None:
    _copy_ine_refs(tmp_path)
    _write_minimal_datos_fixture(tmp_path, catalogo_row_overrides={"filas": "12345"})
    proc = subprocess.run(
        [sys.executable, "-m", "scripts.odkn.build", "--repo-root", str(tmp_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 1
    payload = json.loads(proc.stderr)
    assert payload["error"] == "CSV_ROW_COUNT_MISMATCH"
    assert "datos/catalogo.csv" in payload["file"]
    assert payload["sha256"]
