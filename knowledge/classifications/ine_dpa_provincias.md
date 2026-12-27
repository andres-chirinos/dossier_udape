---
type: Classification
title: Provincias de Bolivia (INE DPA)
description: Catálogo canónico de las 113 provincias de Bolivia con código INE de 4 dígitos e intervalo de vigencia
  [2012-01-01, ∞).
status: draft
tags:
- TLP:CLEAR
- clasificacion
- ine_dpa_provincias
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
  - path: /classifications/ine_dpa_provincias.datapackage.yaml
    sha256: 797593c27ccef5fc2606679c44e61a5f4a3fd03310cbfae6dd058bc9b47d2fc0
    byte_size: 524
    standard: tableschema/datapackage
  distributions:
  - path: /classifications/ine_dpa_provincias.csv
    sha256: 5d90ce3c901506569de637c73b61ccce4f026619dd18199176ffeb77c6cb198a
    byte_size: 4586
    media_type: text/csv
  - path: /classifications/ine_dpa_provincias.parquet
    sha256: cade0667edfefeaf92a040e021fb4507ecec167a5143f2057c4895b7a286be17
    byte_size: 4002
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
    ref: https://datos.bo/bundles/ine-dpa/provincias
  - predicate: skos:broader
    path: /classifications/ine_dpa_departamentos.md
---

# Provincias de Bolivia (INE DPA)

Catálogo canónico de las 113 provincias de Bolivia con código INE de 4 dígitos e intervalo de vigencia [2012-01-01, ∞). (113 filas, vigencia semiabierta `[valid_from, valid_to)`) [^datos_bo_ine_dpa].

- Contrato Plane 0: [ine_dpa_provincias.datapackage.yaml](ine_dpa_provincias.datapackage.yaml)
- Datos tabulares: [ine_dpa_provincias.csv](ine_dpa_provincias.csv) y [ine_dpa_provincias.parquet](ine_dpa_provincias.parquet)

[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
