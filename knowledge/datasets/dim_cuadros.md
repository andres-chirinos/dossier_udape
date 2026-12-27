---
type: Dataset
title: Catálogo maestro de cuadros (dim_cuadros)
description: Índice maestro de los 705 cuadros del Dossier UDAPE (622 jerárquicos estándar y 83 con modelo contable)
  con 1,543,766 filas verificadas y metadatos de trazabilidad.
status: draft
tags:
- TLP:CLEAR
- catalogo
- udape
- bolivia
- metadatos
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
  - path: /datasets/dim_cuadros.datapackage.yaml
    sha256: 82ddabd31c2e0c796da96b145ea4d02b2c166a93cdcd21c41dc5bc43dd4c00a4
    byte_size: 2179
    standard: tableschema/datapackage
  distributions:
  - path: /datasets/dim_cuadros.csv
    sha256: 2852da350abca4fff94f9b8e5bb8ec02e42d843b9b6f404fd68dad2df3a3cda0
    byte_size: 269921
    media_type: text/csv
  - path: /datasets/dim_cuadros.parquet
    sha256: 2aa92608799646da655ea1ee0c2ab6ecf500a40623c25997d4500851487bb47e
    byte_size: 99472
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/catalogo.csv
    sha256: b5798440437977ed5d458fb367746556d401daeb9eeb497fc1ed6b80d7dedb73
    byte_size: 396798
    media_type: text/csv
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/etiquetas.parquet
    sha256: 9c0538ee4a682e43c3dd75f7b87f8e797e1f463d2eba336a8aae20c08a9616e6
    byte_size: 258054
    media_type: application/vnd.apache.parquet
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '1957-01-01'
      end: '2030-12-31'
      accrual_periodicity: P1Y
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q750
  - predicate: skos:relatedMatch
    ref: https://datos.bo/bundles/ine-data/datasets/familias_documentos_ine
  - predicate: skos:relatedMatch
    ref: https://datos.bo/bundles/bcb-data/datasets/estadisticas_semanales_bcb
  - predicate: skos:relatedMatch
    ref: https://github.com/andres-chirinos/bo-comex/datasets/exportaciones
  - predicate: skos:relatedMatch
    ref: https://datos.bo/bundles/censo-2024/dataset
  - predicate: skos:relatedMatch
    ref: https://andres-chirinos.github.io/obscd/odkn/datasets/obscd_dossier
---

# Catálogo maestro de cuadros (`dim_cuadros`)

Reúne los **705 cuadros** (622 estándar y 83 con modelo contable) distribuidos en **25 subáreas** y **768 archivos Parquet** que suman **1,543,766 filas** verificadas contra `datos/catalogo.csv`[^mauforonda_dossier]. Las cifras oficiales pertenecen a UDAPE[^udape_dossier] y a las fuentes primarias citadas en cada cuadro.

- Contrato tabular local: [dim_cuadros.datapackage.yaml](dim_cuadros.datapackage.yaml)
- Copias locales perfilables: [dim_cuadros.csv](dim_cuadros.csv) y [dim_cuadros.parquet](dim_cuadros.parquet)
- Índice de etiquetas en origen: `datos/etiquetas.parquet` (42,671 filas, 632 paquetes, 37 columnas)
- Cuadro con revisión obligatoria: [c01060802 (`revisar=si`)](../rules/c01060802_revisar.md)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (extracción MIT de los 705 cuadros en formato Parquet).
