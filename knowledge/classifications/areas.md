---
type: Classification
title: Áreas temáticas UDAPE
description: Clasificación de las 3 áreas temáticas principales del Dossier UDAPE.
status: draft
tags:
- TLP:CLEAR
- clasificacion
- areas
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
  - path: /classifications/areas.datapackage.yaml
    sha256: 2b842e02b915db60066818e11855438808d2d691712234898bfeeb2e9cf9df70
    byte_size: 405
    standard: tableschema/datapackage
  distributions:
  - path: /classifications/areas.csv
    sha256: a73035d6fb5f7970b7d08bc698114e037a1567c8e6988121c2819564113b6719
    byte_size: 151
    media_type: text/csv
  - path: /classifications/areas.parquet
    sha256: 9e864e3582a5d0ddf546b02812cc7a5eb62a9046af320b7e9a9b4ae0f11fc451
    byte_size: 1516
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
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q750
---

# Áreas temáticas UDAPE

Clasificación de las 3 áreas temáticas principales del Dossier UDAPE. (3 filas, vigencia semiabierta `[valid_from, valid_to)`) [^udape_dossier] [^mauforonda_dossier].

- Contrato Plane 0: [areas.datapackage.yaml](areas.datapackage.yaml)
- Datos tabulares: [areas.csv](areas.csv) y [areas.parquet](areas.parquet)

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
