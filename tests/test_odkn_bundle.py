"""Positive integration & invariant tests for the dossier_udape ODKN v0.4 / OKF v0.3 bundle."""

from __future__ import annotations

import csv
import json
import pathlib
import re
import subprocess
import sys

import duckdb
import pyarrow.parquet as pq
import yaml

from scripts.odkn.contracts import (
    VALIDATOR_PINNED_SHA256,
    assert_clean_bytes,
    load_and_verify_datos,
    load_and_verify_ine_dpa_refs,
    sha256_file,
)
from scripts.odkn.crosswalks import CROSSWALK_COLUMNS

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
KNOWLEDGE = REPO_ROOT / "knowledge"
CONCEPT_ID_RE = re.compile(r"^[a-z0-9][a-z0-9/_-]*$")
RFC3339_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(Z|[+-]\d{2}:\d{2})$")
DOTDOT_RE = re.compile(r"(^|[\s:/'\"])(\.\.)($|[\s/'\"])")
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def _split_frontmatter(path: pathlib.Path) -> tuple[dict | None, str]:
    text = path.read_text(encoding="utf-8")
    m = FRONTMATTER_RE.match(text)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)), text[m.end() :]


def test_datos_invariants_exact() -> None:
    datos = load_and_verify_datos(REPO_ROOT, strict_counts=True)
    assert len(datos.cuadros) == 705
    assert len(datos.subareas) == 25
    assert datos.total_rows == 1_543_766
    assert datos.std_count == 622
    assert datos.model_count == 83
    assert datos.resource_count == 768
    assert datos.etiquetas_row_count == 42_671
    assert datos.identidades_total == 843
    assert datos.identidades_fail_count == 152
    assert len(datos.identidades_fail_pkgs) == 49
    assert sorted(datos.oculta_std_counts.keys()) == ["c01020215", "c01030502", "c01060807"]
    assert datos.oculta_model_vars == 42
    assert len(datos.es_agregado_pkgs) == 499
    assert len(datos.serie_pkgs) == 12


def test_bundle_limits_hygiene_and_no_dotdot() -> None:
    files = [p for p in KNOWLEDGE.rglob("*") if p.is_file()]
    total_bytes = sum(p.stat().st_size for p in files)
    assert len(files) < 2000, f"Too many files: {len(files)}"
    assert total_bytes < 50 * 1024 * 1024, f"Bundle too large: {total_bytes}"
    assert not (KNOWLEDGE / "validate.py").exists(), "validate.py must never live inside knowledge/"

    for fpath in files:
        if fpath.suffix.lower() in (".md", ".csv", ".yaml", ".yml", ".json"):
            text = assert_clean_bytes(fpath.read_bytes(), str(fpath), forbid_html_comments=True)
            if fpath.suffix.lower() in (".yaml", ".yml", ".json"):
                assert not DOTDOT_RE.search(text), f"Forbidden '..' path in {fpath}"
            if fpath.suffix.lower() == ".md":
                fm, body = _split_frontmatter(fpath)
                if fpath.parent == KNOWLEDGE and fpath.name == "index.md":
                    assert fm is not None
                    assert fm["okf_version"] == "0.3"
                    assert fm["license"] == "MIT"
                    assert fm["x-odkn"]["tlp_ceiling"] == "TLP:CLEAR"
                    assert fm["x-odkn"]["trust_policy"] == "gradual"
                    assert fm["x-odkn"]["type_map"] == {"Classification": "data", "Crosswalk": "data"}
                elif fpath.name in ("index.md", "log.md"):
                    assert fm is None, f"Subdir index/log must not have frontmatter: {fpath}"
                else:
                    assert fm is not None, f"Missing frontmatter: {fpath}"
                    assert fm["status"] == "draft"
                    assert "verified" not in fm, f"Forbidden verified[] on agent output: {fpath}"
                    assert "TLP:CLEAR" in fm["tags"]
                    assert RFC3339_RE.match(str(fm["generated"]["at"]))
                    cid = fpath.relative_to(KNOWLEDGE).with_suffix("").as_posix()
                    assert CONCEPT_ID_RE.match(cid), f"Invalid concept_id: {cid}"
                    # Check YAML frontmatter contains no '..' path escape
                    fm_yaml = fpath.read_text(encoding="utf-8").split("---\n", 2)[1]
                    assert ".." not in fm_yaml, f"Forbidden '..' in frontmatter of {fpath}"
                    # Check named footnotes resolve to sources[].id (no numbered footnotes)
                    src_ids = {s["id"] for s in fm.get("sources", [])}
                    assert all(not sid.isdigit() for sid in src_ids)
                    for fn_ref in re.findall(r"\[\^([^\]]+)\]", body):
                        assert fn_ref in src_ids, f"Unresolved footnote [^{fn_ref}] in {fpath}"


