---
type: Classification
title: Subáreas temáticas UDAPE
description: Clasificación de las 25 subáreas temáticas del Dossier UDAPE.
status: draft
tags:
- TLP:CLEAR
- clasificacion
- subareas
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
  - path: /classifications/subareas.datapackage.yaml
    sha256: 90bc83848edc3f3b64c60af160040287a5967ca6a45e0ee18648f4e46b6f607b
    byte_size: 492
    standard: tableschema/datapackage
  distributions:
  - path: /classifications/subareas.csv
    sha256: 8e1c0c85c520b010661b6c739b72d9a3cb184972f46ee036288ac8c0a305d4b0
    byte_size: 1944
    media_type: text/csv
  - path: /classifications/subareas.parquet
    sha256: 1d13e531acd20cc089897965321ff6ec7a7fcb744a9f7ef52a6a32b00c6f5a59
    byte_size: 3404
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
  - predicate: skos:broader
    path: /classifications/areas.md
---

# Subáreas temáticas UDAPE

Clasificación de las 25 subáreas temáticas del Dossier UDAPE. (25 filas, vigencia semiabierta `[valid_from, valid_to)`) [^udape_dossier] [^mauforonda_dossier].

- Contrato Plane 0: [subareas.datapackage.yaml](subareas.datapackage.yaml)
- Datos tabulares: [subareas.csv](subareas.csv) y [subareas.parquet](subareas.parquet)

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
