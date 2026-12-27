"""Strict fail-fast ODKN v0.4 / OKF v0.3 knowledge bundle generator for dossier_udape."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import shutil
import sys
from typing import Any

import duckdb
import yaml

import odkn
from scripts.odkn.contracts import (
    RAW_GITHUB_BASE,
    CuadroInfo,
    assert_clean_bytes,
    load_and_verify_datos,
    load_and_verify_ine_dpa_refs,
    sha256_bytes,
    sql_quote_path,
    write_clean_csv,
    write_parquet_mirror_from_csv,
)
from scripts.odkn.crosswalks import (
    CROSSWALK_COLUMNS,
    VALID_FROM,
    build_all_crosswalks,
    crosswalk_stats,
)
from scripts.odkn.errors import FailFastError

GENERATOR_BY = "dossier-udape-odkn/0.1.0"
DEFAULT_GENERATED_AT = "2026-12-27T05:30:00Z"
BASE_URI = "https://www.andreschirinos.com/dossier_udape/knowledge/"
BOLIVIA_BBOX = [-69.64, -22.9, -57.45, -9.67]
DEFAULT_MAX_FILES = 2000
DEFAULT_MAX_BYTES = 50 * 1024 * 1024
MAX_CONTROL_FILE_BYTES = 4 * 1024 * 1024
MAX_ASSET_FILE_BYTES = 10 * 1024 * 1024
CONTROL_PLANE_SUFFIXES = frozenset({".md", ".yaml", ".yml", ".json"})
CONCEPT_ID_RE = re.compile(r"[a-z0-9][a-z0-9/_-]*")

PREFIXES = {
    "dct": "http://purl.org/dc/terms/",
    "dcat": "http://www.w3.org/ns/dcat#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "prov": "http://www.w3.org/ns/prov#",
    "ine-dpa": "https://datos.bo/bundles/ine-dpa/",
    "ine-data": "https://datos.bo/bundles/ine-data/",
    "bcb-data": "https://datos.bo/bundles/bcb-data/",
    "bo-comex": "https://github.com/andres-chirinos/bo-comex/",
    "censo-2024": "https://datos.bo/bundles/censo-2024/",
    "obscd": "https://andres-chirinos.github.io/obscd/odkn/",
    "udape-sig": "https://andres-chirinos.github.io/geodatos/odkn/udape_sig/",
    "wd": "https://www.wikidata.org/wiki/",
}

AREA_TITLES = {
    "macroeconomico": "Área Macroeconómica",
    "sectorial": "Área Sectorial",
    "social": "Área Social",
}

SUBAREA_TITLES: dict[tuple[str, str], str] = {
    ("macroeconomico", "externo"): "Sector Externo",
    ("macroeconomico", "financiero"): "Sistema Financiero",
    ("macroeconomico", "fiscal"): "Sector Fiscal",
    ("macroeconomico", "monetario"): "Sector Monetario",
    ("macroeconomico", "precios"): "Precios e Inflación",
    ("macroeconomico", "real"): "Sector Real (PIB)",
    ("sectorial", "agropecuario_y_forestal"): "Agropecuario y Forestal",
    ("sectorial", "electricidad"): "Electricidad",
    ("sectorial", "hidrocarburos"): "Hidrocarburos",
    ("sectorial", "industria"): "Industria Manufacturera",
    ("sectorial", "minero"): "Minería",
    ("sectorial", "recursos_evaporiticos"): "Recursos Evaporíticos",
    ("sectorial", "telecomunicaciones"): "Telecomunicaciones",
    ("sectorial", "transporte"): "Transporte",
    ("sectorial", "turismo"): "Turismo",
    ("social", "ciudadania"): "Ciudadanía",
    ("social", "demografia"): "Demografía",
    ("social", "educacion"): "Educación",
    ("social", "empleo_y_salarios"): "Empleo y Salarios",
    ("social", "gasto_social"): "Gasto Social",
    ("social", "justicia_y_seguridad"): "Justicia y Seguridad",
    ("social", "pobreza_y_desigualdad"): "Pobreza y Desigualdad",
    ("social", "proteccion_social"): "Protección Social",
    ("social", "salud"): "Salud",
    ("social", "vivienda"): "Vivienda",
}

# Verified sibling DataMesh links per subarea (using exact sibling repo base URIs & paths).
SUBAREA_SIBLING_RELATIONS: dict[tuple[str, str], list[dict[str, str]]] = {
    ("macroeconomico", "externo"): [
        {"predicate": "skos:relatedMatch", "ref": "https://github.com/andres-chirinos/bo-comex/datasets/exportaciones"},
        {"predicate": "skos:relatedMatch", "ref": "https://github.com/andres-chirinos/bo-comex/datasets/importaciones"},
        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/bcb-data/datasets/estadisticas_semanales_bcb"},
    ],
    ("macroeconomico", "financiero"): [
        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/bcb-data/datasets/estadisticas_semanales_bcb"},
    ],
    ("macroeconomico", "fiscal"): [
        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/ine-data/datasets/familias_documentos_ine"},
    ],
    ("macroeconomico", "monetario"): [
        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/bcb-data/datasets/estadisticas_semanales_bcb"},
    ],
    ("macroeconomico", "precios"): [
        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/ine-data/datasets/familias_documentos_ine"},
        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/bcb-data/datasets/estadisticas_semanales_bcb"},
    ],
    ("macroeconomico", "real"): [
        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/ine-data/datasets/familias_documentos_ine"},
    ],
    ("social", "demografia"): [
        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/censo-2024/dataset"},
        {"predicate": "skos:relatedMatch", "ref": "https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_poblacion_2024"},
    ],
    ("social", "educacion"): [
        {"predicate": "skos:relatedMatch", "ref": "https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_unidades_educativas_2020"},
    ],
    ("social", "justicia_y_seguridad"): [
        {"predicate": "skos:relatedMatch", "ref": "https://andres-chirinos.github.io/obscd/odkn/datasets/obscd_dossier"},
    ],
    ("social", "pobreza_y_desigualdad"): [
        {"predicate": "skos:relatedMatch", "ref": "https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_v_nbi_2024"},
        {"predicate": "skos:relatedMatch", "ref": "https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_v_nbi_2012"},
        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/censo-2024/dataset"},
    ],
    ("social", "salud"): [
        {"predicate": "skos:relatedMatch", "ref": "https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_salud"},
    ],
    ("social", "vivienda"): [
        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/censo-2024/dataset"},
    ],
    ("sectorial", "electricidad"): [
        {"predicate": "skos:relatedMatch", "ref": "https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_lineas_media_tension_2024"},
    ],
    ("sectorial", "telecomunicaciones"): [
        {"predicate": "skos:relatedMatch", "ref": "https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_radiobase_nov24"},
    ],
    ("sectorial", "transporte"): [
        {"predicate": "skos:relatedMatch", "ref": "https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_abc_red_vial_fundamental_2024"},
    ],
}

SOURCE_UDAPE = {
    "id": "udape_dossier",
    "resource": "https://dossier.udape.gob.bo/",
    "title": "UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia)",
}
SOURCE_MAUFORONDA = {
    "id": "mauforonda_dossier",
    "resource": "https://github.com/mauforonda/dossier_udape",
    "title": "Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)",
}
SOURCE_INE_DPA = {
    "id": "datos_bo_ine_dpa",
    "resource": "https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa",
    "title": "datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2)",
}

FREQ_TO_ISO = {
    "anual": "P1Y",
    "anual y trimestral": "P3M",
    "mensual": "P1M",
    "trimestral": "P3M",
    "por periodos de dos semanas": "P2W",
}

FRICTIONLESS_TYPES = {
    "string",
    "number",
    "integer",
    "boolean",
    "object",
    "array",
    "date",
    "time",
    "datetime",
    "year",
    "yearmonth",
    "duration",
    "geopoint",
    "geojson",
    "any",
}


def write_text_lf(path: pathlib.Path, content: str) -> tuple[str, int]:
    """Write BOM-free LF UTF-8 text and fail fast on CR bytes, IPI, or missing trailing LF."""
    raw = content.encode("utf-8")
    assert_clean_bytes(raw, str(path), forbid_html_comments=True, require_trailing_lf=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return sha256_bytes(raw), len(raw)


def write_yaml_lf(path: pathlib.Path, data: dict[str, Any]) -> tuple[str, int]:
    text = yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=110)
    return write_text_lf(path, text)


def write_json_lf(path: pathlib.Path, data: dict[str, Any]) -> tuple[str, int]:
    text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    return write_text_lf(path, text)


def render_md(frontmatter: dict[str, Any], body: str) -> str:
    fm = yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=True, width=110).rstrip("\n")
    return f"---\n{fm}\n---\n\n{body.strip()}\n"


def base_frontmatter(
    concept_type: str,
    title: str,
    description: str,
    tags: list[str],
    sources: list[dict[str, str]],
    generated_at: str,
    *,
    resource: str | None = None,
    x_odkn: dict[str, Any] | None = None,
    extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if "TLP:CLEAR" not in tags:
        tags = ["TLP:CLEAR", *tags]
    fm: dict[str, Any] = {
        "type": concept_type,
        "title": title,
        "description": description,
        "status": "draft",
        "tags": tags,
        "sources": sources,
        "generated": {"by": GENERATOR_BY, "at": generated_at},
    }
    if resource is not None:
        fm["resource"] = resource
    if extra:
        fm.update(extra)
    if x_odkn is not None:
        fm["x-odkn"] = x_odkn
    return fm


def normalize_field_spec(field: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(field, dict):
        raise FailFastError(
            code="INVALID_FIELD_SPEC",
            file="normalize_field_spec",
            expected="dict with non-empty 'name' and 'type'",
            observed=field,
        )
    fname = field.get("name")
    if not isinstance(fname, str) or not fname.strip():
        raise FailFastError(
            code="INVALID_FIELD_SPEC",
            file="normalize_field_spec",
            expected="non-empty string 'name'",
            observed=field,
        )
    raw_type = field.get("type")
    if not isinstance(raw_type, str) or not raw_type.strip():
        raise FailFastError(
            code="INVALID_FIELD_SPEC",
            file="normalize_field_spec",
            expected="non-empty string 'type'",
            observed=field,
        )
    ftype = raw_type.lower()
    if ftype not in FRICTIONLESS_TYPES:
        raise FailFastError(
            code="UNKNOWN_FIELD_TYPE",
            file="normalize_field_spec",
            expected=str(sorted(FRICTIONLESS_TYPES)),
            observed=field,
        )
    out: dict[str, Any] = {"name": fname, "type": ftype}
    desc = field.get("description")
    if isinstance(desc, str) and desc.strip():
        out["description"] = desc.strip()
    return out


def make_table_datapackage(
    name: str,
    title: str,
    csv_filename: str,
    fields: list[dict[str, str]],
    primary_key: list[str] | None = None,
) -> dict[str, Any]:
    schema: dict[str, Any] = {"fields": fields}
    if primary_key:
        schema["primaryKey"] = primary_key
    return {
        "profile": "data-package",
        "name": name,
        "title": title,
        "resources": [
            {
                "name": name,
                "path": csv_filename,
                "format": "csv",
                "mediatype": "text/csv",
                "encoding": "utf-8",
                "schema": schema,
            }
        ],
    }


def write_access_sidecar(
    knowledge_dir: pathlib.Path,
    concept_id: str,
    resources: list[dict[str, Any]],
) -> None:
    doc = {
        "schema_version": "0.4",
        "concept_id": concept_id,
        "resources": resources,
    }
    write_json_lf(knowledge_dir / ".odkn" / "access" / f"{concept_id}.access.json", doc)


def write_policy_sidecar(knowledge_dir: pathlib.Path, concept_id: str) -> None:
    doc = {
        "schema_version": "0.3",
        "concept_id": concept_id,
        "authoritative": False,
        "access_tier_hint": "L0",
        "client_guardrails": {
            "allow_external_llm_context": True,
            "has_personal_data": False,
        },
    }
    write_json_lf(knowledge_dir / ".odkn" / "policy" / f"{concept_id}.policy.json", doc)


def _cuadro_word(count: int) -> str:
    return "cuadro" if count == 1 else "cuadros"


def _package_disambiguator(row: dict[str, str]) -> str:
    name = pathlib.PurePosixPath(row["paquete"]).name
    if "__" in name:
        return name.split("__", 1)[1]
    if row["anio_inicial"] and row["anio_final"]:
        return f"{row['anio_inicial']}-{row['anio_final']}"
    return row["codigo"]


def pick_accrual(freqs: set[str], subarea_label: str) -> str:
    if not freqs:
        raise FailFastError(
            code="SUBAREA_MISSING_FRECUENCIA",
            file=f"datasets/{subarea_label}",
            expected="at least one non-empty frecuencia",
            observed=sorted(freqs),
        )
    unknown = sorted(f for f in freqs if f not in FREQ_TO_ISO)
    if unknown:
        raise FailFastError(
            code="UNKNOWN_FRECUENCIA",
            file=f"datasets/{subarea_label}",
            expected=str(sorted(FREQ_TO_ISO.keys())),
            observed=unknown,
        )
    if "mensual" in freqs:
        return "P1M"
    if "por periodos de dos semanas" in freqs:
        return "P2W"
    if "trimestral" in freqs or "anual y trimestral" in freqs:
        return "P3M"
    return "P1Y"


def _clean_generated_dirs(knowledge_dir: pathlib.Path) -> None:
    """Reset generated subdirectories while preserving pinned references/ine-dpa/."""
    for subdir in (
        "datasets",
        "classifications",
        "crosswalks",
        "variables",
        "concepts",
        "rules",
        "computations",
        ".odkn",
    ):
        target = knowledge_dir / subdir
        if target.exists():
            shutil.rmtree(target)
    ref_md = knowledge_dir / "references" / "ine_dpa.md"
    if ref_md.exists():
        ref_md.unlink()
    ref_idx = knowledge_dir / "references" / "index.md"
    if ref_idx.exists():
        ref_idx.unlink()


def build_bundle(
    repo_root: pathlib.Path,
    *,
    generated_at: str = DEFAULT_GENERATED_AT,
    strict_counts: bool = True,
) -> dict[str, Any]:
    knowledge_dir = repo_root / "knowledge"
    ine_refs, ref_meta = load_and_verify_ine_dpa_refs(repo_root)
    datos = load_and_verify_datos(repo_root, strict_counts=strict_counts)
    crosswalks = build_all_crosswalks(repo_root, datos, ine_refs)

    # Derive live corpus statistics strictly from verified datos/ (no hardcoded prose counts).
    area_counts = {
        a: sum(1 for c in datos.cuadros if c.row["area"] == a)
        for a in ("macroeconomico", "sectorial", "social")
    }
    area_subarea_counts = {
        a: sum(1 for da, _ in datos.subareas if da == a)
        for a in ("macroeconomico", "sectorial", "social")
    }
    global_starts = [int(c.row["anio_inicial"]) for c in datos.cuadros if c.row["anio_inicial"].isdigit()]
    global_ends = [int(c.row["anio_final"]) for c in datos.cuadros if c.row["anio_final"].isdigit()]
    if not global_starts or not global_ends:
        raise FailFastError(
            code="CATALOGO_MISSING_YEARS",
            file="datos/catalogo.csv",
            expected="numeric anio_inicial and anio_final across catalog",
            observed={"starts": len(global_starts), "ends": len(global_ends)},
        )
    global_start_year = min(global_starts)
    global_end_year = max(global_ends)
    sin_anio_pkgs = sorted(
        c.row["codigo"] for c in datos.cuadros if not c.row["anio_inicial"] and not c.row["anio_final"]
    )
    sin_frec_pkgs = sorted(c.row["codigo"] for c in datos.cuadros if not c.row["frecuencia"])
    dept_res_count = sum(
        1 for c in datos.cuadros for res in c.resources if any(col == "departamento" for col, _ in res.duckdb_columns)
    )
    mun_std_pkgs = sorted(
        c.row["codigo"]
        for c in datos.cuadros
        if not c.is_model and any(any(col == "municipio" for col, _ in r.duckdb_columns) for r in c.resources)
    )
    mun_mod_pkgs = sorted(
        c.row["codigo"]
        for c in datos.cuadros
        if c.is_model and any(any(col == "municipio" for col, _ in r.duckdb_columns) for r in c.resources)
    )
    mun_res_count = sum(
        1 for c in datos.cuadros for res in c.resources if any(col == "municipio" for col, _ in res.duckdb_columns)
    )
    terr_mun_pkgs = sorted(c.row["codigo"] for c in datos.cuadros if c.row["territorio"] == "municipio")
    mun_col_set = set(mun_std_pkgs) | set(mun_mod_pkgs)
    mun_only_in_terr = sorted(set(terr_mun_pkgs) - mun_col_set)
    prov_pkg_count = sum(
        1 for c in datos.cuadros if any(any(col == "provincia" for col, _ in r.duckdb_columns) for r in c.resources)
    )
    city_pkg_count = sum(
        1 for c in datos.cuadros if any(any(col == "ciudad" for col, _ in r.duckdb_columns) for r in c.resources)
    )
    pais_col_pkgs = sorted(
        c.row["codigo"]
        for c in datos.cuadros
        if any(any(col == "pais" for col, _ in r.duckdb_columns) for r in c.resources)
    )
    pais_terr_pkgs = sorted(c.row["codigo"] for c in datos.cuadros if c.row["territorio"] == "país")
    pais_only_in_terr = sorted(set(pais_terr_pkgs) - set(pais_col_pkgs))
    lugar_pkgs = sorted(
        c.row["codigo"]
        for c in datos.cuadros
        if any(any(col == "lugar" for col, _ in r.duckdb_columns) for r in c.resources)
    )
    lugar_resources_count = sum(
        1 for c in datos.cuadros for res in c.resources if any(col == "lugar" for col, _ in res.duckdb_columns)
    )

    # Query c03060101 serie breakdown dynamically if present in datos
    c03060101_serie_stats: dict[str, tuple[int, int, int, int | None, int | None]] = {}
    for c in datos.cuadros:
        if c.row["codigo"] == "c03060101":
            pq_sql = sql_quote_path(repo_root / c.resources[0].rel_path)
            with duckdb.connect() as con:
                for s_val, total_n, non_null_n, null_n, min_y, max_y in con.execute(
                    f"SELECT serie, COUNT(*), COUNT(anio), SUM(CASE WHEN anio IS NULL THEN 1 ELSE 0 END), "
                    f"MIN(anio), MAX(anio) FROM '{pq_sql}' GROUP BY 1 ORDER BY 1"
                ).fetchall():
                    c03060101_serie_stats[str(s_val)] = (
                        int(total_n),
                        int(non_null_n),
                        int(null_n),
                        int(min_y) if min_y is not None else None,
                        int(max_y) if max_y is not None else None,
                    )

    _clean_generated_dirs(knowledge_dir)
    all_concept_ids: list[str] = []
    # Track contract resources to assert every Variable resource: binding resolves
    contract_fields: dict[str, dict[str, set[str]]] = {}

    def register_concept(concept_id: str) -> None:
        if concept_id in all_concept_ids:
            raise FailFastError(
                code="DUPLICATE_CONCEPT_ID",
                file=concept_id,
                expected="unique lowercase concept_id",
                observed=concept_id,
            )
        if not CONCEPT_ID_RE.fullmatch(concept_id):
            raise FailFastError(
                code="INVALID_CONCEPT_ID",
                file=concept_id,
                expected="^[a-z0-9][a-z0-9/_-]*$",
                observed=concept_id,
            )
        all_concept_ids.append(concept_id)
        write_policy_sidecar(knowledge_dir, concept_id)

    def register_contract(rel_no_slash: str, dp_obj: dict[str, Any]) -> None:
        res_map: dict[str, set[str]] = {}
        for res in dp_obj["resources"]:
            res_map[res["name"]] = {f["name"] for f in res["schema"]["fields"]}
        contract_fields[rel_no_slash] = res_map

    # ------------------------------------------------------------------
    # 1. References: ine_dpa.md (documents the 6 pinned LF snapshots)
    # ------------------------------------------------------------------
    ref_dist_lines = []
    ref_dists = []
    for fname, meta in ref_meta.items():
        local_rel = f"references/ine-dpa/{fname}"
        ref_dists.append(
            {
                "path": f"/{local_rel}",
                "ref": meta["upstream_url"],
                "sha256": meta["local_sha256"],
                "byte_size": meta["local_bytes"],
                "media_type": "text/csv",
            }
        )
        norm_note = "CRLF→LF normalizado" if meta["normalized_crlf_to_lf"] else "LF original"
        ref_dist_lines.append(
            f"| `{fname}` | {meta['row_count']} | {norm_note} | `{meta['upstream_sha256'][:12]}…` | `{meta['local_sha256'][:12]}…` |"
        )
    write_text_lf(
        knowledge_dir / "references" / "ine_dpa.md",
        render_md(
            base_frontmatter(
                "Reference",
                "Instantáneas de referencia datos-bo/ine-dpa",
                "Seis archivos CSV de la División Político-Administrativa (INE) fijados al commit 8830db2 de datos-bo y normalizados a UTF-8 sin BOM con saltos de línea LF.",
                ["referencia", "ine-dpa", "territorio", "bolivia"],
                [SOURCE_INE_DPA],
                generated_at,
                x_odkn={
                    "distributions": ref_dists,
                    "relations": [
                        {
                            "predicate": "dct:conformsTo",
                            "ref": "https://datos.bo/bundles/ine-dpa/departamentos",
                        }
                    ],
                },
            ),
            f"""# Instantáneas de referencia `datos-bo/ine-dpa`

