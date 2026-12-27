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
    sha256: a77b3592ff3cf25d094f8f6d78e0bc616dcacd9c2f191afeebd46ef64da1cded
    byte_size: 2209
    media_type: text/csv
  - path: /crosswalks/paises_estandar.parquet
    sha256: 302a7b91d425f8f39ae432b0668398667ec836b846f755efb2904cf891caaad4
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

- **Total de correspondencias**: 44 (`1:0`: 13, `1:1`: 22, `N:1`: 9)
- **Códigos destino únicos**: 26
- Contrato Plane 0: [paises_estandar.datapackage.yaml](paises_estandar.datapackage.yaml)
- Tablas XKOS: [paises_estandar.csv](paises_estandar.csv) y [paises_estandar.parquet](paises_estandar.parquet)
- Regla `1:0`: [Preservación de valores no mapeables](../rules/territorio_no_mapeable_1a0.md)

Documenta la normalización de variantes históricas y la errata de origen `Paíaes Bajos (Holanda)` junto con la preservación `1:0` de bloques comerciales, reexportaciones, restos y totales.

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
