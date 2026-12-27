---
type: Crosswalk
title: Crosswalk de departamentos UDAPE a INE-DPA
description: Correspondencia exhaustiva de los 24 valores distintos de la columna departamento (9 departamentos
  en Title Case y snake_case, y 6 agregados/residuales 1:0) hacia códigos INE de 2 dígitos.
status: draft
tags:
- TLP:CLEAR
- crosswalk
- xkos
- departamentos_a_ine
- bolivia
sources:
- id: udape_dossier
  resource: https://dossier.udape.gob.bo/
  title: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia)
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
- id: datos_bo_ine_dpa
  resource: https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa
  title: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
x-odkn:
  contracts:
  - path: /crosswalks/departamentos_a_ine.datapackage.yaml
    sha256: 8563ffcb09964a515eea32d4cb5f2ab5cef407b2713387ed7bf2636fc47223d6
    byte_size: 496
    standard: tableschema/datapackage
  distributions:
  - path: /crosswalks/departamentos_a_ine.csv
    sha256: e779616994e3173bf2e836ed4948ecb0cb2481833a46354bb6605fdd8d313969
    byte_size: 974
    media_type: text/csv
  - path: /crosswalks/departamentos_a_ine.parquet
    sha256: 6a2e7be6ac8ad68046625ef66205c196486c3d882749d11dabd2b6834b3171f0
    byte_size: 2073
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:used
    path: /classifications/ine_dpa_departamentos.md
  - relation: prov:used
    path: /datasets/dim_cuadros.md
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '2012-01-01'
      end: null
      accrual_periodicity: P1Y
---

# Crosswalk de departamentos UDAPE a INE-DPA

Correspondencia exhaustiva de los 24 valores distintos de la columna departamento (9 departamentos en Title Case y snake_case, y 6 agregados/residuales 1:0) hacia códigos INE de 2 dígitos. [^udape_dossier] [^mauforonda_dossier] [^datos_bo_ine_dpa].

- **Total de correspondencias**: 24 (`1:0`: 6, `N:1`: 18)
- **Códigos destino únicos**: 9
- Contrato Plane 0: [departamentos_a_ine.datapackage.yaml](departamentos_a_ine.datapackage.yaml)
- Tablas XKOS: [departamentos_a_ine.csv](departamentos_a_ine.csv) y [departamentos_a_ine.parquet](departamentos_a_ine.parquet)
- Regla `1:0`: [Preservación de valores no mapeables](../rules/territorio_no_mapeable_1a0.md)

Incluye las 9 formas `snake_case` de los modelos contables y preserva explícitamente `1:0` para `bidepartamental`, `multidepartamental`, `nacional`, `Nacional sin departamento`, `Otros` y `total`.

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