Se almacenan localmente bajo `references/ine-dpa/` seis instantáneas fijadas al commit `8830db25da58e3a85af8944520c7d6cb309581a2` de `andres-chirinos/datos-bo`[^datos_bo_ine_dpa] para garantizar reproducibilidad y validación 100 % offline.

Cinco de los seis archivos originales contienen terminaciones `CRLF` (`\\r\\n`). Antes de guardarlos se normalizaron explícitamente a `LF` (`\\n`) en UTF-8 sin BOM para mantener compatibilidad estricta con `odkn==0.5.0`, `ODKN-E014` y `.gitattributes`. Los hashes de origen y locales se registran en `scripts/odkn/ref_hashes.json`.

| Archivo local | Filas | Normalización | SHA-256 origen (snippet) | SHA-256 local LF (snippet) |
| --- | ---: | --- | --- | --- |
{chr(10).join(ref_dist_lines)}

[^datos_bo_ine_dpa]: Repositorio `andres-chirinos/datos-bo`, bundle `ine-dpa`, commit `8830db25da58e3a85af8944520c7d6cb309581a2`.
""",
        ),
    )
    register_concept("references/ine_dpa")
    write_text_lf(
        knowledge_dir / "references" / "index.md",
        """# Referencias

Documentación de instantáneas externas fijadas por hash SHA-256.

- [Instantáneas de referencia datos-bo/ine-dpa](ine_dpa.md)
""",
    )

    # ------------------------------------------------------------------
    # 2. Datasets: dim_cuadros + 25 subarea Datasets
    # ------------------------------------------------------------------
    dim_cols = [
        "codigo",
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
        "filas",
        "revisar",
        "tipo_paquete",
        "num_recursos_parquet",
        "actualizado_en_fuente",
        "sha256_htm",
    ]
    dim_rows: list[dict[str, str]] = []
    for c in datos.cuadros:
        r = c.row
        xc = c.datapackage["x-cuadro"]
        for req_xc in ("actualizado_en_fuente", "sha256_htm"):
            if req_xc not in xc or not isinstance(xc[req_xc], str):
                raise FailFastError(
                    code="DATAPACKAGE_MISSING_KEY",
                    file=f"{r['paquete']}/datapackage.json",
                    sha256=c.dp_sha256,
                    expected=f"x-cuadro.{req_xc} string",
                    observed=xc.get(req_xc),
                )
        dim_rows.append(
            {
                "codigo": r["codigo"],
                "paquete": r["paquete"],
                "titulo": r["titulo"],
                "area": r["area"],
                "subarea": r["subarea"],
                "actividad": r["actividad"],
                "unidad": r["unidad"],
                "anio_inicial": r["anio_inicial"],
                "anio_final": r["anio_final"],
                "frecuencia": r["frecuencia"],
                "territorio": r["territorio"],
                "desglose": r["desglose"],
                "filas": r["filas"],
                "revisar": r["revisar"],
                "tipo_paquete": "modelo" if c.is_model else "estandar",
                "num_recursos_parquet": str(len(c.resources)),
                "actualizado_en_fuente": xc["actualizado_en_fuente"],
                "sha256_htm": xc["sha256_htm"],
            }
        )
    dim_csv_path = knowledge_dir / "datasets" / "dim_cuadros.csv"
    dim_pq_path = knowledge_dir / "datasets" / "dim_cuadros.parquet"
    dim_csv_sha, dim_csv_bytes = write_clean_csv(dim_csv_path, dim_cols, dim_rows)
    dim_pq_sha, dim_pq_bytes = write_parquet_mirror_from_csv(dim_csv_path, dim_pq_path, dim_cols)

    dim_fields = [
        {"name": "codigo", "type": "string", "description": "Código único UDAPE del cuadro (ej. c01010101)."},
        {"name": "paquete", "type": "string", "description": "Ruta relativa del paquete en datos/."},
        {"name": "titulo", "type": "string", "description": "Título descriptivo del cuadro."},
        {"name": "area", "type": "string", "description": "Área temática: macroeconomico, sectorial o social."},
        {"name": "subarea", "type": "string", "description": f"Subárea temática ({len(datos.subareas)} categorías)."},
        {"name": "actividad", "type": "string", "description": "Subclasificación o actividad de la fuente UDAPE."},
        {"name": "unidad", "type": "string", "description": "Unidad de medida declarada en el catálogo (vacío si es mixta)."},
        {"name": "anio_inicial", "type": "string", "description": "Primer año con datos (texto para preservar vacíos)."},
        {"name": "anio_final", "type": "string", "description": "Último año con datos (texto para preservar vacíos)."},
        {"name": "frecuencia", "type": "string", "description": f"Periodicidad de la serie (vacío en {len(sin_frec_pkgs)} cuadros)."},
        {"name": "territorio", "type": "string", "description": "Nivel territorial declarado en el catálogo."},
        {"name": "desglose", "type": "string", "description": "Dimensiones principales de desagregación."},
        {"name": "filas", "type": "string", "description": "Cantidad exacta de filas en los Parquet del cuadro."},
        {"name": "revisar", "type": "string", "description": "Bandera de revisión de calidad: si o no."},
        {"name": "tipo_paquete", "type": "string", "description": f"estandar ({datos.std_count}) o modelo ({datos.model_count})."},
        {"name": "num_recursos_parquet", "type": "string", "description": "Cantidad de archivos Parquet del cuadro."},
        {"name": "actualizado_en_fuente", "type": "string", "description": "Fecha de actualización reportada por UDAPE."},
        {"name": "sha256_htm", "type": "string", "description": "SHA-256 del HTML original descargado de UDAPE."},
    ]
    dim_dp = make_table_datapackage(
        "dim_cuadros",
        f"Catálogo maestro de los {len(datos.cuadros)} cuadros del Dossier UDAPE",
        "dim_cuadros.csv",
        dim_fields,
        primary_key=["codigo"],
    )
    dim_dp_sha, dim_dp_bytes = write_yaml_lf(knowledge_dir / "datasets" / "dim_cuadros.datapackage.yaml", dim_dp)
    register_contract("datasets/dim_cuadros.datapackage.yaml", dim_dp)

    cat_ref = f"{RAW_GITHUB_BASE}/datos/catalogo.csv"
    etiq_ref = f"{RAW_GITHUB_BASE}/datos/etiquetas.parquet"
    write_text_lf(
        knowledge_dir / "datasets" / "dim_cuadros.md",
        render_md(
            base_frontmatter(
                "Dataset",
                "Catálogo maestro de cuadros (dim_cuadros)",
                f"Índice maestro de los {len(datos.cuadros)} cuadros del Dossier UDAPE ({datos.std_count} jerárquicos estándar y {datos.model_count} con modelo contable) con {datos.total_rows:,} filas verificadas y metadatos de trazabilidad.",
                ["catalogo", "udape", "bolivia", "metadatos"],
                [SOURCE_UDAPE, SOURCE_MAUFORONDA],
                generated_at,
                x_odkn={
                    "contracts": [
                        {
                            "path": "/datasets/dim_cuadros.datapackage.yaml",
                            "sha256": dim_dp_sha,
                            "byte_size": dim_dp_bytes,
                            "standard": "tableschema/datapackage",
                        }
                    ],
                    "distributions": [
                        {
                            "path": "/datasets/dim_cuadros.csv",
                            "sha256": dim_csv_sha,
                            "byte_size": dim_csv_bytes,
                            "media_type": "text/csv",
                        },
                        {
                            "path": "/datasets/dim_cuadros.parquet",
                            "sha256": dim_pq_sha,
                            "byte_size": dim_pq_bytes,
                            "media_type": "application/vnd.apache.parquet",
                        },
                        {
                            "ref": cat_ref,
                            "sha256": datos.catalogo_sha256,
                            "byte_size": datos.catalogo_bytes,
                            "media_type": "text/csv",
                        },
                        {
                            "ref": etiq_ref,
                            "sha256": datos.etiquetas_sha256,
                            "byte_size": datos.etiquetas_bytes,
                            "media_type": "application/vnd.apache.parquet",
                        },
                    ],
                    "coverage": {
                        "spatial_bbox": BOLIVIA_BBOX,
                        "temporal": {
                            "start": f"{global_start_year:04d}-01-01",
                            "end": f"{global_end_year:04d}-12-31",
                            "accrual_periodicity": "P1Y",
                        },
                    },
                    "relations": [
                        {"predicate": "dct:spatial", "ref": "https://www.wikidata.org/wiki/Q750"},
                        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/ine-data/datasets/familias_documentos_ine"},
                        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/bcb-data/datasets/estadisticas_semanales_bcb"},
                        {"predicate": "skos:relatedMatch", "ref": "https://github.com/andres-chirinos/bo-comex/datasets/exportaciones"},
                        {"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/censo-2024/dataset"},
                        {"predicate": "skos:relatedMatch", "ref": "https://andres-chirinos.github.io/obscd/odkn/datasets/obscd_dossier"},
                    ],
                },
            ),
            f"""# Catálogo maestro de cuadros (`dim_cuadros`)

