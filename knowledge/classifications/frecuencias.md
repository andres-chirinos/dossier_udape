---
type: Classification
title: Frecuencias temporales
description: Periodicidades presentes en catalogo.csv (incluyendo sin_frecuencia para los 5 cuadros sin frecuencia
  declarada). Normaliza '' → sin_frecuencia y espacios a '_' ('anual y trimestral' → anual_y_trimestral, 'por periodos
  de dos semanas' → por_periodos_de_dos_semanas).
status: draft
tags:
- TLP:CLEAR
- clasificacion
- frecuencias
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
  - path: /classifications/frecuencias.datapackage.yaml
    sha256: 01c3464d2f920f577379969341415d301d3b9482c1212fea345bbb033ecb0c03
    byte_size: 466
    standard: tableschema/datapackage
  distributions:
  - path: /classifications/frecuencias.csv
    sha256: ee5b99f3d1ef4fb248c76f6d780ee18482b157d4d4053186f2d16bca0109f172
    byte_size: 346
    media_type: text/csv
  - path: /classifications/frecuencias.parquet
    sha256: 5218beecee25522c9f9eee88abb2b9a5a28f19b2a461a4642eca2380ec8cf55c
    byte_size: 1949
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
---

# Frecuencias temporales

Periodicidades presentes en catalogo.csv (incluyendo sin_frecuencia para los 5 cuadros sin frecuencia declarada). Normaliza '' → sin_frecuencia y espacios a '_' ('anual y trimestral' → anual_y_trimestral, 'por periodos de dos semanas' → por_periodos_de_dos_semanas). (6 filas, vigencia semiabierta `[valid_from, valid_to)`) [^udape_dossier] [^mauforonda_dossier].

- Contrato Plane 0: [frecuencias.datapackage.yaml](frecuencias.datapackage.yaml)
- Datos tabulares: [frecuencias.csv](frecuencias.csv) y [frecuencias.parquet](frecuencias.parquet)

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