def test_plane2_sidecars_and_zero_verified() -> None:
    access_files = sorted((KNOWLEDGE / ".odkn" / "access").rglob("*.access.json"))
    policy_files = sorted((KNOWLEDGE / ".odkn" / "policy").rglob("*.policy.json"))
    assert len(access_files) == 39  # 26 datasets + 7 classifications + 6 crosswalks
    assert len(policy_files) == 72  # all concepts (26+7+6+14+6+9+3+1)
    for af in access_files:
        doc = json.loads(af.read_text(encoding="utf-8"))
        assert doc["schema_version"] == "0.4"
        assert CONCEPT_ID_RE.match(doc["concept_id"])
        for res in doc["resources"]:
            dref = res["distribution_ref"]
            assert not dref.startswith("/"), f"Leading '/' in locatorRef: {dref}"
            assert not dref.startswith("http://"), f"Non-TLS locatorRef: {dref}"
            assert res["max_bytes_hint"] >= 1
    for pf in policy_files:
        doc = json.loads(pf.read_text(encoding="utf-8"))
        assert doc["schema_version"] == "0.3"
        assert doc["authoritative"] is False
        assert doc["access_tier_hint"] == "L0"
        assert doc["client_guardrails"] == {
            "allow_external_llm_context": True,
            "has_personal_data": False,
        }
    manifest = json.loads((KNOWLEDGE / ".odkn" / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["schema_version"] == "0.3"
    run_meta = json.loads((KNOWLEDGE / ".odkn" / "drift" / "_run.json").read_text(encoding="utf-8"))
    assert run_meta["run_at"] == manifest["generated_at"]
    assert (KNOWLEDGE / ".odkn" / "drift" / "datasets" / "dim_cuadros.json").is_file()


def test_csv_parquet_parity_for_all_tables() -> None:
    # Classifications + crosswalks + dim_cuadros
    csv_paths = [
        KNOWLEDGE / "datasets" / "dim_cuadros.csv",
        *sorted((KNOWLEDGE / "classifications").glob("*.csv")),
        *sorted((KNOWLEDGE / "crosswalks").glob("*.csv")),
    ]
    assert len(csv_paths) == 14
    for csv_path in csv_paths:
        pq_path = csv_path.with_suffix(".parquet")
        assert pq_path.is_file(), f"Missing parquet mirror: {pq_path}"
        with csv_path.open(encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            cols = reader.fieldnames
            assert cols is not None
            csv_rows = list(reader)
        tbl = pq.read_table(pq_path)
        assert tbl.column_names == cols
        assert tbl.num_rows == len(csv_rows)
        for col in cols:
            assert tbl.column(col).to_pylist() == [r[col] for r in csv_rows]
        if csv_path.parent.name in ("classifications", "crosswalks"):
            assert "valid_from" in cols and "valid_to" in cols


def _load_cw(name: str) -> dict[str, dict[str, str]]:
    p = KNOWLEDGE / "crosswalks" / f"{name}.csv"
    with p.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == CROSSWALK_COLUMNS
        rows = list(reader)
    out = {r["source_code"]: r for r in rows}
    assert len(out) == len(rows), f"Duplicate source_code in {name}.csv"
    return out


def test_crosswalks_100pct_coverage_over_datos() -> None:
    datos = load_and_verify_datos(REPO_ROOT, strict_counts=True)
    load_and_verify_ine_dpa_refs(REPO_ROOT)

    cw_dept = _load_cw("departamentos_a_ine")
    cw_mun = _load_cw("municipios_a_ine")
    cw_prov = _load_cw("provincias_a_ine")
    cw_city = _load_cw("ciudades_a_ine")
    cw_pais = _load_cw("paises_estandar")
    cw_lugar = _load_cw("lugares_a_ine")

    assert len(cw_dept) == 24
    assert len(cw_mun) == 914
    assert len(cw_prov) == 151
    assert len(cw_city) == 13
    assert len(cw_pais) == 44
    assert len(cw_lugar) == 40

    # Verify Chuquisaca|J.A. de Padilla maps to Azurduy (0102), NOT Tomina (0104)
    assert cw_prov["Chuquisaca|Azurduy"]["target_code"] == "0102"
    assert cw_prov["Chuquisaca|Azurduy"]["cardinality"] == "N:1"
    assert cw_prov["Chuquisaca|J.A. de Padilla"]["target_code"] == "0102"
    assert cw_prov["Chuquisaca|J.A. de Padilla"]["cardinality"] == "N:1"
    assert cw_prov["Chuquisaca|Tomina"]["target_code"] == "0104"
    assert cw_prov["Chuquisaca|Tomina"]["cardinality"] == "1:1"

    # Verify zero multi-table collisions in c03060401 (departments vs capital cities)
    expected_collisions = {
        "cochabamba": ("03", "030101"),
        "la_paz": ("02", "020101"),
        "oruro": ("04", "040101"),
        "potosi": ("05", "050101"),
        "santa_cruz": ("07", "070101"),
        "tarija": ("06", "060101"),
    }
    for name, (dept_code, city_code) in expected_collisions.items():
        assert cw_lugar[f"c03060401/por_departamento|{name}"]["target_code"] == dept_code
        assert cw_lugar[f"c03060401/por_ciudad|{name}"]["target_code"] == city_code
    assert cw_lugar["c03060401/por_departamento|el_alto"]["target_code"] == "020105"
    assert cw_lugar["c03060401/por_ciudad|el_alto"]["target_code"] == "020105"
    assert cw_lugar["c03060401/por_ciudad|sucre"]["target_code"] == "010101"
    assert cw_lugar["c03060401/por_ciudad|cobija"]["target_code"] == "090101"
    assert cw_lugar["c03060401/por_ciudad|trinidad"]["target_code"] == "080101"

    # Verify homonyms map cleanly to distinct target codes
    assert cw_mun["Santa Cruz|El Puente"]["target_code"] == "071503"
    assert cw_mun["Tarija|El Puente"]["target_code"] == "060502"
    # Verify c03030521 departmental totals in municipio are explicitly 1:0
    for dep_total in ("Cochabamba", "Oruro", "Potosí", "Tarija"):
        assert cw_mun[f"|{dep_total}"]["cardinality"] == "1:0"
        assert cw_mun[f"|{dep_total}"]["target_code"] == ""
    # Verify AIOC/TIOC and typo overrides use /rules/normalizacion_municipal.md
    for key in (
        "La Paz|Tiawanacu",
        "Beni|Huaracaje",
        "Potosí|Acacio",
        "Beni|TIOC Territorio Indígena Multiétnico",
        "Cochabamba|TIOC Raqaypampa",
        "Potosí|TIOC Jatun Ayllu Yura",
        "Santa Cruz|Ascención de Guarayos",
        "Santa Cruz|AIOC Kereimba Iyaambae)",
    ):
        assert cw_mun[key]["rule_ref"] == "/rules/normalizacion_municipal.md", f"Bad rule_ref on {key}"
    assert cw_mun["Santa Cruz|AIOC Kereimba Iyaambae)"]["target_code"] == "070705"
    assert cw_pais["Paíaes Bajos (Holanda)"]["target_code"] == "NLD"
    assert cw_pais["Bolivia (Reimportaciones)"]["target_code"] == "BOL"
    assert cw_pais["Bolivia (Reimportaciones)"]["cardinality"] == "1:1"
    assert cw_city["El Alto"]["target_code"] == "020105"
    assert cw_city["Conurbación La Paz(1)"]["cardinality"] == "1:0"

    # Full scan over all 768 Parquet resources including prov_cw == mun_cw[:4] invariant
    from scripts.odkn.contracts import sql_quote_path

    with duckdb.connect() as con:
        for cuadro in datos.cuadros:
            for res in cuadro.resources:
                pq_str = sql_quote_path(REPO_ROOT / res.rel_path)
                cols = [c[0] for c in res.duckdb_columns]
                if "departamento" in cols:
                    for (v,) in con.execute(
                        f"SELECT DISTINCT departamento FROM '{pq_str}' WHERE departamento IS NOT NULL"
                    ).fetchall():
                        assert str(v) in cw_dept, f"Unmapped departamento {v!r} in {res.rel_path}"
                if "ciudad" in cols:
                    for (v,) in con.execute(
                        f"SELECT DISTINCT ciudad FROM '{pq_str}' WHERE ciudad IS NOT NULL"
                    ).fetchall():
                        assert str(v) in cw_city, f"Unmapped ciudad {v!r} in {res.rel_path}"
                if "pais" in cols:
                    for (v,) in con.execute(
                        f"SELECT DISTINCT pais FROM '{pq_str}' WHERE pais IS NOT NULL"
                    ).fetchall():
                        assert str(v) in cw_pais, f"Unmapped pais {v!r} in {res.rel_path}"
                if "lugar" in cols:
                    for (v,) in con.execute(
                        f"SELECT DISTINCT lugar FROM '{pq_str}' WHERE lugar IS NOT NULL"
                    ).fetchall():
                        assert f"{res.codigo}/{res.name}|{v}" in cw_lugar, f"Unmapped lugar {v!r} in {res.rel_path}"
                if "municipio" in cols:
                    d_expr = "COALESCE(departamento, '')" if "departamento" in cols else "''"
                    for d, m in con.execute(
                        f"SELECT DISTINCT {d_expr}, municipio FROM '{pq_str}' WHERE municipio IS NOT NULL"
                    ).fetchall():
                        assert f"{d}|{m}" in cw_mun, f"Unmapped municipio ({d!r}, {m!r}) in {res.rel_path}"
                if "provincia" in cols:
                    d_expr = "COALESCE(departamento, '')" if "departamento" in cols else "''"
                    for d, p in con.execute(
                        f"SELECT DISTINCT {d_expr}, provincia FROM '{pq_str}' WHERE provincia IS NOT NULL"
                    ).fetchall():
                        assert f"{d}|{p}" in cw_prov, f"Unmapped provincia ({d!r}, {p!r}) in {res.rel_path}"
                if "departamento" in cols and "provincia" in cols and "municipio" in cols:
                    for d, p, m in con.execute(
                        f"SELECT DISTINCT departamento, provincia, municipio FROM '{pq_str}' "
                        f"WHERE departamento IS NOT NULL AND provincia IS NOT NULL AND municipio IS NOT NULL"
                    ).fetchall():
                        p_code = cw_prov[f"{d}|{p}"]["target_code"]
                        m_code = cw_mun[f"{d}|{m}"]["target_code"]
                        if p_code and m_code:
                            assert p_code == m_code[:4], (
                                f"Provincia mismatch in {res.rel_path}: "
                                f"({d!r}, {p!r})->{p_code} vs ({d!r}, {m!r})->{m_code}"
                            )


def test_crosswalk_cardinality_self_consistency_and_rule_refs() -> None:
    cw_names = (
        "departamentos_a_ine",
        "municipios_a_ine",
        "provincias_a_ine",
        "ciudades_a_ine",
        "paises_estandar",
        "lugares_a_ine",
    )
    for name in cw_names:
        rows = list(_load_cw(name).values())
        tgt_counts: dict[str, int] = {}
        for r in rows:
            tc = r["target_code"]
            if tc:
                tgt_counts[tc] = tgt_counts.get(tc, 0) + 1
        for r in rows:
            tc = r["target_code"]
            card = r["cardinality"]
            if not tc:
                assert card == "1:0", f"{name}: empty target must be 1:0, got {r}"
                assert r["rule_ref"] == "/rules/territorio_no_mapeable_1a0.md", f"{name}: bad 1:0 rule_ref {r}"
            else:
                expected_card = "N:1" if tgt_counts[tc] > 1 else "1:1"
                assert card == expected_card, f"{name}: expected {expected_card} for {r}, tgt_count={tgt_counts[tc]}"
                assert r["rule_ref"] != "/rules/territorio_no_mapeable_1a0.md", (
                    f"{name}: mapped row must not point to 1:0 rule: {r}"
                )


def test_metadata_semantic_fixes() -> None:
    # references/ine_dpa.md includes x-odkn.distributions (6 entries matching ref_hashes.json)
    ref_fm, _ = _split_frontmatter(KNOWLEDGE / "references" / "ine_dpa.md")
    assert ref_fm is not None
    assert len(ref_fm["x-odkn"]["distributions"]) == 6

    # variables/anio.md does NOT reference frecuencias.md
    anio_fm, _ = _split_frontmatter(KNOWLEDGE / "variables" / "anio.md")
    assert anio_fm is not None
    assert anio_fm["resource"].endswith("#c01030801/anio")
    assert "x-odkn" not in anio_fm or not any(
        "frecuencias" in str(rel) for rel in anio_fm["x-odkn"].get("relations", [])
    )

    # variables/municipio.md accurately reports 56 paquetes / 57 recursos
    mun_text = (KNOWLEDGE / "variables" / "municipio.md").read_text(encoding="utf-8")
    assert "56 paquetes" in mun_text
    assert "57 recursos Parquet" in mun_text
    assert "c01030804" in mun_text and "c01030805" in mun_text

    # social_pobreza_y_desigualdad.md grammar and disambiguated Perfil de pobreza titles
    pob_text = (KNOWLEDGE / "datasets" / "social_pobreza_y_desigualdad.md").read_text(encoding="utf-8")
    assert re.search(r"\b1 cuadros\b", pob_text) is None
    assert "**1** cuadro con modelo contable" in pob_text
    perfil_lines = [ln for ln in pob_text.splitlines() if "Perfil de pobreza estimado" in ln]
    assert len(perfil_lines) == 27
    perfil_titles = [ln.split(" (", 1)[0].split(" — ", 1)[1] for ln in perfil_lines]
    assert len(set(perfil_titles)) == 27

    # rules/series_metodologicas.md mentions 17 NULL anio rows in c03060101 serie='1'
    serie_text = (KNOWLEDGE / "rules" / "series_metodologicas.md").read_text(encoding="utf-8")
    assert "anio IS NULL" in serie_text and "17" in serie_text and "323" in serie_text


def test_attested_computations_execute_in_duckdb() -> None:
    comp_dir = KNOWLEDGE / "computations"
    comp_files = sorted(p for p in comp_dir.glob("*.md") if p.name != "index.md")
    assert len(comp_files) == 3
    bound_params = {
        "resumen_catalogo_por_subarea": {
            "dim_cuadros_csv": (KNOWLEDGE / "datasets" / "dim_cuadros.csv").as_posix(),
        },
        "join_departamental_ine_dpa": {
            "crosswalk_csv": (KNOWLEDGE / "crosswalks" / "departamentos_a_ine.csv").as_posix(),
            "ine_dept_csv": (KNOWLEDGE / "classifications" / "ine_dpa_departamentos.csv").as_posix(),
        },
        "join_municipal_ine_dpa": {
            "crosswalk_csv": (KNOWLEDGE / "crosswalks" / "municipios_a_ine.csv").as_posix(),
            "ine_mun_csv": (KNOWLEDGE / "classifications" / "ine_dpa_municipios.csv").as_posix(),
        },
    }
    with duckdb.connect() as con:
        for cf in comp_files:
            fm, body = _split_frontmatter(cf)
            assert fm is not None and fm["type"] == "Attested Computation"
            assert "attester" not in fm
            blocks = re.findall(r"```sql\n(.*?)\n```", body, re.DOTALL)
            assert len(blocks) == 1
            sql = blocks[0]
            declared_names = {p["name"] for p in fm["parameters"]}
            params = bound_params[cf.stem]
            assert set(params.keys()) == declared_names
            for pname in declared_names:
                assert f"${pname}" in sql, f"Parameter ${pname} unused in {cf.name}"
            rows = con.execute(sql, params).fetchall()
            assert len(rows) > 0
            if cf.stem == "resumen_catalogo_por_subarea":
                assert len(rows) == 25
                assert sum(r[2] for r in rows) == 705
                assert sum(r[3] for r in rows) == 1_543_766
            elif cf.stem == "join_departamental_ine_dpa":
                assert len(rows) == 24
                assert sum(1 for r in rows if r[1] == "1:0") == 6
            elif cf.stem == "join_municipal_ine_dpa":
                assert len(rows) == 914
                assert sum(1 for r in rows if r[1] == "1:0") == 14


def test_dual_strict_validators_and_verify() -> None:
    validator = REPO_ROOT / "scripts" / "vendor" / "validate.py"
    assert sha256_file(validator) == VALIDATOR_PINNED_SHA256

    r1 = subprocess.run(
        [sys.executable, str(validator), "--strict", str(KNOWLEDGE)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert r1.returncode == 0, f"validate.py failed:\n{r1.stdout}\n{r1.stderr}"

    odkn_bin = pathlib.Path(sys.executable).parent / "odkn"
    r2 = subprocess.run(
        [str(odkn_bin), "validate", "--check-crosswalk", "--strict", "--json", str(KNOWLEDGE)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert r2.returncode == 0, f"odkn validate failed:\n{r2.stdout}\n{r2.stderr}"
    assert json.loads(r2.stdout) == []

    r3 = subprocess.run(
        [str(odkn_bin), "schema-index", "--check", "--json", str(KNOWLEDGE)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert r3.returncode == 0, f"odkn schema-index --check failed:\n{r3.stdout}\n{r3.stderr}"
    sdata = json.loads(r3.stdout)
    assert sdata["stale"] is False

    r4 = subprocess.run(
        [str(odkn_bin), "verify", "--all", "--min-trust", "discovery", str(KNOWLEDGE)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert r4.returncode == 0, f"odkn verify failed:\n{r4.stdout}\n{r4.stderr}"
    vdata = json.loads(r4.stdout)
    assert isinstance(vdata, list) and len(vdata) == 72
    assert all(item["ok"] is True for item in vdata)
