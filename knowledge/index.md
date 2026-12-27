---
okf_version: '0.3'
title: Dossier de Estadísticas de UDAPE (Bolivia)
description: Paquete de conocimiento ODKN v0.4 / OKF v0.3 sobre los 705 cuadros, 25 subáreas y 1,543,766 filas del
  Dossier de UDAPE con crosswalks XKOS hacia INE-DPA.
license: MIT
x-odkn:
  base_uri: https://www.andreschirinos.com/dossier_udape/knowledge/
  tlp_ceiling: TLP:CLEAR
  trust_policy: gradual
  prefixes:
    dct: http://purl.org/dc/terms/
    dcat: http://www.w3.org/ns/dcat#
    skos: http://www.w3.org/2004/02/skos/core#
    prov: http://www.w3.org/ns/prov#
    ine-dpa: https://datos.bo/bundles/ine-dpa/
    ine-data: https://datos.bo/bundles/ine-data/
    bcb-data: https://datos.bo/bundles/bcb-data/
    bo-comex: https://github.com/andres-chirinos/bo-comex/
    censo-2024: https://datos.bo/bundles/censo-2024/
    obscd: https://andres-chirinos.github.io/obscd/odkn/
    udape-sig: https://andres-chirinos.github.io/geodatos/odkn/udape_sig/
    wd: https://www.wikidata.org/wiki/
  type_map:
    Classification: data
    Crosswalk: data
---

# Dossier de Estadísticas de UDAPE (Bolivia)

Paquete de conocimiento autodescriptivo e interlazado para los **705 cuadros** (622 estándar y 83 con modelo contable, **1,543,766 filas** en **768 archivos Parquet**) del Dossier de Estadísticas Sociales y Económicas de UDAPE, sin duplicar `datos/` y referenciando cada Parquet mediante URL y hash SHA-256.

Estado de confianza Plane 2: `status: draft`, `tlp_ceiling: TLP:CLEAR`, `trust_policy: gradual`, **cero `verified[]` firmados**. Los metadatos y el código generador se publican bajo licencia MIT; las cifras pertenecen a UDAPE y a las fuentes citadas en cada cuadro.

```mermaid
graph LR
  DIM["datasets/dim_cuadros"] --> SUB["25 datasets por subárea"]
  SUB --> PARQ["datos/*.parquet (ref + sha256)"]
  SUB --> VAR["14 variables Contract-First"]
  VAR --> CL["7 clasificaciones (CSV/Parquet)"]
  VAR --> CW["6 crosswalks XKOS (1:0)"]
  CW --> REF["references/ine-dpa (commit 8830db2)"]
  SUB --> R["9 reglas de calidad"]
  CL --> CP["3 cómputos DuckDB"]
```

## Navegación

- [Datasets](datasets/index.md) — Catálogo maestro `dim_cuadros` y 25 datasets por subárea.
- [Clasificaciones](classifications/index.md) — 7 tablas controladas (`areas`, `subareas`, `frecuencias`, `territorios`, `ine_dpa_*`).
- [Crosswalks XKOS](crosswalks/index.md) — 6 tablas de correspondencia con cobertura 100 % y preservación `1:0`.
- [Variables Contract-First](variables/index.md) — 14 variables enlazadas a contratos Plane 0 (`#recurso/campo`).
- [Conceptos](concepts/index.md) — 6 definiciones de dominio.
- [Reglas de calidad](rules/index.md) — 9 reglas explícitas (`c01060802`, `es_agregado`, `oculta_en_fuente`, `x-identidades`, `serie`, duplicados, `1:0`, normalización municipal, países).
- [Cómputos DuckDB](computations/index.md) — 3 consultas de referencia (`all_varchar=true`, `LEFT JOIN`).
- [Referencias](references/index.md) — Instantáneas fijadas de `datos-bo/ine-dpa` normalizadas a LF.
- [Bitácora](log.md) — Registro cronológico del paquete.
