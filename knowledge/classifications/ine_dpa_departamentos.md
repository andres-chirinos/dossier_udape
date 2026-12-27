---
type: Classification
title: Departamentos de Bolivia (INE DPA)
description: Catálogo canónico de los 9 departamentos de Bolivia con código INE de 2 dígitos e intervalo de vigencia
  [2012-01-01, ∞).
status: draft
tags:
- TLP:CLEAR
- clasificacion
- ine_dpa_departamentos
- bolivia
sources:
- id: datos_bo_ine_dpa
  resource: https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa
  title: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
x-odkn:
  contracts:
  - path: /classifications/ine_dpa_departamentos.datapackage.yaml
    sha256: 2004cb26a17db211ca469ea044628d3f7890c0865065c91ed39be3cff02e93a3
    byte_size: 682
    standard: tableschema/datapackage
  distributions:
  - path: /classifications/ine_dpa_departamentos.csv
    sha256: 77ba7ef0cf62a181440806015bc33d1930740f0f14609387b059e0edabfe6aa5
    byte_size: 710
    media_type: text/csv
  - path: /classifications/ine_dpa_departamentos.parquet
    sha256: 4c9de83ef91667603e1c43996bd362809a119444a374ec9b1da7ad6bb6fe1750
    byte_size: 3313
    media_type: application/vnd.apache.parquet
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
  relations:
  - predicate: skos:exactMatch
    ref: https://datos.bo/bundles/ine-dpa/departamentos
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q750
---

# Departamentos de Bolivia (INE DPA)

Catálogo canónico de los 9 departamentos de Bolivia con código INE de 2 dígitos e intervalo de vigencia [2012-01-01, ∞). (9 filas, vigencia semiabierta `[valid_from, valid_to)`) [^datos_bo_ine_dpa].

- Contrato Plane 0: [ine_dpa_departamentos.datapackage.yaml](ine_dpa_departamentos.datapackage.yaml)
- Datos tabulares: [ine_dpa_departamentos.csv](ine_dpa_departamentos.csv) y [ine_dpa_departamentos.parquet](ine_dpa_departamentos.parquet)

[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
