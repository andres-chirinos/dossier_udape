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

from scripts.odkn.build import build_bundle, normalize_field_spec, pick_accrual, write_text_lf
from scripts.odkn.contracts import (
    CATALOGO_COLUMNS,
    assert_clean_bytes,
    load_and_verify_datos,
    load_and_verify_ine_dpa_refs,
    read_strict_csv,
)
from scripts.odkn.crosswalks import assert_safe_csv_cell, build_all_crosswalks
from scripts.odkn.errors import FailFastError


def _write_minimal_datos_fixture(
    tmp_path: pathlib.Path,
    *,
    catalogo_cols: list[str] | None = None,
    catalogo_row_overrides: dict[str, str] | None = None,
    extra_catalogo_rows: list[dict[str, str]] | None = None,
    pq_table: pa.Table | None = None,
    etiq_table: pa.Table | None = None,
    dp_fields: list[dict[str, str]] | None = None,
    dp_overrides: dict | None = None,
    dp_raw_bytes: bytes | None = None,
    readme_raw_bytes: bytes | None = None,
    res_path: str = "datos.parquet",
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
                "path": res_path,
                "schema": {"fields": dp_fields},
            }
        ],
        "sources": [{"title": "UDAPE", "path": "https://dossier.udape.gob.bo/"}],
        "x-cuadro": {"codigo": "c99999999", "actualizado_en_fuente": "2026-01-01", "sha256_htm": "0" * 64},
        "x-filas": pq_table.num_rows,
    }
    if dp_overrides:
        dp.update(dp_overrides)
    if dp_raw_bytes is not None:
        (pkg_dir / "datapackage.json").write_bytes(dp_raw_bytes)
    else:
        (pkg_dir / "datapackage.json").write_text(json.dumps(dp) + "\n", encoding="utf-8")
    if readme_raw_bytes is not None:
        (pkg_dir / "readme.md").write_bytes(readme_raw_bytes)
    else:
        (pkg_dir / "readme.md").write_text("# Demo\n", encoding="utf-8")

    # etiquetas.parquet
    if etiq_table is None:
        etiq_table = pa.table(
            {
                "paquete": pa.array([pkg_rel], type=pa.string()),
                "columna": pa.array(["departamento"], type=pa.string()),
                "etiqueta": pa.array(["La Paz"], type=pa.string()),
                "texto": pa.array(["la paz"], type=pa.string()),
            }
        )
    pq.write_table(etiq_table, datos / "etiquetas.parquet")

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
        if extra_catalogo_rows:
            for extra in extra_catalogo_rows:
                writer.writerow(extra)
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


def test_valor_and_etiquetas_dtype_drift_abort(tmp_path: pathlib.Path) -> None:
    # valor declared 'number' in datapackage.json but stored as string in Parquet
    d1 = tmp_path / "valor_str"
    bad_tbl = pa.table(
        {
            "anio": pa.array([2024], type=pa.int16()),
            "departamento": pa.array(["La Paz"], type=pa.string()),
            "valor": pa.array(["10.5"], type=pa.string()),
            "es_agregado": pa.array([False], type=pa.bool_()),
        }
    )
    _write_minimal_datos_fixture(d1, pq_table=bad_tbl)
    with pytest.raises(FailFastError) as exc1:
        load_and_verify_datos(d1, strict_counts=False)
    assert exc1.value.code == "PARQUET_TYPE_MISMATCH"
    assert "valor" in exc1.value.expected

    # etiquetas.parquet stored as int64 instead of VARCHAR
    d2 = tmp_path / "etiq_int"
    bad_etiq = pa.table(
        {
            "paquete": pa.array([1], type=pa.int64()),
            "columna": pa.array([2], type=pa.int64()),
            "etiqueta": pa.array([3], type=pa.int64()),
            "texto": pa.array([4], type=pa.int64()),
        }
    )
    _write_minimal_datos_fixture(d2, etiq_table=bad_etiq)
    with pytest.raises(FailFastError) as exc2:
        load_and_verify_datos(d2, strict_counts=False)
    assert exc2.value.code == "PARQUET_TYPE_MISMATCH"
    assert "etiquetas.parquet" in exc2.value.file