Reúne los **{len(datos.cuadros)} cuadros** ({datos.std_count} estándar y {datos.model_count} con modelo contable) distribuidos en **{len(datos.subareas)} subáreas** y **{datos.resource_count} archivos Parquet** que suman **{datos.total_rows:,} filas** verificadas contra `datos/catalogo.csv`[^mauforonda_dossier]. Las cifras oficiales pertenecen a UDAPE[^udape_dossier] y a las fuentes primarias citadas en cada cuadro.

- Contrato tabular local: [dim_cuadros.datapackage.yaml](dim_cuadros.datapackage.yaml)
- Copias locales perfilables: [dim_cuadros.csv](dim_cuadros.csv) y [dim_cuadros.parquet](dim_cuadros.parquet)
- Índice de etiquetas en origen: `datos/etiquetas.parquet` ({datos.etiquetas_row_count:,} filas, {datos.etiquetas_distinct_paquetes} paquetes, {datos.etiquetas_distinct_columnas} columnas)
- Cuadro con revisión obligatoria: [c01060802 (`revisar=si`)](../rules/c01060802_revisar.md)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (extracción MIT de los {len(datos.cuadros)} cuadros en formato Parquet).
""",
        ),
    )
    register_concept("datasets/dim_cuadros")
    write_access_sidecar(
        knowledge_dir,
        "datasets/dim_cuadros",
        [
            {
                "id": "dim-cuadros-csv-l0",
                "access_kind": "tabular-descriptor",
                "distribution_ref": "datasets/dim_cuadros.csv",
                "contract_ref": "datasets/dim_cuadros.datapackage.yaml",
                "connector_id": "duckdb-tabular",
                "max_bytes_hint": dim_csv_bytes,
            },
            {
                "id": "dim-cuadros-parquet-l0",
                "access_kind": "tabular-descriptor",
                "distribution_ref": "datasets/dim_cuadros.parquet",
                "contract_ref": "datasets/dim_cuadros.datapackage.yaml",
                "connector_id": "duckdb-tabular",
                "max_bytes_hint": dim_pq_bytes,
            },
            {
                "id": "catalogo-origin-csv-l0",
                "access_kind": "tabular-descriptor",
                "distribution_ref": cat_ref,
                "contract_ref": "datasets/dim_cuadros.datapackage.yaml",
                "connector_id": "duckdb-tabular",
                "max_bytes_hint": datos.catalogo_bytes,
            },
        ],
    )

    # Group cuadros by subarea
    by_subarea: dict[tuple[str, str], list[CuadroInfo]] = {}
    for c in datos.cuadros:
        by_subarea.setdefault((c.row["area"], c.row["subarea"]), []).append(c)

    dataset_index_lines = [
        f"* [Catálogo maestro de cuadros (dim_cuadros)](dim_cuadros.md) — {len(datos.cuadros)} cuadros, {datos.total_rows:,} filas y contratos locales CSV/Parquet."
    ]

    for area, subarea in datos.subareas:
        cuadros = sorted(by_subarea[(area, subarea)], key=lambda x: x.row["codigo"])
        concept_slug = f"{area}_{subarea}"
        concept_id = f"datasets/{concept_slug}"
        dp_filename = f"{concept_slug}.datapackage.yaml"
        dp_rel_no_slash = f"datasets/{dp_filename}"

        dp_resources: list[dict[str, Any]] = []
        dists: list[dict[str, Any]] = []
        access_resources: list[dict[str, Any]] = []
        years_start: list[int] = []
        years_end: list[int] = []
        freqs: set[str] = set()
        sub_rows = 0
        sub_model = 0
        sub_std = 0
        sub_revisar: list[str] = []

        for c in cuadros:
            if c.is_model:
                sub_model += 1
            else:
                sub_std += 1
            if c.row["revisar"] == "si":
                sub_revisar.append(c.row["codigo"])
            if c.row["anio_inicial"].isdigit():
                years_start.append(int(c.row["anio_inicial"]))
            if c.row["anio_final"].isdigit():
                years_end.append(int(c.row["anio_final"]))
            if c.row["frecuencia"]:
                freqs.add(c.row["frecuencia"])

            for res in c.resources:
                sub_rows += res.row_count
                res_name = res.codigo if not c.is_model or len(c.resources) == 1 else f"{res.codigo}_{res.name}"
                remote_url = f"{RAW_GITHUB_BASE}/{res.rel_path}"
                fields = [normalize_field_spec(f) for f in res.schema_fields]
                res_schema: dict[str, Any] = {"fields": fields}
                if res.primary_key:
                    res_schema["primaryKey"] = res.primary_key
                dp_resources.append(
                    {
                        "name": res_name,
                        "path": remote_url,
                        "format": "parquet",
                        "mediatype": "application/vnd.apache.parquet",
                        "title": f"{res.codigo} — {c.row['titulo']}"
                        + (f" ({res.name})" if c.is_model and len(c.resources) > 1 else ""),
                        "schema": res_schema,
                        "x-udape-codigo": res.codigo,
                        "x-udape-filas": res.row_count,
                        "x-udape-sha256": res.sha256,
                    }
                )
                dists.append(
                    {
                        "ref": remote_url,
                        "sha256": res.sha256,
                        "byte_size": res.byte_size,
                        "media_type": "application/vnd.apache.parquet",
                    }
                )
                access_resources.append(
                    {
                        "id": res_name.replace("_", "-") + "-parquet-l0",
                        "access_kind": "tabular-descriptor",
                        "distribution_ref": remote_url,
                        "contract_ref": dp_rel_no_slash,
                        "connector_id": "duckdb-tabular",
                        "max_bytes_hint": res.byte_size,
                    }
                )

        sub_dp = {
            "profile": "data-package",
            "name": concept_slug,
            "title": f"UDAPE — {AREA_TITLES[area]}: {SUBAREA_TITLES[(area, subarea)]}",
            "resources": dp_resources,
        }
        dp_sha, dp_bytes = write_yaml_lf(knowledge_dir / dp_rel_no_slash, sub_dp)
        register_contract(dp_rel_no_slash, sub_dp)

        if not years_start or not years_end:
            raise FailFastError(
                code="SUBAREA_MISSING_YEARS",
                file=concept_id,
                expected="at least one numeric anio_inicial and anio_final in subarea",
                observed={"years_start": years_start, "years_end": years_end},
            )
        start_year = min(years_start)
        end_year = max(years_end)
        accrual = pick_accrual(freqs, concept_slug)

        relations = [
            {"predicate": "dct:spatial", "ref": "https://www.wikidata.org/wiki/Q750"},
            {"predicate": "dct:conformsTo", "path": f"/concepts/area_{area}.md"},
            *SUBAREA_SIBLING_RELATIONS.get((area, subarea), []),
        ]

        revisar_note = (
            f"\n\n> **Aviso de revisión**: Incluye el cuadro `{', '.join(sub_revisar)}` marcado con `revisar=si`. Consulte [la regla c01060802](../rules/c01060802_revisar.md).\n"
            if sub_revisar
            else ""
        )
        title_counts: dict[str, int] = {}
        for c in cuadros:
            title_counts[c.row["titulo"]] = title_counts.get(c.row["titulo"], 0) + 1
        cuadro_bullets = []
        for c in cuadros:
            display_title = c.row["titulo"]
            if title_counts[display_title] > 1:
                display_title = f"{display_title} [{_package_disambiguator(c.row)}]"
            cuadro_bullets.append(
                f"- `{c.row['codigo']}` — {display_title} ({'modelo' if c.is_model else 'estándar'}, {int(c.row['filas']):,} filas, {c.row['territorio']})"
            )
        write_text_lf(
            knowledge_dir / "datasets" / f"{concept_slug}.md",
            render_md(
                base_frontmatter(
                    "Dataset",
                    f"{SUBAREA_TITLES[(area, subarea)]} ({area})",
                    f"Conjunto de {len(cuadros)} {_cuadro_word(len(cuadros))} UDAPE de la subárea {subarea} ({area}): {sub_std} estándar y {sub_model} con modelo contable, sumando {sub_rows:,} filas en {len(dists)} archivos Parquet.",
                    ["udape", area, subarea, "bolivia"],
                    [SOURCE_UDAPE, SOURCE_MAUFORONDA],
                    generated_at,
                    x_odkn={
                        "contracts": [
                            {
                                "path": f"/{dp_rel_no_slash}",
                                "sha256": dp_sha,
                                "byte_size": dp_bytes,
                                "standard": "tableschema/datapackage",
                            }
                        ],
                        "distributions": dists,
                        "lineage": [
                            {"relation": "prov:wasDerivedFrom", "path": "/datasets/dim_cuadros.md"}
                        ],
                        "relations": relations,
                        "coverage": {
                            "spatial_bbox": BOLIVIA_BBOX,
                            "temporal": {
                                "start": f"{start_year:04d}-01-01",
                                "end": f"{end_year:04d}-12-31",
                                "accrual_periodicity": accrual,
                            },
                        },
                    },
                ),
                f"""# {SUBAREA_TITLES[(area, subarea)]} (`{area}/{subarea}`)

Agrupa **{len(cuadros)} {_cuadro_word(len(cuadros))}** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **{sub_std}** {_cuadro_word(sub_std)} jerárquicos estándar y **{sub_model}** {_cuadro_word(sub_model)} con modelo contable, con **{sub_rows:,} filas** en **{len(dists)} archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [{dp_filename}]({dp_filename})
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [{AREA_TITLES[area]}](../concepts/area_{area}.md){revisar_note}

## Cuadros incluidos ({len(cuadros)})

