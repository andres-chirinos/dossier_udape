---
type: Classification
title: Municipios de Bolivia (INE DPA)
description: Catálogo canónico de los 343 municipios y autonomías indígenas de Bolivia con código INE de 6 dígitos
  e intervalo de vigencia [2012-01-01, ∞).
status: draft
tags:
- TLP:CLEAR
- clasificacion
- ine_dpa_municipios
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
  - path: /classifications/ine_dpa_municipios.datapackage.yaml
    sha256: 462cb43ccee29f69d19e125e4184539e6525d9bc5059fe8e06c6028f313eba1d
    byte_size: 650
    standard: tableschema/datapackage
  distributions:
  - path: /classifications/ine_dpa_municipios.csv
    sha256: 3a20bfde8ce42b6777d9ebe5528ed49cc1c184811efaf5ce0d90ce21839b61b6
    byte_size: 20658
    media_type: text/csv
  - path: /classifications/ine_dpa_municipios.parquet
    sha256: 5edd4e6f828e80cee5ee40bcdccdf3a9ab2ac771e9192f6d2d3bd931db516c5c
    byte_size: 11108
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
    ref: https://datos.bo/bundles/ine-dpa/municipios
  - predicate: skos:broader
    path: /classifications/ine_dpa_provincias.md
---

# Municipios de Bolivia (INE DPA)

Catálogo canónico de los 343 municipios y autonomías indígenas de Bolivia con código INE de 6 dígitos e intervalo de vigencia [2012-01-01, ∞). (343 filas, vigencia semiabierta `[valid_from, valid_to)`) [^datos_bo_ine_dpa].

- Contrato Plane 0: [ine_dpa_municipios.datapackage.yaml](ine_dpa_municipios.datapackage.yaml)
- Datos tabulares: [ine_dpa_municipios.csv](ine_dpa_municipios.csv) y [ine_dpa_municipios.parquet](ine_dpa_municipios.parquet)

[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
