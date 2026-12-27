---
type: Crosswalk
title: Crosswalk de países UDAPE a ISO 3166-1 alpha-3
description: Correspondencia exhaustiva de los 44 valores de la columna pais (incluyendo errata 'Paíaes Bajos (Holanda)'
  y 13 bloques comerciales/residuales/totales como 1:0).
status: draft
tags:
- TLP:CLEAR
- crosswalk
- xkos
- paises_estandar
- bolivia
sources:
- id: udape_dossier
  resource: https://dossier.udape.gob.bo/
  title: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia)
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
x-odkn:
  contracts:
  - path: /crosswalks/paises_estandar.datapackage.yaml
    sha256: 354c33b4fe5fc8a0aa468c57ca7a9cd20a6604635d8e49b00060dee1c1f3ff7c
    byte_size: 489
    standard: tableschema/datapackage
  distributions:
  - path: /crosswalks/paises_estandar.csv
    sha256: cddb72882f8e8f5a8d64c8c651d5b0428dee5d388468148030fc59ec9cc1c665
    byte_size: 2209
    media_type: text/csv
  - path: /crosswalks/paises_estandar.parquet
    sha256: 6031110c61149e59215320da77645b9ebedb9bc4df3cc1e59f501ab92a6d733e
    byte_size: 2603
    media_type: application/vnd.apache.parquet
  lineage:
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

# Crosswalk de países UDAPE a ISO 3166-1 alpha-3

Correspondencia exhaustiva de los 44 valores de la columna pais (incluyendo errata 'Paíaes Bajos (Holanda)' y 13 bloques comerciales/residuales/totales como 1:0). [^udape_dossier] [^mauforonda_dossier].

- **Total de correspondencias**: 44 (`1:0`: 13, `1:1`: 23, `N:1`: 8)
- **Códigos destino únicos**: 26
- Contrato Plane 0: [paises_estandar.datapackage.yaml](paises_estandar.datapackage.yaml)
- Tablas XKOS: [paises_estandar.csv](paises_estandar.csv) y [paises_estandar.parquet](paises_estandar.parquet)
- Regla `1:0`: [Preservación de valores no mapeables](../rules/territorio_no_mapeable_1a0.md)

Documenta la normalización de variantes históricas y la errata de origen `Paíaes Bajos (Holanda)` junto con la preservación `1:0` de bloques comerciales, reexportaciones, restos y totales. `Bolivia (Reimportaciones)` → `BOL` se clasifica `1:1` por ser la única etiqueta mapeada a `BOL` en la tabla.

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