{chr(10).join(cuadro_bullets)}

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
""",
            ),
        )
        register_concept(concept_id)
        write_access_sidecar(knowledge_dir, concept_id, access_resources)
        dataset_index_lines.append(
            f"* [{SUBAREA_TITLES[(area, subarea)]} (`{area}/{subarea}`)]({concept_slug}.md) — {len(cuadros)} {_cuadro_word(len(cuadros))}, {sub_rows:,} filas."
        )

    write_text_lf(
        knowledge_dir / "datasets" / "index.md",
        f"# Datasets\n\nCatálogo maestro y {len(datos.subareas)} datasets por subárea temática del Dossier UDAPE.\n\n"
        + "\n".join(dataset_index_lines)
        + "\n",
    )

    # ------------------------------------------------------------------
    # 3. Classifications (7 CSV + Parquet + datapackage.yaml)
    # ------------------------------------------------------------------
    cls_defs: list[dict[str, Any]] = []

    area_rows = [
        {"code": "macroeconomico", "label": "Macroeconómico", "cuadros": str(sum(1 for c in datos.cuadros if c.row["area"] == "macroeconomico")), "valid_from": VALID_FROM, "valid_to": ""},
        {"code": "sectorial", "label": "Sectorial", "cuadros": str(sum(1 for c in datos.cuadros if c.row["area"] == "sectorial")), "valid_from": VALID_FROM, "valid_to": ""},
        {"code": "social", "label": "Social", "cuadros": str(sum(1 for c in datos.cuadros if c.row["area"] == "social")), "valid_from": VALID_FROM, "valid_to": ""},
    ]
    cls_defs.append({
        "name": "areas",
        "title": "Áreas temáticas UDAPE",
        "description": "Clasificación de las 3 áreas temáticas principales del Dossier UDAPE.",
        "columns": ["code", "label", "cuadros", "valid_from", "valid_to"],
        "pk": ["code"],
        "rows": area_rows,
        "sources": [SOURCE_UDAPE, SOURCE_MAUFORONDA],
        "relations": [{"predicate": "dct:spatial", "ref": "https://www.wikidata.org/wiki/Q750"}],
    })

    subarea_rows = [
        {
            "code": f"{a}/{s}",
            "area": a,
            "subarea": s,
            "label": SUBAREA_TITLES[(a, s)],
            "cuadros": str(len(by_subarea[(a, s)])),
            "valid_from": VALID_FROM,
            "valid_to": "",
        }
        for a, s in datos.subareas
    ]
    cls_defs.append({
        "name": "subareas",
        "title": "Subáreas temáticas UDAPE",
        "description": "Clasificación de las 25 subáreas temáticas del Dossier UDAPE.",
        "columns": ["code", "area", "subarea", "label", "cuadros", "valid_from", "valid_to"],
        "pk": ["code"],
        "rows": subarea_rows,
        "sources": [SOURCE_UDAPE, SOURCE_MAUFORONDA],
        "relations": [{"predicate": "skos:broader", "path": "/classifications/areas.md"}],
    })

    freq_counts: dict[str, int] = {}
    for c in datos.cuadros:
        fk = c.row["frecuencia"] if c.row["frecuencia"] else "sin_frecuencia"
        freq_counts[fk] = freq_counts.get(fk, 0) + 1
    freq_rows = []
    for fk, cnt in sorted(freq_counts.items()):
        if fk != "sin_frecuencia" and fk not in FREQ_TO_ISO:
            raise FailFastError(
                code="UNKNOWN_FRECUENCIA",
                file="datos/catalogo.csv",
                expected=str(sorted(FREQ_TO_ISO.keys())),
                observed=fk,
            )
        freq_rows.append(
            {
                "code": "sin_frecuencia" if fk == "sin_frecuencia" else fk.replace(" ", "_"),
                "label": "Sin frecuencia declarada" if fk == "sin_frecuencia" else fk,
                "iso_duration": "" if fk == "sin_frecuencia" else FREQ_TO_ISO[fk],
                "cuadros": str(cnt),
                "valid_from": VALID_FROM,
                "valid_to": "",
            }
        )
    cls_defs.append({
        "name": "frecuencias",
        "title": "Frecuencias temporales",
        "description": f"Periodicidades presentes en catalogo.csv (incluyendo sin_frecuencia para los {len(sin_frec_pkgs)} cuadros sin frecuencia declarada). Normaliza '' → sin_frecuencia y espacios a '_' ('anual y trimestral' → anual_y_trimestral, 'por periodos de dos semanas' → por_periodos_de_dos_semanas).",
        "columns": ["code", "label", "iso_duration", "cuadros", "valid_from", "valid_to"],
        "pk": ["code"],
        "rows": freq_rows,
        "sources": [SOURCE_UDAPE, SOURCE_MAUFORONDA],
        "relations": [],
    })

    terr_counts: dict[str, int] = {}
    for c in datos.cuadros:
        t = c.row["territorio"]
        terr_counts[t] = terr_counts.get(t, 0) + 1
    terr_code_map = {
        "nacional": "nacional",
        "departamento": "departamento",
        "ciudad": "ciudad",
        "municipio": "municipio",
        "país": "pais",
    }
    terr_rows = []
    for t, cnt in sorted(terr_counts.items()):
        if t not in terr_code_map:
            raise FailFastError(
                code="UNKNOWN_TERRITORIO",
                file="datos/catalogo.csv",
                expected=str(sorted(terr_code_map.keys())),
                observed=t,
            )
        terr_rows.append(
            {
                "code": terr_code_map[t],
                "label": t,
                "cuadros": str(cnt),
                "valid_from": VALID_FROM,
                "valid_to": "",
            }
        )
    cls_defs.append({
        "name": "territorios",
        "title": "Niveles territoriales del catálogo",
        "description": f"Los {len(terr_rows)} niveles de granularidad territorial declarados en datos/catalogo.csv (normaliza la etiqueta bruta 'país' → pais).",
        "columns": ["code", "label", "cuadros", "valid_from", "valid_to"],
        "pk": ["code"],
        "rows": terr_rows,
        "sources": [SOURCE_UDAPE, SOURCE_MAUFORONDA],
        "relations": [{"predicate": "skos:relatedMatch", "ref": "https://datos.bo/bundles/ine-dpa/departamentos"}],
    })

    # Canonical INE DPA classifications with half-open [valid_from, valid_to)
    ine_dept_rows = [
        {**r, "valid_from": VALID_FROM, "valid_to": ""}
        for r in ine_refs["departamentos.csv"]
    ]
    cls_defs.append({
        "name": "ine_dpa_departamentos",
        "title": "Departamentos de Bolivia (INE DPA)",
        "description": "Catálogo canónico de los 9 departamentos de Bolivia con código INE de 2 dígitos e intervalo de vigencia [2012-01-01, ∞).",
        "columns": [*ref_meta["departamentos.csv"]["columns"], "valid_from", "valid_to"],
        "pk": ["codigo_ine"],
        "rows": ine_dept_rows,
        "sources": [SOURCE_INE_DPA],
        "relations": [
            {"predicate": "skos:exactMatch", "ref": "https://datos.bo/bundles/ine-dpa/departamentos"},
            {"predicate": "dct:spatial", "ref": "https://www.wikidata.org/wiki/Q750"},
        ],
    })
    ine_prov_rows = [
        {**r, "valid_from": VALID_FROM, "valid_to": ""}
        for r in ine_refs["provincias.csv"]
    ]
    cls_defs.append({
        "name": "ine_dpa_provincias",
        "title": "Provincias de Bolivia (INE DPA)",
        "description": "Catálogo canónico de las 113 provincias de Bolivia con código INE de 4 dígitos e intervalo de vigencia [2012-01-01, ∞).",
        "columns": [*ref_meta["provincias.csv"]["columns"], "valid_from", "valid_to"],
        "pk": ["codigo_ine"],
        "rows": ine_prov_rows,
        "sources": [SOURCE_INE_DPA],
        "relations": [
            {"predicate": "skos:exactMatch", "ref": "https://datos.bo/bundles/ine-dpa/provincias"},
            {"predicate": "skos:broader", "path": "/classifications/ine_dpa_departamentos.md"},
        ],
    })
    ine_mun_rows = [
        {**r, "valid_from": VALID_FROM, "valid_to": ""}
        for r in ine_refs["municipios.csv"]
    ]
    cls_defs.append({
        "name": "ine_dpa_municipios",
        "title": "Municipios de Bolivia (INE DPA)",
        "description": "Catálogo canónico de los 343 municipios y autonomías indígenas de Bolivia con código INE de 6 dígitos e intervalo de vigencia [2012-01-01, ∞).",
        "columns": [*ref_meta["municipios.csv"]["columns"], "valid_from", "valid_to"],
        "pk": ["codigo_ine"],
        "rows": ine_mun_rows,
        "sources": [SOURCE_INE_DPA],
        "relations": [
            {"predicate": "skos:exactMatch", "ref": "https://datos.bo/bundles/ine-dpa/municipios"},
            {"predicate": "skos:broader", "path": "/classifications/ine_dpa_provincias.md"},
        ],
    })

    cls_index_lines = []
    for cdef in cls_defs:
        cname = cdef["name"]
        csv_path = knowledge_dir / "classifications" / f"{cname}.csv"
        pq_path = knowledge_dir / "classifications" / f"{cname}.parquet"
        dp_rel = f"classifications/{cname}.datapackage.yaml"
        c_sha, c_bytes = write_clean_csv(csv_path, cdef["columns"], cdef["rows"])
        p_sha, p_bytes = write_parquet_mirror_from_csv(csv_path, pq_path, cdef["columns"])
        c_fields = [{"name": col, "type": "string"} for col in cdef["columns"]]
        c_dp = make_table_datapackage(cname, cdef["title"], f"{cname}.csv", c_fields, primary_key=cdef["pk"])
        dp_sha, dp_bytes = write_yaml_lf(knowledge_dir / dp_rel, c_dp)
        register_contract(dp_rel, c_dp)

        fn_notes = "\n".join(f"[^{s['id']}]: {s['title']} ({s['resource']})." for s in cdef["sources"])
        fn_refs = " ".join(f"[^{s['id']}]" for s in cdef["sources"])
        write_text_lf(
            knowledge_dir / "classifications" / f"{cname}.md",
            render_md(
                base_frontmatter(
                    "Classification",
                    cdef["title"],
                    cdef["description"],
                    ["clasificacion", cname, "bolivia"],
                    cdef["sources"],
                    generated_at,
                    x_odkn={
                        "contracts": [
                            {
                                "path": f"/{dp_rel}",
                                "sha256": dp_sha,
                                "byte_size": dp_bytes,
                                "standard": "tableschema/datapackage",
                            }
                        ],
                        "distributions": [
                            {
                                "path": f"/classifications/{cname}.csv",
                                "sha256": c_sha,
                                "byte_size": c_bytes,
                                "media_type": "text/csv",
                            },
                            {
                                "path": f"/classifications/{cname}.parquet",
                                "sha256": p_sha,
                                "byte_size": p_bytes,
                                "media_type": "application/vnd.apache.parquet",
                            },
                        ],
                        "coverage": {
                            "spatial_bbox": BOLIVIA_BBOX,
                            "temporal": {
                                "start": VALID_FROM,
                                "end": None,
                                "accrual_periodicity": "P1Y",
                            },
                        },
                        **({"relations": cdef["relations"]} if cdef["relations"] else {}),
                    },
                ),
                f"""# {cdef['title']}

{cdef['description']} ({len(cdef['rows'])} filas, vigencia semiabierta `[valid_from, valid_to)`) {fn_refs}.

- Contrato Plane 0: [{cname}.datapackage.yaml]({cname}.datapackage.yaml)
- Datos tabulares: [{cname}.csv]({cname}.csv) y [{cname}.parquet]({cname}.parquet)