def test_path_traversal_aborts(tmp_path: pathlib.Path) -> None:
    for idx, bad_paquete in enumerate(
        [
            "datos/../secret_pkg",
            "/etc/passwd",
            "datos\\macroeconomico\\fiscal\\cuadro_demo",
            "https://evil.example/datos/pkg",
        ]
    ):
        d = tmp_path / f"pkg_trav_{idx}"
        _write_minimal_datos_fixture(d, catalogo_row_overrides={"paquete": bad_paquete})
        with pytest.raises(FailFastError) as exc:
            load_and_verify_datos(d, strict_counts=False)
        assert exc.value.code == "PATH_TRAVERSAL"

    for idx, bad_res in enumerate(
        [
            "../../../../secret.parquet",
            "/tmp/secret.parquet",
            "sub\\datos.parquet",
            "file:///etc/passwd",
        ]
    ):
        d = tmp_path / f"res_trav_{idx}"
        _write_minimal_datos_fixture(d, res_path=bad_res)
        with pytest.raises(FailFastError) as exc:
            load_and_verify_datos(d, strict_counts=False)
        assert exc.value.code == "PATH_TRAVERSAL"


def test_catalogo_and_datapackage_cross_checks_abort(tmp_path: pathlib.Path) -> None:
    # Empty and malformed codigo
    for idx, bad_code in enumerate(["", "bad_code", "c1234"]):
        d = tmp_path / f"bad_code_{idx}"
        _write_minimal_datos_fixture(d, catalogo_row_overrides={"codigo": bad_code})
        with pytest.raises(FailFastError) as exc:
            load_and_verify_datos(d, strict_counts=False)
        assert exc.value.code == "CATALOGO_INVALID_CODIGO"

    # Duplicate paquete with distinct codigo
    d_dup_pkg = tmp_path / "dup_pkg"
    extra = {
        "paquete": "datos/macroeconomico/fiscal/cuadro_demo",
        "titulo": "Cuadro demo 2",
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
        "filas": "1",
        "revisar": "no",
        "codigo": "c99999992",
        "texto": "cuadro demo 2",
    }
    _write_minimal_datos_fixture(d_dup_pkg, extra_catalogo_rows=[extra])
    with pytest.raises(FailFastError) as exc_dup:
        load_and_verify_datos(d_dup_pkg, strict_counts=False)
    assert exc_dup.value.code == "CATALOGO_DUPLICATE_PAQUETE"

    # x-cuadro.codigo mismatch
    d_cod_mm = tmp_path / "dp_cod_mm"
    _write_minimal_datos_fixture(
        d_cod_mm,
        dp_overrides={"x-cuadro": {"codigo": "c00000001", "actualizado_en_fuente": "2026-01-01", "sha256_htm": "0" * 64}},
    )
    with pytest.raises(FailFastError) as exc_mm:
        load_and_verify_datos(d_cod_mm, strict_counts=False)
    assert exc_mm.value.code == "DATAPACKAGE_CODIGO_MISMATCH"

    # x-filas mismatch
    d_xf = tmp_path / "dp_xf"
    _write_minimal_datos_fixture(d_xf, dp_overrides={"x-filas": 999999})
    with pytest.raises(FailFastError) as exc_xf:
        load_and_verify_datos(d_xf, strict_counts=False)
    assert exc_xf.value.code == "DATAPACKAGE_X_FILAS_MISMATCH"

    # Duplicate resource name
    d_dup_res = tmp_path / "dup_res"
    dup_fields = [
        {"name": "anio", "type": "integer"},
        {"name": "departamento", "type": "string"},
        {"name": "valor", "type": "number"},
        {"name": "es_agregado", "type": "boolean"},
    ]
    _write_minimal_datos_fixture(
        d_dup_res,
        dp_overrides={
            "resources": [
                {"name": "datos", "path": "datos.parquet", "schema": {"fields": dup_fields}},
                {"name": "datos", "path": "datos.parquet", "schema": {"fields": dup_fields}},
            ]
        },
    )
    with pytest.raises(FailFastError) as exc_rn:
        load_and_verify_datos(d_dup_res, strict_counts=False)
    assert exc_rn.value.code == "DATAPACKAGE_DUPLICATE_RESOURCE_NAME"

    # Unknown subarea, territorio, frecuencia
    for key, val, expected_code in [
        ("subarea", "criptomonedas", "CATALOGO_UNKNOWN_SUBAREA"),
        ("territorio", "planeta", "CATALOGO_UNKNOWN_TERRITORIO"),
        ("frecuencia", "decenal", "CATALOGO_UNKNOWN_FRECUENCIA"),
    ]:
        d_enum = tmp_path / f"enum_{key}"
        _write_minimal_datos_fixture(d_enum, catalogo_row_overrides={key: val})
        with pytest.raises(FailFastError) as exc_enum:
            load_and_verify_datos(d_enum, strict_counts=False)
        assert exc_enum.value.code == expected_code


