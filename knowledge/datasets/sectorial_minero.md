---
type: Dataset
title: Minería (sectorial)
description: 'Conjunto de 10 cuadros UDAPE de la subárea minero (sectorial): 10 estándar y 0 con modelo contable,
  sumando 17,872 filas en 10 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- sectorial
- minero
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
  - path: /datasets/sectorial_minero.datapackage.yaml
    sha256: c974cf54107fc4c159a1f51b8927f5230e4bb0097299f9cd914b662b181e7432
    byte_size: 15254
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/minero/indice_volumen_fisico_mineria_mineral__base_1990_100/datos.parquet
    sha256: 06e2cea8ce943a4e20c1eb41621592826e4097cfc1f0709287fc860ff7903137
    byte_size: 8128
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/minero/indice_volumen_fisico_mineria_mineral__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet
    sha256: b1c91a1678e6609c59da4f70af2c400f0909a9df920ad9064223d47c9d8766bb
    byte_size: 9206
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/minero/indice_volumen_fisico_mineria_mineral__variacion_pct/datos.parquet
    sha256: 632c6516e4670e7c8f4727f1618b3b20174d75cadc850586f52e99019c4e1e34
    byte_size: 8935
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/minero/produccion_nacional_minerales__toneladas_metricas_finas/datos.parquet
    sha256: 20793d4cea5670c7a0275ec1c616fe6bc8961a865c0c7a2db4302d1da846686c
    byte_size: 10951
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/minero/produccion_nacional_minerales__variacion_pct/datos.parquet
    sha256: fb566f83f48e094355639148fab969042fca4a057995c82233e7494a36c4b9f7
    byte_size: 8552
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/minero/produccion_nacional_minerales__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet
    sha256: 3d73fd7973ce395604fb34874ad9a95f9b44c0ba20ee411b53472d3000e95de4
    byte_size: 8791
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/minero/valor_produccion_nacional_minerales__miles_usd/datos.parquet
    sha256: 432cbc43c131e5759416a9dd685f5d9822bcc999e03f6a950a0726f6eb9ccf61
    byte_size: 13635
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/minero/valor_produccion_nacional_minerales__variacion_pct/datos.parquet
    sha256: 66ddc37bb25e304f737c670117cc7b45b6fe3f8bf476db6c913331ee19fa08a9
    byte_size: 9267
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/minero/valor_produccion_nacional_minerales__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet
    sha256: cf13a9282a4f9669736f64fb92a2cbed3b7fdcf9c7b9632aa7e7d71039df9128
    byte_size: 10012
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/minero/regalias_sector_minero/datos.parquet
    sha256: 40800c0d21cf8cff9cf21efb358b3eca81bc8b690128335db66103f0bda1f30d
    byte_size: 2551
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:wasDerivedFrom
    path: /datasets/dim_cuadros.md
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q750
  - predicate: dct:conformsTo
    path: /concepts/area_sectorial.md
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '1980-01-01'
      end: '2025-12-31'
      accrual_periodicity: P3M
---

# Minería (`sectorial/minero`)

Agrupa **10 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **10** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **17,872 filas** en **10 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [sectorial_minero.datapackage.yaml](sectorial_minero.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Sectorial](../concepts/area_sectorial.md)

## Cuadros incluidos (10)

- `c02080101` — Índice de volumen físico de la minería por mineral [base_1990_100] (estándar, 1,570 filas, nacional)
- `c02080102` — Índice de volumen físico de la minería por mineral [variacion_porcentual_similar_periodo_ano_anterior] (estándar, 1,525 filas, nacional)
- `c02080103` — Índice de volumen físico de la minería por mineral [variacion_pct] (estándar, 1,525 filas, nacional)
- `c02080104` — Producción nacional de minerales [toneladas_metricas_finas] (estándar, 2,240 filas, nacional)
- `c02080105` — Producción nacional de minerales [variacion_pct] (estándar, 2,200 filas, nacional)
- `c02080106` — Producción nacional de minerales [variacion_porcentual_similar_periodo_ano_anterior] (estándar, 2,200 filas, nacional)
- `c02080107` — Valor de la producción nacional de minerales [miles_usd] (estándar, 2,200 filas, nacional)
- `c02080108` — Valor de la producción nacional de minerales [variacion_pct] (estándar, 2,160 filas, nacional)
- `c02080109` — Valor de la producción nacional de minerales [variacion_porcentual_similar_periodo_ano_anterior] (estándar, 2,160 filas, nacional)
- `c02080110` — Regalías del sector minero (estándar, 92 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