{fn_notes}
""",
            ),
        )
        concept_id = f"classifications/{cname}"
        register_concept(concept_id)
        write_access_sidecar(
            knowledge_dir,
            concept_id,
            [
                {
                    "id": f"{cname.replace('_', '-')}-csv-l0",
                    "access_kind": "tabular-descriptor",
                    "distribution_ref": f"classifications/{cname}.csv",
                    "contract_ref": dp_rel,
                    "connector_id": "duckdb-tabular",
                    "max_bytes_hint": c_bytes,
                },
                {
                    "id": f"{cname.replace('_', '-')}-parquet-l0",
                    "access_kind": "tabular-descriptor",
                    "distribution_ref": f"classifications/{cname}.parquet",
                    "contract_ref": dp_rel,
                    "connector_id": "duckdb-tabular",
                    "max_bytes_hint": p_bytes,
                },
            ],
        )
        cls_index_lines.append(f"* [{cdef['title']}]({cname}.md) — {len(cdef['rows'])} códigos.")

    write_text_lf(
        knowledge_dir / "classifications" / "index.md",
        "# Clasificaciones\n\nSiete tablas de códigos controlados (CSV UTF-8 sin BOM/LF y espejo Parquet) con intervalos semiabiertos `[valid_from, valid_to)`.\n\n"
        + "\n".join(cls_index_lines)
        + "\n",
    )

    # ------------------------------------------------------------------
    # 4. Crosswalks (6 XKOS CSV + Parquet + datapackage.yaml)
    # ------------------------------------------------------------------
    cw_prestats = {name: crosswalk_stats(rows) for name, rows in crosswalks.items()}
    mun_raw_labels = len({r["source_code"].split("|", 1)[1] for r in crosswalks["municipios_a_ine"]})
    prov_raw_labels = len({r["source_code"].split("|", 1)[1] for r in crosswalks["provincias_a_ine"]})
    dept_1a0 = cw_prestats["departamentos_a_ine"]["by_cardinality"].get("1:0", 0)
    mun_1a0 = cw_prestats["municipios_a_ine"]["by_cardinality"].get("1:0", 0)
    city_1a0 = cw_prestats["ciudades_a_ine"]["by_cardinality"].get("1:0", 0)
    pais_1a0 = cw_prestats["paises_estandar"]["by_cardinality"].get("1:0", 0)
    lugar_1a0 = cw_prestats["lugares_a_ine"]["by_cardinality"].get("1:0", 0)

    cw_meta = {
        "departamentos_a_ine": {
            "title": "Crosswalk de departamentos UDAPE a INE-DPA",
            "description": f"Correspondencia exhaustiva de los {cw_prestats['departamentos_a_ine']['total']} valores distintos de la columna departamento ({cw_prestats['departamentos_a_ine']['distinct_targets']} departamentos en Title Case y snake_case, y {dept_1a0} agregados/residuales 1:0) hacia códigos INE de 2 dígitos.",
            "lineage": [
                {"relation": "prov:used", "path": "/classifications/ine_dpa_departamentos.md"},
                {"relation": "prov:used", "path": "/datasets/dim_cuadros.md"},
            ],
            "sources": [SOURCE_UDAPE, SOURCE_MAUFORONDA, SOURCE_INE_DPA],
            "note": "Incluye las 9 formas `snake_case` de los modelos contables y preserva explícitamente `1:0` para `bidepartamental`, `multidepartamental`, `nacional`, `Nacional sin departamento`, `Otros` y `total`.",
        },
        "municipios_a_ine": {
            "title": "Crosswalk de municipios UDAPE a INE-DPA",
            "description": f"Correspondencia exhaustiva de los {cw_prestats['municipios_a_ine']['total']} pares (departamento, municipio) —{mun_raw_labels} etiquetas brutas únicas— hacia los {cw_prestats['municipios_a_ine']['distinct_targets']} códigos INE de 6 dígitos mediante llave compuesta sin ambigüedad homónima.",
            "lineage": [
                {"relation": "prov:used", "path": "/classifications/ine_dpa_municipios.md"},
                {"relation": "prov:used", "path": "/datasets/dim_cuadros.md"},
            ],
            "sources": [SOURCE_UDAPE, SOURCE_MAUFORONDA, SOURCE_INE_DPA],
            "note": "Usa llave compuesta `<departamento>|<municipio>` para resolver los 9 municipios homónimos de Bolivia (`El Puente`, `Entre Ríos`, `San Ignacio`, `San Javier`, `San Lorenzo`, `San Pedro`, `San Ramón`, `Santa Rosa`, `Totora`) con precisión exacta. Los mapeos normalizados (AIOC/TIOC, erratas y variantes históricas) referencian [normalizacion_municipal](../rules/normalizacion_municipal.md). Preserva `1:0` para los totales `total` autorizados y las 4 filas de `c03030521` con `departamento` nulo y `es_agregado=true` (`|Cochabamba`, `|Oruro`, `|Potosí`, `|Tarija`).",
        },
        "provincias_a_ine": {
            "title": "Crosswalk de provincias UDAPE a INE-DPA",
            "description": f"Correspondencia exhaustiva de los {cw_prestats['provincias_a_ine']['total']} pares (departamento, provincia) —{prov_raw_labels} nombres brutos únicos— hacia las {cw_prestats['provincias_a_ine']['distinct_targets']} provincias oficiales INE de 4 dígitos.",
            "lineage": [
                {"relation": "prov:used", "path": "/classifications/ine_dpa_provincias.md"},
                {"relation": "prov:used", "path": "/datasets/dim_cuadros.md"},
            ],
            "sources": [SOURCE_UDAPE, SOURCE_MAUFORONDA, SOURCE_INE_DPA],
            "note": "Usa llave compuesta `<departamento>|<provincia>` para desambiguar provincias homónimas como `Cercado` (Cochabamba, Oruro, Tarija y Beni) y abreviaciones de fuente (`B. Boeto`, `J.A. de Padilla` → `0102` Azurduy, `TIM`, `Burnet O´Connor`).",
        },
        "ciudades_a_ine": {
            "title": "Crosswalk de ciudades UDAPE a INE-DPA",
            "description": f"Correspondencia exhaustiva de los {cw_prestats['ciudades_a_ine']['total']} valores de la columna ciudad ({cw_prestats['ciudades_a_ine']['distinct_targets']} ciudades en 1:1 y {city_1a0} etiquetas de conurbación en 1:0).",
            "lineage": [
                {"relation": "prov:used", "path": "/classifications/ine_dpa_municipios.md"},
                {"relation": "prov:used", "path": "/datasets/dim_cuadros.md"},
            ],
            "sources": [SOURCE_UDAPE, SOURCE_MAUFORONDA, SOURCE_INE_DPA],
            "note": "Mapea `El Alto` a `020105` y las 9 capitales departamentales a su municipio INE. Preserva explícitamente `1:0` para `Conurbación La Paz (1)`, `Conurbación La Paz(1)` y `Conurbación Santa Cruz (1)`.",
        },
        "paises_estandar": {
            "title": "Crosswalk de países UDAPE a ISO 3166-1 alpha-3",
            "description": f"Correspondencia exhaustiva de los {cw_prestats['paises_estandar']['total']} valores de la columna pais (incluyendo errata 'Paíaes Bajos (Holanda)' y {pais_1a0} bloques comerciales/residuales/totales como 1:0).",
            "lineage": [
                {"relation": "prov:used", "path": "/datasets/dim_cuadros.md"},
            ],
            "sources": [SOURCE_UDAPE, SOURCE_MAUFORONDA],
            "note": "Documenta la normalización de variantes históricas y la errata de origen `Paíaes Bajos (Holanda)` junto con la preservación `1:0` de bloques comerciales, reexportaciones, restos y totales. `Bolivia (Reimportaciones)` → `BOL` se clasifica `1:1` por ser la única etiqueta mapeada a `BOL` en la tabla.",
        },
        "lugares_a_ine": {
            "title": "Crosswalk de columna lugar (modelos) a INE-DPA",
            "description": f"Correspondencia exhaustiva de los {cw_prestats['lugares_a_ine']['total']} pares (<codigo>/<recurso>|<lugar>) en {lugar_resources_count} recursos de los cuadros {', '.join(lugar_pkgs)} hacia departamentos (2 dígitos), ciudades capitales/El Alto (6 dígitos) o 1:0 ({lugar_1a0} filas).",
            "lineage": [
                {"relation": "prov:used", "path": "/classifications/ine_dpa_departamentos.md"},
                {"relation": "prov:used", "path": "/classifications/ine_dpa_municipios.md"},
            ],
            "sources": [SOURCE_UDAPE, SOURCE_MAUFORONDA, SOURCE_INE_DPA],
            "note": "Usa llave compuesta `<codigo>/<recurso>|<lugar>` para evitar colisiones entre `c03060401/por_departamento` (departamentos de 2 dígitos + `el_alto` → `020105`) y `c03060401/por_ciudad` (10 ciudades de 6 dígitos: `cobija` `090101`, `cochabamba` `030101`, `el_alto` `020105`, `la_paz` `020101`, `oruro` `040101`, `potosi` `050101`, `santa_cruz` `070101`, `sucre` `010101`, `tarija` `060101`, `trinidad` `080101`). Preserva `1:0` para `consultorio`, `domicilio`, `total`, `resto_urbano`, `rural`, `urbana`, `bolivia` y `exterior`.",
        },
    }

    cw_index_lines = []
    cw_stats_summary: dict[str, Any] = {}
    for cw_name, rows in crosswalks.items():
        meta = cw_meta[cw_name]
        csv_path = knowledge_dir / "crosswalks" / f"{cw_name}.csv"
        pq_path = knowledge_dir / "crosswalks" / f"{cw_name}.parquet"
        dp_rel = f"crosswalks/{cw_name}.datapackage.yaml"
        c_sha, c_bytes = write_clean_csv(csv_path, CROSSWALK_COLUMNS, rows)
        p_sha, p_bytes = write_parquet_mirror_from_csv(csv_path, pq_path, CROSSWALK_COLUMNS)
        c_fields = [{"name": col, "type": "string"} for col in CROSSWALK_COLUMNS]
        c_dp = make_table_datapackage(cw_name, meta["title"], f"{cw_name}.csv", c_fields)
        dp_sha, dp_bytes = write_yaml_lf(knowledge_dir / dp_rel, c_dp)
        register_contract(dp_rel, c_dp)

        st = crosswalk_stats(rows)
        cw_stats_summary[cw_name] = st
        fn_notes = "\n".join(f"[^{s['id']}]: {s['title']} ({s['resource']})." for s in meta["sources"])
        fn_refs = " ".join(f"[^{s['id']}]" for s in meta["sources"])
        card_str = ", ".join(f"`{k}`: {v}" for k, v in st["by_cardinality"].items())
        write_text_lf(
            knowledge_dir / "crosswalks" / f"{cw_name}.md",
            render_md(
                base_frontmatter(
                    "Crosswalk",
                    meta["title"],
                    meta["description"],
                    ["crosswalk", "xkos", cw_name, "bolivia"],
                    meta["sources"],
                    generated_at,
                    x_odkn={
                        "contracts": [
                            {
                                "path": f"/{dp_rel}",
                                "sha256": dp_sha,
                                "byte_size": dp_bytes,
                                "standard": "tableschema/datapackage",
                            }
                        ],
                        "distributions": [
                            {
                                "path": f"/crosswalks/{cw_name}.csv",
                                "sha256": c_sha,
                                "byte_size": c_bytes,
                                "media_type": "text/csv",
                            },
                            {
                                "path": f"/crosswalks/{cw_name}.parquet",
                                "sha256": p_sha,
                                "byte_size": p_bytes,
                                "media_type": "application/vnd.apache.parquet",
                            },
                        ],
                        "lineage": meta["lineage"],
                        "coverage": {
                            "spatial_bbox": BOLIVIA_BBOX,
                            "temporal": {
                                "start": VALID_FROM,
                                "end": None,
                                "accrual_periodicity": "P1Y",
                            },
                        },
                    },
                ),
                f"""# {meta['title']}

{meta['description']} {fn_refs}.

- **Total de correspondencias**: {st['total']} ({card_str})
- **Códigos destino únicos**: {st['distinct_targets']}
- Contrato Plane 0: [{cw_name}.datapackage.yaml]({cw_name}.datapackage.yaml)
- Tablas XKOS: [{cw_name}.csv]({cw_name}.csv) y [{cw_name}.parquet]({cw_name}.parquet)
- Regla `1:0`: [Preservación de valores no mapeables](../rules/territorio_no_mapeable_1a0.md)

{meta['note']}

{fn_notes}
""",
            ),
        )
        concept_id = f"crosswalks/{cw_name}"
        register_concept(concept_id)
        write_access_sidecar(
            knowledge_dir,
            concept_id,
            [
                {
                    "id": f"{cw_name.replace('_', '-')}-csv-l0",
                    "access_kind": "tabular-descriptor",
                    "distribution_ref": f"crosswalks/{cw_name}.csv",
                    "contract_ref": dp_rel,
                    "connector_id": "duckdb-tabular",
                    "max_bytes_hint": c_bytes,
                },
                {
                    "id": f"{cw_name.replace('_', '-')}-parquet-l0",
                    "access_kind": "tabular-descriptor",
                    "distribution_ref": f"crosswalks/{cw_name}.parquet",
                    "contract_ref": dp_rel,
                    "connector_id": "duckdb-tabular",
                    "max_bytes_hint": p_bytes,
                },
            ],
        )
        cw_index_lines.append(f"* [{meta['title']}]({cw_name}.md) — {st['total']} filas ({card_str}).")

    write_text_lf(
        knowledge_dir / "crosswalks" / "index.md",
        "# Crosswalks XKOS\n\nCorrespondencias territoriales y de países con cobertura 100 % sobre `datos/`, preservación explícita `1:0` y espejos CSV/Parquet sin BOM.\n\n"
        + "\n".join(cw_index_lines)
        + "\n",
    )

    # ------------------------------------------------------------------
    # 5. Concepts (6)
    # ------------------------------------------------------------------
    model_tables_count = datos.resource_count - datos.std_count
    concept_defs = [
        (
            "udape_dossier",
            "Dossier de Estadísticas de UDAPE",
            f"Colección oficial de {len(datos.cuadros)} cuadros estadísticos sociales y económicos de Bolivia publicados por UDAPE y estructurados en Parquet.",
            f"El Dossier de UDAPE[^udape_dossier] reúne series históricas desde {global_start_year} hasta proyecciones {global_end_year}. Esta capa semántica indexa los {len(datos.cuadros)} cuadros y {datos.total_rows:,} filas sin duplicar los datos fuente[^mauforonda_dossier].",
            [SOURCE_UDAPE, SOURCE_MAUFORONDA],
            [{"predicate": "dct:spatial", "ref": "https://www.wikidata.org/wiki/Q750"}],
        ),
        (
            "modelo_contable",
            "Cuadro con modelo contable (x-variables / x-identidades)",
            f"Estructura de {datos.model_count} cuadros complejos ({model_tables_count} tablas Parquet) cuyas relaciones aritméticas y saldos se documentan mediante x-variables y x-identidades.",
            f"Los {datos.model_count} cuadros con modelo contable ({model_tables_count} tablas Parquet) no usan `es_agregado` sino tablas largas por `variable` con `{datos.identidades_total}` identidades declaradas[^mauforonda_dossier]. Consulte la regla [identidades contables](../rules/identidades_contables.md).",
            [SOURCE_MAUFORONDA],
            [],
        ),
        (
            "cuadro_jerarquico",
            "Cuadro jerárquico estándar",
            f"Estructura de {datos.std_count} cuadros con archivo único datos.parquet, columna valor y jerarquía expresada mediante *_ruta, nivel y es_agregado.",
            f"Los {datos.std_count} cuadros estándar usan un único archivo `datos.parquet`. Cuando existe `es_agregado` ({len(datos.es_agregado_pkgs)} cuadros), debe filtrarse `es_agregado = false` antes de sumar[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
            [],
        ),
        (
            "area_macroeconomico",
            "Área Macroeconómica",
            f"Eje temático con {area_counts['macroeconomico']} cuadros en {area_subarea_counts['macroeconomico']} subáreas: real, externo, fiscal, monetario, precios y financiero.",
            "Cubre cuentas nacionales (PIB), balanza de pagos, deuda pública, finanzas del SPNF/TGN, agregados monetarios, IPC y sistema financiero[^udape_dossier].",
            [SOURCE_UDAPE],
            [{"predicate": "skos:broader", "path": "/concepts/udape_dossier.md"}],
        ),
        (
            "area_sectorial",
            "Área Sectorial",
            f"Eje temático con {area_counts['sectorial']} cuadros en {area_subarea_counts['sectorial']} subáreas productivas y de infraestructura.",
            "Cubre electricidad, hidrocarburos, industria, agropecuario y forestal, telecomunicaciones, turismo, transporte, minería y recursos evaporíticos[^udape_dossier].",
            [SOURCE_UDAPE],
            [{"predicate": "skos:broader", "path": "/concepts/udape_dossier.md"}],
        ),
        (
            "area_social",
            "Área Social",
            f"Eje temático con {area_counts['social']} cuadros en {area_subarea_counts['social']} subáreas demográficas y de bienestar.",
            "Cubre demografía, empleo y salarios, educación, salud, vivienda, pobreza y desigualdad, protección social, justicia y seguridad, ciudadanía y gasto social[^udape_dossier].",
            [SOURCE_UDAPE],
            [{"predicate": "skos:broader", "path": "/concepts/udape_dossier.md"}],
        ),
    ]
    c_index_lines = []
    for slug, title, desc, body, srcs, rels in concept_defs:
        fn_notes = "\n".join(f"[^{s['id']}]: {s['title']} ({s['resource']})." for s in srcs)
        x_odkn = {"relations": rels} if rels else None
        write_text_lf(
            knowledge_dir / "concepts" / f"{slug}.md",
            render_md(
                base_frontmatter("Concept", title, desc, ["concepto", "udape"], srcs, generated_at, x_odkn=x_odkn),
                f"# {title}\n\n{body}\n\n{fn_notes}\n",
            ),
        )
        register_concept(f"concepts/{slug}")
        c_index_lines.append(f"* [{title}]({slug}.md) — {desc}")
    write_text_lf(
        knowledge_dir / "concepts" / "index.md",
        "# Conceptos\n\nDefiniciones de dominio del Dossier UDAPE.\n\n" + "\n".join(c_index_lines) + "\n",
    )

    # ------------------------------------------------------------------
    # 6. Rules (9 grounded in exact verified facts)
    # ------------------------------------------------------------------
    oculta_detail = ", ".join(
        f"`{k}` ({t} filas `true` / {f} `false`)" for k, (t, f) in sorted(datos.oculta_std_counts.items())
    )
    if "1" in c03060101_serie_stats and "2" in c03060101_serie_stats:
        s1_tot, s1_nn, s1_null, s1_min, s1_max = c03060101_serie_stats["1"]
        s2_tot, _s2_nn, s2_null, s2_min, s2_max = c03060101_serie_stats["2"]
        s1_line = f"`serie = '1'`: años `{s1_min}–{s1_max}` (`{s1_nn}` filas con `anio` no nulo + `{s1_null}` con `anio IS NULL` = `{s1_tot}` filas, canasta básica anterior)."
        s2_line = f"`serie = '2'`: años `{s2_min}–{s2_max}` (`{s2_tot}` filas, `{s2_null}` nulos, canasta básica 2015–2016)."
    else:
        s1_line = "`serie = '1'`: canasta básica anterior (verifique filas con `anio IS NULL`)."
        s2_line = "`serie = '2'`: canasta básica posterior."
    pais_missing_note = (
        f" (nota: {', '.join(f'`{p}`' for p in pais_only_in_terr)} declaran `territorio=país` en `catalogo.csv` pero omiten columna `pais`)"
        if pais_only_in_terr
        else ""
    )
    rule_defs = [
        (
            "c01060802_revisar",
            "Cuadro c01060802 marcado con revisar=si",
            "Advertencias verificadas en el único cuadro con revisar=si (montos negociados en bolsa - compraventa, 1992-2025).",
            """El cuadro `c01060802` (`datos/macroeconomico/financiero/montos_negociados_bolsa_compraventa`, 612 filas, actualizado en fuente `2026-09-30`) es el único paquete con `revisar=si`[^mauforonda_dossier][^udape_dossier].