def test_model_x_variables_and_oculta_en_fuente_strict(tmp_path: pathlib.Path) -> None:
    fields = [
        {"name": "anio", "type": "integer"},
        {"name": "departamento", "type": "string"},
        {"name": "valor", "type": "number"},
        {"name": "es_agregado", "type": "boolean"},
    ]
    # Model resource with empty x-variables
    d1 = tmp_path / "model_empty_xv"
    _write_minimal_datos_fixture(
        d1,
        dp_overrides={"x-modelo": "demo"},
    )
    with pytest.raises(FailFastError) as exc1:
        load_and_verify_datos(d1, strict_counts=False)
    assert exc1.value.code == "MODEL_EMPTY_X_VARIABLES"

    # Model resource with string "false" for oculta_en_fuente (must reject, not treat as truthy!)
    d2 = tmp_path / "model_str_false"
    _write_minimal_datos_fixture(
        d2,
        dp_overrides={
            "x-modelo": "demo",
            "resources": [
                {
                    "name": "datos",
                    "path": "datos.parquet",
                    "schema": {"fields": fields},
                    "x-variables": [{"codigo": "v1", "oculta_en_fuente": "false"}],
                }
            ],
        },
    )
    with pytest.raises(FailFastError) as exc2:
        load_and_verify_datos(d2, strict_counts=False)
    assert exc2.value.code == "INVALID_OCULTA_EN_FUENTE_TYPE"

    # Standard Parquet with NULL in oculta_en_fuente
    d3 = tmp_path / "std_null_oculta"
    null_tbl = pa.table(
        {
            "anio": pa.array([2024], type=pa.int16()),
            "departamento": pa.array(["La Paz"], type=pa.string()),
            "valor": pa.array([1.0], type=pa.float64()),
            "oculta_en_fuente": pa.array([None], type=pa.bool_()),
        }
    )
    null_fields = [
        {"name": "anio", "type": "integer"},
        {"name": "departamento", "type": "string"},
        {"name": "valor", "type": "number"},
        {"name": "oculta_en_fuente", "type": "boolean"},
    ]
    _write_minimal_datos_fixture(d3, pq_table=null_tbl, dp_fields=null_fields)
    with pytest.raises(FailFastError) as exc3:
        load_and_verify_datos(d3, strict_counts=False)
    assert exc3.value.code == "PARQUET_NULL_OCULTA_EN_FUENTE"


def test_datapackage_and_readme_clean_bytes_enforced(tmp_path: pathlib.Path) -> None:
    d_dp = tmp_path / "dirty_dp"
    _write_minimal_datos_fixture(d_dp, dp_raw_bytes=b'{"x": "<!-- pwn -->"}\r\n')
    with pytest.raises(FailFastError) as exc_dp:
        load_and_verify_datos(d_dp, strict_counts=False)
    assert exc_dp.value.code == "ENCODING_CRLF"

    d_rm = tmp_path / "dirty_rm"
    _write_minimal_datos_fixture(d_rm, readme_raw_bytes=b"# Demo\n<!-- hidden -->\n")
    with pytest.raises(FailFastError) as exc_rm:
        load_and_verify_datos(d_rm, strict_counts=False)
    assert exc_rm.value.code == "IPI_HTML_COMMENT"


