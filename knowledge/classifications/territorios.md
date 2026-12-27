---
type: Classification
title: Niveles territoriales del catálogo
description: Los 5 niveles de granularidad territorial declarados en datos/catalogo.csv (normaliza la etiqueta bruta
  'país' → pais).
status: draft
tags:
- TLP:CLEAR
- clasificacion
- territorios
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
  - path: /classifications/territorios.datapackage.yaml
    sha256: 0bdca46cc94a948f52715c73a5bb4f133e14e890b0c4b0690a7b00839e68cb7e
    byte_size: 435
    standard: tableschema/datapackage
  distributions:
  - path: /classifications/territorios.csv
    sha256: 8f9d7530a061238e0dda41f3f225baa3cea251796d33ad6060692c9433004ea4
    byte_size: 204
    media_type: text/csv
  - path: /classifications/territorios.parquet
    sha256: 08058f7b52f88f5ad8952152937376a9aa3f38ce423d8e0d13500eeb1ecdc9c8
    byte_size: 1526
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
  - predicate: skos:relatedMatch
    ref: https://datos.bo/bundles/ine-dpa/departamentos
---

# Niveles territoriales del catálogo

Los 5 niveles de granularidad territorial declarados en datos/catalogo.csv (normaliza la etiqueta bruta 'país' → pais). (5 filas, vigencia semiabierta `[valid_from, valid_to)`) [^udape_dossier] [^mauforonda_dossier].

- Contrato Plane 0: [territorios.datapackage.yaml](territorios.datapackage.yaml)
- Datos tabulares: [territorios.csv](territorios.csv) y [territorios.parquet](territorios.parquet)

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