Anomalías verificadas en `datapackage.json`:
1. El primer bloque del HTML original contiene dos columnas rotuladas `1999` con cifras distintas (se conserva la primera, total `503.302.904`, y se descarta la segunda).
2. En ese mismo bloque, los años `1994` y `1995` presentan cifras idénticas en la fuente.
3. 17 números de la hoja carecen de encabezado de columna y fueron excluidos.
4. `instrumento_ruta` conserva la errata literal `"Total Consollidado"` y filas de subtotales indentadas.
5. Los años `2000`, `2001`, `2002` y `2003` figuran en `anios_sin_datos`.

Antes de citar cifras críticas de este cuadro, contrástelas con el HTML original (`sha256_htm`: `8746540e633b09188c06044a18fed1a9cd5a81c8f380d2dd92786a08ec719eda`).""",
            [SOURCE_UDAPE, SOURCE_MAUFORONDA],
        ),
        (
            "es_agregado",
            "Filtrado obligatorio de es_agregado",
            f"Regla para evitar doble conteo en los {len(datos.es_agregado_pkgs)} cuadros jerárquicos estándar que incluyen columna es_agregado.",
            f"""En **{len(datos.es_agregado_pkgs)}** de los {datos.std_count} cuadros estándar existe la columna booleana `es_agregado`[^mauforonda_dossier].

- `es_agregado = true`: totales, subtotales, resultados intermedios o desgloses parciales («del cual»).
- `es_agregado = false`: hojas sumables al nivel jerárquico correspondiente.

**Regla**: filtre `es_agregado = false` antes de ejecutar sumas (`SUM(valor)`). Nunca mezcle ambos niveles.""",
            [SOURCE_MAUFORONDA],
        ),
        (
            "oculta_en_fuente",
            "Filas y variables ocultas en fuente (oculta_en_fuente)",
            f"Documenta las filas ocultas en Excel/HTML en {len(datos.oculta_std_counts)} cuadros estándar y {datos.oculta_model_vars} variables ocultas en cuadros con modelo.",
            f"""La bandera `oculta_en_fuente` señala información presente en el archivo HTML pero ocultada visualmente en la web[^mauforonda_dossier]:

- **{len(datos.oculta_std_counts)} cuadros estándar** con columna `oculta_en_fuente`: {oculta_detail}.
- **Modelos contables**: `{datos.oculta_model_vars}` variables marcadas con `oculta_en_fuente: true` en `x-variables`.

**Regla**: inspeccione explícitamente el significado contable de estas filas o variables antes de incluirlas en agregaciones o visualizaciones.""",
            [SOURCE_MAUFORONDA],
        ),
        (
            "identidades_contables",
            "Discrepancias en identidades contables (x-identidades)",
            f"Documenta las {datos.identidades_fail_count} identidades contables con no_cumple no vacío repartidas en {len(datos.identidades_fail_pkgs)} de los {datos.model_count} cuadros con modelo.",
            f"""De los {datos.model_count} cuadros con modelo contable, se declaran **{datos.identidades_total}** identidades en `x-identidades`. **{datos.identidades_fail_count}** de ellas presentan listas `no_cumple` no vacías en **{len(datos.identidades_fail_pkgs)}** paquetes[^mauforonda_dossier].

Ejemplos verificados:
- `c01040502` (`reservas_1990_2012`): `netos = brutos - obligaciones` con `240` periodos discrepantes (ej. `1996-01`, `publicado=462.1`, `calculado=-304.5`).
- `c01020402` (`deuda`): saldo final vs variación contable con `35` periodos discrepantes.
- `c01040101` (`base_monetaria`): `24` meses discrepantes (ej. `2013-01`, `diferencia=-127915947.0`).
- `c01030103` (`operaciones_tgn`): recaudación tributaria 2024–2025.

**Regla**: no recalcule ni sobrescriba las cifras publicadas; reporte las diferencias observadas junto con el campo `no_cumple` de `datapackage.json`.""",
            [SOURCE_MAUFORONDA],
        ),
        (
            "series_metodologicas",
            "Quiebres metodológicos en columna serie",
            f"Regla de selección única cuando un cuadro contiene múltiples series superpuestas ({len(datos.serie_pkgs)} cuadros estándar, p. ej. c03060101).",
            f"""Existen **{len(datos.serie_pkgs)}** cuadros estándar con columna `serie`: `{', '.join(datos.serie_pkgs)}`[^mauforonda_dossier].

Caso emblemático `c03060101` (pobreza y desigualdad por línea de pobreza):
- {s1_line}
- {s2_line}

**Regla**: elija siempre una única `serie` o grafique ambas por separado; nunca concatene ni promedie series superpuestas.""",
            [SOURCE_MAUFORONDA],
        ),
        (
            "cuadros_duplicados",
            "Pares de cuadros con texto duplicado y asimetrías",
            "Documenta los 3 pares con columna texto idéntica en catalogo.csv: c01030103/c01030105, c03030520/c03030521 y c01010127/c01010131.",
            """En `datos/catalogo.csv` existen 702 valores únicos de `texto` para 705 cuadros (3 pares duplicados)[^mauforonda_dossier]:

1. `c01030103` vs `c01030105`: `c01030105` (`operaciones_tgn__copia_de_c01030103`) es una copia exacta de `1,667` filas de `c01030103`.
2. `c03030520` vs `c03030521`: ambos declaran `territorio=municipio`, pero `c03030520` (432 filas) omite la columna `municipio`. En `c03030521` (864 filas), existen 4 combinaciones `(departamento=NULL, municipio IN {Cochabamba, Oruro, Potosí, Tarija})` con `es_agregado=true` que representan totales departamentales, no municipios capitales.
3. `c01010127` vs `c01010131`: ambos comparten texto normalizado, pero difieren en cobertura/contenido (VAB vs PIB, 320 vs 144 filas).""",
            [SOURCE_MAUFORONDA],
        ),
        (
            "territorio_no_mapeable_1a0",
            "Preservación explícita 1:0 y llaves compuestas territoriales",
            "Regla de los crosswalks XKOS para preservar agregados, conurbaciones, totales y homónimos sin descarte silencioso ni pesos inventados.",
            """Los crosswalks hacia `ine-dpa`[^datos_bo_ine_dpa] aplican principios estrictos de preservación y desambiguación[^mauforonda_dossier]:

1. **Preservación `1:0`**: todo agregado, total, conurbación o residual (`nacional`, `bidepartamental`, `multidepartamental`, `Nacional sin departamento`, `Otros`, `total`, `Conurbación La Paz (1)`, `Conurbación La Paz(1)`, `Conurbación Santa Cruz (1)`, `consultorio`, `domicilio`, `resto_urbano`, `rural`, `urbana`, `bolivia`, `exterior`, los `total` autorizados de `c01030804`/`c01030805` y las 4 filas `|Cochabamba`, `|Oruro`, `|Potosí`, `|Tarija` exclusivamente en `c03030521` con `es_agregado=true`) mantiene `target_code=""` y `cardinality="1:0"`. Use siempre `LEFT JOIN` para conservar estas filas.
2. **Llaves compuestas contra homonimia y colisión de tablas**: `municipios_a_ine.csv` y `provincias_a_ine.csv` usan `<departamento>|<nombre>` para resolver sin ambigüedad los 9 municipios homónimos y provincias homónimas (`Cercado`). `lugares_a_ine.csv` usa `<codigo>/<recurso>|<lugar>` para separar `c03060401/por_departamento` (departamentos de 2 dígitos) de `c03060401/por_ciudad` (ciudades capitales y El Alto de 6 dígitos).
3. **Política *fail-fast***: ningún código desconocido, espacio en blanco externo o fila `|Cochabamba` fuera de `c03030521` con `es_agregado=true` se auto-cuarentena; el generador aborta con error estructurado. Las variantes municipales mapeadas (AIOC/TIOC, erratas y nombres históricos) se documentan aparte en [normalizacion_municipal](normalizacion_municipal.md).""",
            [SOURCE_MAUFORONDA, SOURCE_INE_DPA],
        ),
        (
            "normalizacion_municipal",
            "Normalización municipal (AIOC/TIOC, erratas y variantes históricas)",
            "Regla para correspondencias mapeadas en municipios_a_ine.csv que normalizan denominaciones AIOC/TIOC, erratas de origen y nombres históricos.",
            """Todas las entradas auditadas en `MUNICIPIO_OVERRIDES` dentro de `scripts/odkn/crosswalks.py` referencian esta regla[^mauforonda_dossier][^datos_bo_ine_dpa]:

- **Denominaciones AIOC/TIOC**: `AIOC Territorio Indígena Multiétnico` y `TIOC Territorio Indígena Multiétnico` → `080901`; `AIOC Huacaya`, `Guaraní Chaqueño de Huacaya`, `TIOC Huacaya (Villa de Huacaya)` y `Villa Huacaya` → `011002`; `AIOC Raqaypampa` y `TIOC Raqaypampa` → `031304`; `AIOC Salinas` y `TIOC Salinas` → `040801`; `AIOC Uru Chipaya` y `TIOC Uru Chipaya` → `040903`; `AIOC Jatun Ayllu Yura` y `TIOC Jatun Ayllu Yura` → `051204`; `AIOC Charagua Iyambae` y `Charagua - TIOC Iyambae` → `070702`; `AIOC Kereimba Iyaambae`, `AIOC Kereimba Iyaambae)` (paréntesis sobrante) y `Gutierrez - TIOC Kereimba Iyaambae` → `070705`.
- **Erratas y variantes ortográficas**: `Tiawanacu` → `020803`, `Huaracaje` → `080803`, `Acacio` → `051302`, `Ascención de Guarayos` / `ascencion_guarayos` / `ascension_guarayos` → `071501`, `San Perdro de Macha` → `050405`, `Santibáñez` → `030702`, `Villamojocoya` → `010303`.
- **Nombres históricos compuestos y abreviaturas**: variantes `Villa ...`, `C.` y nombres abreviados (ej. `Alto Paz` → `020105`, `Camataqui (C. Villa Abecia)` → `010901`, `Colcha "K" (Villa Martín)` → `050901`).

**Regla**: esta regla cubre únicamente correspondencias válidas hacia códigos INE de 6 dígitos (`1:1` o `N:1`). Los valores no mapeables (`1:0`) se rigen por [territorio_no_mapeable_1a0](territorio_no_mapeable_1a0.md).""",
            [SOURCE_MAUFORONDA, SOURCE_INE_DPA],
        ),
        (
            "normalizacion_paises",
            "Normalización de nombres de países y bloques comerciales",
            f"Regla de correspondencia ISO 3166-1 alpha-3 para la columna pais, incluyendo erratas de origen y {pais_1a0} agregados 1:0.",
            f"""El crosswalk `paises_estandar.csv` cubre los {cw_prestats['paises_estandar']['total']} valores distintos presentes en {', '.join(f'`{p}`' for p in pais_col_pkgs)}[^mauforonda_dossier]{pais_missing_note}:

- Errata de origen: `Paíaes Bajos (Holanda)` se mapea a `NLD` (`N:1`) junto con `Holanda`, `Países Bajos` y `Países Bajos (Holanda)`.
- Entidades subnacionales/compuestas: `Inglaterra` y `Reino Unido` → `GBR` (`N:1`); `Corea (Sur), República de` y `Corea del Sur` → `KOR` (`N:1`); `Bolivia (Reimportaciones)` → `BOL` (`1:1`, único origen que apunta a `BOL` en esta tabla).
- Bloques comerciales, restos y totales (`COMUNIDAD ANDINA`, `MERCOSUR`, `NAFTA`, `UNIÓN EUROPEA`, `RESTO DEL MUNDO`, `Resto`, `Resto de Países`, `Resto de los países`, `EFECTOS PERSONALES`, `REEXPORTACIONES`, `SUB-TOTAL`, `TOTAL VALOR OFICIAL`, `Total`) se preservan explícitamente como `1:0`.""",
            [SOURCE_MAUFORONDA],
        ),
    ]
    r_index_lines = []
    for slug, title, desc, body, srcs in rule_defs:
        fn_notes = "\n".join(f"[^{s['id']}]: {s['title']} ({s['resource']})." for s in srcs)
        write_text_lf(
            knowledge_dir / "rules" / f"{slug}.md",
            render_md(
                base_frontmatter("Rule", title, desc, ["regla", "calidad", slug], srcs, generated_at),
                f"# {title}\n\n{body}\n\n{fn_notes}\n",
            ),
        )
        register_concept(f"rules/{slug}")
        r_index_lines.append(f"* [{title}]({slug}.md) — {desc}")
    write_text_lf(
        knowledge_dir / "rules" / "index.md",
        "# Reglas de calidad\n\nReglas explícitas de uso, advertencias verificadas y preservación `1:0`.\n\n"
        + "\n".join(r_index_lines)
        + "\n",
    )

    # ------------------------------------------------------------------
    # 7. Selective Variables (Contract-First, bound via #resource/field)
    # ------------------------------------------------------------------
    mun_total_pkgs = len(mun_std_pkgs) + len(mun_mod_pkgs)
    mun_mod_detail = ", ".join(f"`{p}`" for p in mun_mod_pkgs)
    mun_omit_detail = (
        f"; `{', '.join(mun_only_in_terr)}` omite la columna `municipio` pese a declarar `territorio=municipio`"
        if mun_only_in_terr
        else ""
    )
    var_defs = [
        (
            "anio",
            "Año",
            "Año calendario o de referencia de la observación.",
            "/datasets/macroeconomico_fiscal.datapackage.yaml#c01030801/anio",
            [],
            f"En las tablas de hechos, `anio` es un entero (`SMALLINT`). En `dim_cuadros`, `anio_inicial` y `anio_final` se almacenan como texto para preservar los {len(sin_anio_pkgs)} cuadros sin periodo declarado ({', '.join(f'`{p}`' for p in sin_anio_pkgs)})[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
        ),
        (
            "departamento",
            "Departamento",
            f"Nombre del departamento de Bolivia (o etiqueta agregada) presente en {dept_res_count} recursos Parquet.",
            "/datasets/macroeconomico_fiscal.datapackage.yaml#c01030801/departamento",
            [
                {"predicate": "skos:closeMatch", "path": "/classifications/ine_dpa_departamentos.md"},
                {"predicate": "skos:relatedMatch", "path": "/crosswalks/departamentos_a_ine.md"},
            ],
            f"Contiene {cw_prestats['departamentos_a_ine']['total']} valores no nulos distintos (9 Title Case, 9 `snake_case` y {dept_1a0} agregados `1:0`) además de nulos que representan total nacional cuando `es_agregado = true`. Use `crosswalks/departamentos_a_ine.csv` con `LEFT JOIN`[^datos_bo_ine_dpa][^mauforonda_dossier].",
            [SOURCE_MAUFORONDA, SOURCE_INE_DPA],
        ),
        (
            "municipio",
            "Municipio / AIOC",
            f"Nombre del municipio o autonomía indígena originario campesina presente en {mun_total_pkgs} paquetes ({len(mun_std_pkgs)} estándar y {len(mun_mod_pkgs)} con modelo contable: {', '.join(mun_mod_pkgs)}; {mun_res_count} recursos Parquet).",
            "/datasets/macroeconomico_fiscal.datapackage.yaml#c01030801/municipio",
            [
                {"predicate": "skos:closeMatch", "path": "/classifications/ine_dpa_municipios.md"},
                {"predicate": "skos:relatedMatch", "path": "/crosswalks/municipios_a_ine.md"},
            ],
            f"Presente en **{mun_total_pkgs} paquetes** (**{len(mun_std_pkgs)}** estándar y **{len(mun_mod_pkgs)}** con modelo contable: {mun_mod_detail}), sumando **{mun_res_count} recursos Parquet** (`catalogo.csv` registra {len(terr_mun_pkgs)} filas con `territorio=municipio`{mun_omit_detail}). Requiere llave compuesta `<departamento>|<municipio>` vía `crosswalks/municipios_a_ine.csv` para evitar colisiones homónimas y preservar las 4 filas departamentales de `c03030521` (`es_agregado=true`) como `1:0`[^datos_bo_ine_dpa][^mauforonda_dossier].",
            [SOURCE_MAUFORONDA, SOURCE_INE_DPA],
        ),
        (
            "provincia",
            "Provincia",
            f"Nombre de la provincia presente en {prov_pkg_count} cuadros municipales.",
            "/datasets/social_educacion.datapackage.yaml#c03030203/provincia",
            [
                {"predicate": "skos:closeMatch", "path": "/classifications/ine_dpa_provincias.md"},
                {"predicate": "skos:relatedMatch", "path": "/crosswalks/provincias_a_ine.md"},
            ],
            "Use llave compuesta `<departamento>|<provincia>` vía `crosswalks/provincias_a_ine.csv` para desambiguar nombres repetidos como `Cercado`[^datos_bo_ine_dpa][^mauforonda_dossier].",
            [SOURCE_MAUFORONDA, SOURCE_INE_DPA],
        ),
        (
            "ciudad",
            "Ciudad",
            f"Ciudad capital, El Alto o conurbación presente en {city_pkg_count} cuadros (principalmente IPC y finanzas municipales).",
            "/datasets/macroeconomico_precios.datapackage.yaml#c01050308/ciudad",
            [
                {"predicate": "skos:closeMatch", "path": "/classifications/ine_dpa_municipios.md"},
                {"predicate": "skos:relatedMatch", "path": "/crosswalks/ciudades_a_ine.md"},
            ],
            f"Mapea {cw_prestats['ciudades_a_ine']['distinct_targets']} ciudades a código INE de 6 dígitos (incluyendo `El Alto` → `020105`) y preserva {city_1a0} conurbaciones como `1:0`[^datos_bo_ine_dpa][^mauforonda_dossier].",
            [SOURCE_MAUFORONDA, SOURCE_INE_DPA],
        ),
        (
            "pais",
            "País socio / bloque comercial",
            f"País de origen o destino comercial, o bloque agregado, presente en {', '.join(pais_col_pkgs)}.",
            "/datasets/macroeconomico_externo.datapackage.yaml#c01020205/pais",
            [
                {"predicate": "skos:relatedMatch", "path": "/crosswalks/paises_estandar.md"},
                {"predicate": "dct:conformsTo", "path": "/rules/normalizacion_paises.md"},
            ],
            f"Presente en {', '.join(f'`{p}`' for p in pais_col_pkgs)}{pais_missing_note}. Normalice vía `crosswalks/paises_estandar.csv` hacia ISO 3166-1 alpha-3 respetando la regla [normalizacion_paises](../rules/normalizacion_paises.md)[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
        ),
        (
            "lugar",
            "Lugar (cuadros con modelo)",
            f"Columna heterogénea presente en {', '.join(lugar_pkgs)} ({lugar_resources_count} recursos) que mezcla lugares de atención, departamentos y ciudades.",
            "/datasets/social_ciudadania.datapackage.yaml#c03090105/lugar",
            [
                {"predicate": "skos:relatedMatch", "path": "/crosswalks/lugares_a_ine.md"},
                {"predicate": "dct:conformsTo", "path": "/rules/territorio_no_mapeable_1a0.md"},
            ],
            "Use llave compuesta `<codigo>/<recurso>|<lugar>` vía `crosswalks/lugares_a_ine.csv` para separar `c03060401/por_departamento` (2 dígitos) de `c03060401/por_ciudad` (6 dígitos) y aislar las categorías no geográficas `1:0`[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
        ),
        (
            "valor",
            "Valor numérico",
            "Magnitud publicada en la unidad del cuadro (o en la columna unidad cuando el cuadro mezcla unidades).",
            "/datasets/macroeconomico_fiscal.datapackage.yaml#c01030801/valor",
            [],
            "Es nulo cuando la fuente no reporta cifra; consulte `dato_faltante` en los cuadros estándar[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
        ),
        (
            "variable",
            "Variable de modelo contable",
            f"Identificador snake_case de cada partida o indicador en los {datos.model_count} cuadros con modelo contable.",
            "/datasets/macroeconomico_real.datapackage.yaml#c01010101/variable",
            [{"predicate": "dct:conformsTo", "path": "/concepts/modelo_contable.md"}],
            "Su etiqueta legible (`rotulo`), tipo (`basica`, `compuesta`, `parcial`, `indicador`) y eventual `oculta_en_fuente` residen en `x-variables` de `datapackage.json`[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
        ),
        (
            "es_agregado",
            "Indicador de fila agregada",
            f"Booleano presente en {len(datos.es_agregado_pkgs)} cuadros estándar que distingue totales/subtotales (true) de filas sumables (false).",
            "/datasets/macroeconomico_fiscal.datapackage.yaml#c01030801/es_agregado",
            [{"predicate": "dct:conformsTo", "path": "/rules/es_agregado.md"}],
            "Consulte la regla [es_agregado](../rules/es_agregado.md) antes de agregar datos[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
        ),
        (
            "oculta_en_fuente",
            "Indicador de fila oculta en fuente",
            "Booleano que identifica filas presentes en el archivo HTML pero ocultas en la visualización web.",
            "/datasets/macroeconomico_fiscal.datapackage.yaml#c01030502/oculta_en_fuente",
            [{"predicate": "dct:conformsTo", "path": "/rules/oculta_en_fuente.md"}],
            f"Presente en {len(datos.oculta_std_counts)} cuadros estándar ({', '.join(f'`{k}`' for k in sorted(datos.oculta_std_counts))}) y como propiedad en {datos.oculta_model_vars} variables de modelos[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
        ),
        (
            "preliminar",
            "Indicador de dato preliminar",
            "Booleano que señala cifras sujetas a revisión por la fuente oficial.",
            "/datasets/macroeconomico_fiscal.datapackage.yaml#c01030801/preliminar",
            [],
            "Cuando es `true`, UDAPE o la institución fuente puede revisar la cifra en publicaciones posteriores[^udape_dossier].",
            [SOURCE_UDAPE],
        ),
        (
            "serie",
            "Identificador de serie metodológica",
            f"Diferencia series con cifras distintas para periodos superpuestos en {len(datos.serie_pkgs)} cuadros estándar.",
            "/datasets/social_pobreza_y_desigualdad.datapackage.yaml#c03060101/serie",
            [{"predicate": "dct:conformsTo", "path": "/rules/series_metodologicas.md"}],
            "Consulte la regla [series_metodologicas](../rules/series_metodologicas.md) antes de graficar o comparar periodos[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
        ),
        (
            "dato_faltante",
            "Motivo de dato faltante",
            "Cadena que explica por qué valor es nulo en una celda de un cuadro estándar.",
            "/datasets/macroeconomico_fiscal.datapackage.yaml#c01030801/dato_faltante",
            [],
            "Preserva el símbolo o motivo original de ausencia reportado en el HTML de UDAPE[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
        ),
    ]

    for slug, title, desc, res_ref, rels, body, srcs in var_defs:
        # Strict self-check: verify contract resource fragment exists
        contract_rel, frag = res_ref.lstrip("/").split("#", 1)
        rname, fname = frag.split("/", 1)
        if contract_rel not in contract_fields or rname not in contract_fields[contract_rel] or fname not in contract_fields[contract_rel][rname]:
            raise FailFastError(
                code="BROKEN_VARIABLE_BINDING",
                file=f"variables/{slug}.md",
                expected="existing contract#resource/field",
                observed=res_ref,
            )
        fn_notes = "\n".join(f"[^{s['id']}]: {s['title']} ({s['resource']})." for s in srcs)
        x_odkn = {"relations": rels} if rels else None
        write_text_lf(
            knowledge_dir / "variables" / f"{slug}.md",
            render_md(
                base_frontmatter(
                    "Variable",
                    title,
                    desc,
                    ["variable", slug],
                    srcs,
                    generated_at,
                    resource=res_ref,
                    x_odkn=x_odkn,
                ),
                f"# {title}\n\n{body}\n\n{fn_notes}\n",
            ),
        )
        register_concept(f"variables/{slug}")

    # ------------------------------------------------------------------
    # 8. Attested Computations (3 DuckDB SQL, named $parameters, single fenced block, no attester)
    # ------------------------------------------------------------------
    comp_defs = [
        (
            "resumen_catalogo_por_subarea",
            "Resumen de cuadros y filas por subárea (DuckDB)",
            "Consulta DuckDB de referencia sobre dim_cuadros.csv con all_varchar=true para contabilizar cuadros, filas y alertas de revisión por subárea.",
            [
                {"name": "dim_cuadros_csv", "type": "string"},
            ],
            """SELECT
  area,
  subarea,
  COUNT(*) AS cuadros,
  SUM(CAST(filas AS BIGINT)) AS filas_totales,
  SUM(CASE WHEN revisar = 'si' THEN 1 ELSE 0 END) AS cuadros_revisar
FROM read_csv($dim_cuadros_csv, header=true, all_varchar=true)
GROUP BY area, subarea
ORDER BY area, subarea;""",
            "Ejecutar con DuckDB desde `knowledge/` enlazando `$dim_cuadros_csv = 'datasets/dim_cuadros.csv'` en modo texto (`all_varchar=true`) para preservar códigos y vacíos antes de agregar[^mauforonda_dossier].",
            [SOURCE_MAUFORONDA],
        ),
        (
            "join_departamental_ine_dpa",
            "Cruce departamental UDAPE a INE-DPA preservando 1:0",
            "Consulta DuckDB de referencia que cruza valores brutos de departamento con ine_dpa_departamentos.csv mediante LEFT JOIN y all_varchar=true.",
            [
                {"name": "crosswalk_csv", "type": "string"},
                {"name": "ine_dept_csv", "type": "string"},
            ],
            """WITH cw AS (
  SELECT source_code, target_code, cardinality
  FROM read_csv($crosswalk_csv, header=true, all_varchar=true)
),
dpa AS (
  SELECT codigo_ine, departamento, sigla, poblacion_2024
  FROM read_csv($ine_dept_csv, header=true, all_varchar=true)
)
SELECT
  cw.source_code,
  cw.cardinality,
  cw.target_code,
  dpa.departamento AS departamento_ine,
  dpa.sigla