def test_crosswalk_whitespace_and_unscoped_1a0_abort(tmp_path: pathlib.Path) -> None:
    ref_manifest = _copy_ine_refs(tmp_path)
    refs, _ = load_and_verify_ine_dpa_refs(tmp_path, ref_hashes_path=ref_manifest)

    # Trailing space in departamento
    d_ws = tmp_path / "ws_dept"
    tbl_ws = pa.table(
        {
            "anio": pa.array([2024], type=pa.int16()),
            "departamento": pa.array(["La Paz "], type=pa.string()),
            "valor": pa.array([1.0], type=pa.float64()),
            "es_agregado": pa.array([False], type=pa.bool_()),
        }
    )
    _write_minimal_datos_fixture(d_ws, pq_table=tbl_ws)
    datos_ws = load_and_verify_datos(d_ws, strict_counts=False)
    with pytest.raises(FailFastError) as exc_ws:
        build_all_crosswalks(d_ws, datos_ws, refs)
    assert exc_ws.value.code == "WHITESPACE_TERRITORIAL_VALUE"

    # Unscoped null-department |Cochabamba outside c03030521
    d_null = tmp_path / "unscoped_coch"
    tbl_null = pa.table(
        {
            "anio": pa.array([2024], type=pa.int16()),
            "departamento": pa.array([None], type=pa.string()),
            "municipio": pa.array(["Cochabamba"], type=pa.string()),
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
    _write_minimal_datos_fixture(d_null, pq_table=tbl_null, dp_fields=mun_fields)
    datos_null = load_and_verify_datos(d_null, strict_counts=False)
    with pytest.raises(FailFastError) as exc_null:
        build_all_crosswalks(d_null, datos_null, refs)
    assert exc_null.value.code == "UNSCOPED_NULL_DEPT_MUNICIPIO"

    # Unscoped municipio="total" with es_agregado=False
    d_tot = tmp_path / "unscoped_tot"
    tbl_tot = pa.table(
        {
            "anio": pa.array([2024], type=pa.int16()),
            "municipio": pa.array(["total"], type=pa.string()),
            "valor": pa.array([1.0], type=pa.float64()),
            "es_agregado": pa.array([False], type=pa.bool_()),
        }
    )
    tot_fields = [
        {"name": "anio", "type": "integer"},
        {"name": "municipio", "type": "string"},
        {"name": "valor", "type": "number"},
        {"name": "es_agregado", "type": "boolean"},
    ]
    _write_minimal_datos_fixture(d_tot, pq_table=tbl_tot, dp_fields=tot_fields)
    datos_tot = load_and_verify_datos(d_tot, strict_counts=False)
    with pytest.raises(FailFastError) as exc_tot:
        build_all_crosswalks(d_tot, datos_tot, refs)
    assert exc_tot.value.code == "UNSCOPED_TOTAL_MUNICIPIO"


def test_ref_hashes_malformed_and_sql_quote_path(tmp_path: pathlib.Path) -> None:
    bad_json = tmp_path / "bad.json"
    bad_json.write_text("{not valid json\n", encoding="utf-8")
    with pytest.raises(FailFastError) as exc_j:
        load_and_verify_ine_dpa_refs(tmp_path, ref_hashes_path=bad_json)
    assert exc_j.value.code == "REF_MANIFEST_INVALID"

    src_manifest = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "odkn" / "ref_hashes.json"
    meta = json.loads(src_manifest.read_text(encoding="utf-8"))
    del meta["departamentos.csv"]["local_sha256"]
    missing_key = tmp_path / "missing_key.json"
    missing_key.write_text(json.dumps(meta) + "\n", encoding="utf-8")
    with pytest.raises(FailFastError) as exc_k:
        load_and_verify_ine_dpa_refs(tmp_path, ref_hashes_path=missing_key)
    assert exc_k.value.code == "REF_MANIFEST_INVALID"

    # Repo directory containing single quote must work without DuckDB ParserException
    quoted_dir = tmp_path / "quote'dir"
    _write_minimal_datos_fixture(quoted_dir)
    datos_q = load_and_verify_datos(quoted_dir, strict_counts=False)
    assert datos_q.total_rows == 1


def test_extended_ipi_trailing_lf_write_text_and_csv_cell_guards(tmp_path: pathlib.Path) -> None:
    # Unclosed HTML comment
    with pytest.raises(FailFastError) as exc_unc:
        assert_clean_bytes(b"# title\n<!-- unclosed\n", "x.md")
    assert exc_unc.value.code == "IPI_HTML_COMMENT"

    # Directional marks & word joiner
    for cp in ("\u200e", "\u200f", "\u061c", "\u2060"):
        with pytest.raises(FailFastError) as exc_ipi:
            assert_clean_bytes(f"ok{cp}\n".encode(), "x.md")
        assert exc_ipi.value.code == "IPI_CHAR"

    # Missing trailing LF
    with pytest.raises(FailFastError) as exc_lf:
        assert_clean_bytes(b"a,b\n1,2", "x.csv")
    assert exc_lf.value.code == "ENCODING_MISSING_TRAILING_LF"

    # write_text_lf must fail fast on CR and missing LF instead of rewriting
    with pytest.raises(FailFastError) as exc_wcr:
        write_text_lf(tmp_path / "cr.md", "hello\r\n")
    assert exc_wcr.value.code == "ENCODING_CRLF"
    with pytest.raises(FailFastError) as exc_wlf:
        write_text_lf(tmp_path / "nolf.md", "hello")
    assert exc_wlf.value.code == "ENCODING_MISSING_TRAILING_LF"

    # assert_safe_csv_cell edge cases
    for bad_cell in ("=1+1", " =1+1", "ok\n=1+1", "-1.2.3", "\tfoo", "-abc"):
        with pytest.raises(FailFastError) as exc_cell:
            assert_safe_csv_cell(bad_cell, "cw.csv")
        assert exc_cell.value.code == "CSV_FORMULA_INJECTION"
    assert_safe_csv_cell("-12.34", "cw.csv")
    assert_safe_csv_cell("La Paz", "cw.csv")


def test_build_helpers_concept_id_field_spec_and_accrual(tmp_path: pathlib.Path) -> None:
    with pytest.raises(FailFastError) as exc_n:
        normalize_field_spec({"type": "string"})
    assert exc_n.value.code == "INVALID_FIELD_SPEC"

    with pytest.raises(FailFastError) as exc_t:
        normalize_field_spec({"name": "valor"})
    assert exc_t.value.code == "INVALID_FIELD_SPEC"

    with pytest.raises(FailFastError) as exc_f1:
        pick_accrual(set(), "demo")
    assert exc_f1.value.code == "SUBAREA_MISSING_FRECUENCIA"

    with pytest.raises(FailFastError) as exc_f2:
        pick_accrual({"decenal"}, "demo")
    assert exc_f2.value.code == "UNKNOWN_FRECUENCIA"

    # Invalid concept_id regex check
    from scripts.odkn.build import CONCEPT_ID_RE

    for bad_id in ("/leading", "datasets/has space", "datasets/a:b", "datasets/a\\b", "datasets/ñ", "_lead", "a\nb", "a$b"):
        assert CONCEPT_ID_RE.fullmatch(bad_id) is None, f"Should reject {bad_id!r}"

    # Verify build_bundle fails fast on unknown subarea with strict_counts=False
    _copy_ine_refs(tmp_path)
    _write_minimal_datos_fixture(tmp_path, catalogo_row_overrides={"subarea": "criptomonedas"})
    with pytest.raises(FailFastError) as exc_sub:
        build_bundle(tmp_path, strict_counts=False)
    assert exc_sub.value.code == "CATALOGO_UNKNOWN_SUBAREA"