FROM cw
LEFT JOIN dpa ON cw.target_code = dpa.codigo_ine
ORDER BY cw.cardinality, cw.target_code, cw.source_code;""",
            f"Ejecutar con DuckDB desde `knowledge/` enlazando `$crosswalk_csv = 'crosswalks/departamentos_a_ine.csv'` y `$ine_dept_csv = 'classifications/ine_dpa_departamentos.csv'`. Emplea `all_varchar=true` para conservar ceros iniciales (`01`–`09`) y `LEFT JOIN` para no descartar las {dept_1a0} filas `1:0`[^datos_bo_ine_dpa][^mauforonda_dossier].",
            [SOURCE_MAUFORONDA, SOURCE_INE_DPA],
        ),
        (
            "join_municipal_ine_dpa",
            "Cruce municipal compuesto UDAPE a INE-DPA preservando 1:0",
            "Consulta DuckDB de referencia que cruza llaves compuestas <departamento>|<municipio> con ine_dpa_municipios.csv mediante LEFT JOIN y all_varchar=true.",
            [
                {"name": "crosswalk_csv", "type": "string"},
                {"name": "ine_mun_csv", "type": "string"},
            ],
            """WITH cw AS (
  SELECT source_code, target_code, cardinality
  FROM read_csv($crosswalk_csv, header=true, all_varchar=true)
),
dpa AS (
  SELECT codigo_ine, municipio, provincia, departamento
  FROM read_csv($ine_mun_csv, header=true, all_varchar=true)
)
SELECT
  cw.source_code,
  cw.cardinality,
  cw.target_code,
  dpa.departamento AS departamento_ine,
  dpa.municipio AS municipio_ine
FROM cw
LEFT JOIN dpa ON cw.target_code = dpa.codigo_ine
ORDER BY cw.cardinality, cw.target_code, cw.source_code;""",
            f"Ejecutar con DuckDB desde `knowledge/` enlazando `$crosswalk_csv = 'crosswalks/municipios_a_ine.csv'` y `$ine_mun_csv = 'classifications/ine_dpa_municipios.csv'`. Usa `all_varchar=true` para preservar códigos de 6 dígitos (`010101`–`090503`), resuelve los 9 homónimos mediante llave compuesta y conserva las {mun_1a0} filas `1:0` con `LEFT JOIN`[^datos_bo_ine_dpa][^mauforonda_dossier].",
            [SOURCE_MAUFORONDA, SOURCE_INE_DPA],
        ),
    ]
    cp_index_lines = []
    for slug, title, desc, params, sql, note, srcs in comp_defs:
        fn_notes = "\n".join(f"[^{s['id']}]: {s['title']} ({s['resource']})." for s in srcs)
        write_text_lf(
            knowledge_dir / "computations" / f"{slug}.md",
            render_md(
                base_frontmatter(
                    "Attested Computation",
                    title,
                    desc,
                    ["computacion", "duckdb", slug],
                    srcs,
                    generated_at,
                    extra={
                        "runtime": "duckdb/1.5.1",
                        "parameters": params,
                        "executor": {
                            "resource": "https://duckdb.org/",
                            "receipt": ["rows", "columns", "elapsed_ms"],
                        },
                    },
                ),
                f"""# {title}

{note}

# Computation

```sql
{sql}
```

{fn_notes}
""",
            ),
        )
        register_concept(f"computations/{slug}")
        cp_index_lines.append(f"* [{title}]({slug}.md) — {desc}")
    write_text_lf(
        knowledge_dir / "computations" / "index.md",
        "# Cómputos\n\nConsultas DuckDB de referencia con parámetros nombrados (`$param`, `all_varchar=true` y `LEFT JOIN` preservando `1:0`). Rutas relativas al directorio `knowledge/`. Sin `attester` hasta revisión humana.\n\n"
        + "\n".join(cp_index_lines)
        + "\n",
    )

    # ------------------------------------------------------------------
    # 9. Root knowledge/index.md and knowledge/log.md (no frontmatter on log.md!)
    # ------------------------------------------------------------------
    write_text_lf(
        knowledge_dir / "index.md",
        render_md(
            {
                "okf_version": "0.3",
                "title": "Dossier de Estadísticas de UDAPE (Bolivia)",
                "description": f"Paquete de conocimiento ODKN v0.4 / OKF v0.3 sobre los {len(datos.cuadros)} cuadros, {len(datos.subareas)} subáreas y {datos.total_rows:,} filas del Dossier de UDAPE con crosswalks XKOS hacia INE-DPA.",
                "license": "MIT",
                "x-odkn": {
                    "base_uri": BASE_URI,
                    "tlp_ceiling": "TLP:CLEAR",
                    "trust_policy": "gradual",
                    "prefixes": PREFIXES,
                    "type_map": {
                        "Classification": "data",
                        "Crosswalk": "data",
                    },
                },
            },
            f"""# Dossier de Estadísticas de UDAPE (Bolivia)

Paquete de conocimiento autodescriptivo e interlazado para los **{len(datos.cuadros)} cuadros** ({datos.std_count} estándar y {datos.model_count} con modelo contable, **{datos.total_rows:,} filas** en **{datos.resource_count} archivos Parquet**) del Dossier de Estadísticas Sociales y Económicas de UDAPE, sin duplicar `datos/` y referenciando cada Parquet mediante URL y hash SHA-256.

Estado de confianza Plane 2: `status: draft`, `tlp_ceiling: TLP:CLEAR`, `trust_policy: gradual`, **cero `verified[]` firmados**. Los metadatos y el código generador se publican bajo licencia MIT; las cifras pertenecen a UDAPE y a las fuentes citadas en cada cuadro.

```mermaid
graph LR
  DIM["datasets/dim_cuadros"] --> SUB["{len(datos.subareas)} datasets por subárea"]
  SUB --> PARQ["datos/*.parquet (ref + sha256)"]
  SUB --> VAR["{len(var_defs)} variables Contract-First"]
  VAR --> CL["{len(cls_defs)} clasificaciones (CSV/Parquet)"]
  VAR --> CW["{len(crosswalks)} crosswalks XKOS (1:0)"]
  CW --> REF["references/ine-dpa (commit 8830db2)"]
  SUB --> R["{len(rule_defs)} reglas de calidad"]
  CL --> CP["{len(comp_defs)} cómputos DuckDB"]
```

## Navegación

- [Datasets](datasets/index.md) — Catálogo maestro `dim_cuadros` y {len(datos.subareas)} datasets por subárea.
- [Clasificaciones](classifications/index.md) — {len(cls_defs)} tablas controladas (`areas`, `subareas`, `frecuencias`, `territorios`, `ine_dpa_*`).
- [Crosswalks XKOS](crosswalks/index.md) — {len(crosswalks)} tablas de correspondencia con cobertura 100 % y preservación `1:0`.
- [Variables Contract-First](variables/index.md) — {len(var_defs)} variables enlazadas a contratos Plane 0 (`#recurso/campo`).
- [Conceptos](concepts/index.md) — {len(concept_defs)} definiciones de dominio.
- [Reglas de calidad](rules/index.md) — {len(rule_defs)} reglas explícitas (`c01060802`, `es_agregado`, `oculta_en_fuente`, `x-identidades`, `serie`, duplicados, `1:0`, normalización municipal, países).
- [Cómputos DuckDB](computations/index.md) — {len(comp_defs)} consultas de referencia (`all_varchar=true`, `LEFT JOIN`).
- [Referencias](references/index.md) — Instantáneas fijadas de `datos-bo/ine-dpa` normalizadas a LF.
- [Bitácora](log.md) — Registro cronológico del paquete.
""",
        ),
    )

    write_text_lf(
        knowledge_dir / "log.md",
        f"""# Bitácora del paquete de conocimiento

## {generated_at[:10]}

- Generación determinista del paquete ODKN v0.4 / OKF v0.3 (`status: draft`, cero `verified[]`) mediante `scripts/odkn/build.py`.
- {len(datos.cuadros)} cuadros ({datos.std_count} estándar, {datos.model_count} con modelo), {len(datos.subareas)} subáreas, {datos.resource_count} recursos Parquet y {datos.total_rows:,} filas verificadas contra `datos/catalogo.csv`.
- Instantáneas `datos-bo/ine-dpa` fijadas al commit `8830db25da58e3a85af8944520c7d6cb309581a2` con normalización explícita CRLF→LF y enlazadas en `references/ine_dpa.md` (`x-odkn.distributions`).
- Crosswalks XKOS 100 % verificados: `departamentos_a_ine` ({cw_stats_summary['departamentos_a_ine']['total']}), `municipios_a_ine` ({cw_stats_summary['municipios_a_ine']['total']}), `provincias_a_ine` ({cw_stats_summary['provincias_a_ine']['total']}), `ciudades_a_ine` ({cw_stats_summary['ciudades_a_ine']['total']}), `paises_estandar` ({cw_stats_summary['paises_estandar']['total']}), `lugares_a_ine` ({cw_stats_summary['lugares_a_ine']['total']}, llave `<codigo>/<recurso>|<lugar>`).
- Remediación M1 Iteración 2: `Chuquisaca|J.A. de Padilla` → `0102` (`Azurduy`), desambiguación `<codigo>/<recurso>|<lugar>` en `lugares_a_ine.csv`, `Bolivia (Reimportaciones)` → `1:1`, regla `normalizacion_municipal.md` para overrides mapeados, parámetros DuckDB nombrados (`$param`) y endurecimiento *fail-fast* (`PATH_TRAVERSAL`, tipos Parquet, `x-filas`, `x-cuadro.codigo`, `oculta_en_fuente`, espacios en blanco, IPI y LF).
- {len(rule_defs)} reglas explícitas generadas para `c01060802` (`revisar=si`), `es_agregado` ({len(datos.es_agregado_pkgs)} cuadros), `oculta_en_fuente` ({len(datos.oculta_std_counts)} cuadros estándar y {datos.oculta_model_vars} variables de modelo), `{datos.identidades_fail_count}` discrepancias en `x-identidades`, `serie`, duplicados, `1:0`, normalización municipal y países.
""",
    )

    # ------------------------------------------------------------------
    # 10. Generate variables/index.md via odkn.sync_schema_indexes()
    # ------------------------------------------------------------------
    sync_result = odkn.sync_schema_indexes(knowledge_dir, check=False)
    if sync_result is None:
        raise FailFastError(
            code="SCHEMA_INDEX_FAILED",
            file="knowledge/variables/index.md",
            expected="sync_schema_indexes result",
            observed="None",
        )

    # ------------------------------------------------------------------
    # 11. Run odkn.profile_bundle_dir() for .odkn/drift/
    # ------------------------------------------------------------------
    profile_dt = dt.datetime.fromisoformat(generated_at)
    odkn.profile_bundle_dir(knowledge_dir, now=profile_dt)

    # ------------------------------------------------------------------
    # 12. Write .odkn/manifest.json via odkn.generate_manifest()
    # ------------------------------------------------------------------
    bundle = odkn.open_bundle(knowledge_dir)
    manifest_bytes = odkn.generate_manifest(bundle, now=profile_dt)
    write_text_lf(knowledge_dir / ".odkn" / "manifest.json", manifest_bytes.decode("utf-8"))

    # ------------------------------------------------------------------
    # 13. Final fail-fast bundle hygiene & limits check
    # ------------------------------------------------------------------
    file_count = 0
    total_bytes = 0
    for fpath in sorted(knowledge_dir.rglob("*")):
        if not fpath.is_file():
            continue
        file_count += 1
        sz = fpath.stat().st_size
        total_bytes += sz
        rel_str = str(fpath.relative_to(repo_root))
        if fpath.suffix.lower() in CONTROL_PLANE_SUFFIXES:
            if sz >= MAX_CONTROL_FILE_BYTES:
                raise FailFastError(
                    code="BUNDLE_CONTROL_FILE_LIMIT",
                    file=rel_str,
                    expected=f"< {MAX_CONTROL_FILE_BYTES} bytes",
                    observed=sz,
                )
        elif sz >= MAX_ASSET_FILE_BYTES:
            raise FailFastError(
                code="BUNDLE_ASSET_FILE_LIMIT",
                file=rel_str,
                expected=f"< {MAX_ASSET_FILE_BYTES} bytes",
                observed=sz,
            )
        if fpath.suffix.lower() in (".md", ".csv", ".yaml", ".yml", ".json"):
            assert_clean_bytes(
                fpath.read_bytes(),
                rel_str,
                forbid_html_comments=True,
                require_trailing_lf=True,
            )

    if file_count >= DEFAULT_MAX_FILES:
        raise FailFastError(
            code="BUNDLE_FILE_LIMIT",
            file="knowledge/",
            expected=f"< {DEFAULT_MAX_FILES} files",
            observed=file_count,
        )
    if total_bytes >= DEFAULT_MAX_BYTES:
        raise FailFastError(
            code="BUNDLE_SIZE_LIMIT",
            file="knowledge/",
            expected=f"< {DEFAULT_MAX_BYTES} bytes",
            observed=total_bytes,
        )

    return {
        "concepts": len(all_concept_ids),
        "cuadros": len(datos.cuadros),
        "total_rows": datos.total_rows,
        "parquet_resources": datos.resource_count,
        "files": file_count,
        "bytes": total_bytes,
        "crosswalks": cw_stats_summary,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build dossier_udape ODKN v0.4 / OKF v0.3 bundle.")
    parser.add_argument("--repo-root", default=str(pathlib.Path(__file__).resolve().parents[2]))
    parser.add_argument("--generated-at", default=DEFAULT_GENERATED_AT)
    args = parser.parse_args(argv)
    try:
        summary = build_bundle(pathlib.Path(args.repo_root), generated_at=args.generated_at)
    except FailFastError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
