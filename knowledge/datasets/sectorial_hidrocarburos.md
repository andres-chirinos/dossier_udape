---
type: Dataset
title: Hidrocarburos (sectorial)
description: 'Conjunto de 10 cuadros UDAPE de la subárea hidrocarburos (sectorial): 10 estándar y 0 con modelo contable,
  sumando 9,169 filas en 10 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- sectorial
- hidrocarburos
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
  - path: /datasets/sectorial_hidrocarburos.datapackage.yaml
    sha256: 1436fa75a33af4e402beb89e6365f699ff99ec65b9af9054a8ec79f304342b55
    byte_size: 14082
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/hidrocarburos/indices_cantidad_precio_valor_sector_hidrocarburos__base_1988_base_1990/datos.parquet
    sha256: 2973853faa549c47545db3f697cd192d2beb32d76f228d5b7ab75beb0f724da2
    byte_size: 5673
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/hidrocarburos/indices_cantidad_precio_valor_sector_hidrocarburos__variacion_porcentual_similar_periodo_ano_anterior_base_1988/datos.parquet
    sha256: a6fc2dcf37c10977d4d49993a1f3988f4beedb511276a109c4b74e077990e70a
    byte_size: 5252
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/hidrocarburos/indices_cantidad_precio_valor_sector_hidrocarburos__variacion_pct_base_1988/datos.parquet
    sha256: b4ce098b1c6bfe49f9213bf0ec1aa561a2a654f3aba15a5524c392cdb5ac703a
    byte_size: 4860
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/hidrocarburos/comercializacion_mensual_derivados_petroleo/datos.parquet
    sha256: 08ce848630d4c6cd5535fe76992a45be6fc905b34fd1469f148595270aa940c4
    byte_size: 13593
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/hidrocarburos/petroleo_liquidacion_regalias_participaciones/datos.parquet
    sha256: 328e6a9fb8e0b0bff130380f54d2672b514983d7c4045a11ccdecd61bb3df814
    byte_size: 5574
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/hidrocarburos/gas_natural_liquidacion_regalias_participaciones/datos.parquet
    sha256: 903e6f97ed2d8a0c9a93636dfdb08516853f93bbc30797da827d350fd8f64ef7
    byte_size: 5175
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/hidrocarburos/gas_licuado_petroleo_glp_liquidacion_regalias_participaciones/datos.parquet
    sha256: 0ce7c698d909badef8b2fc9d1b021081a5914e79b4b4fb5b3dc18409db142e59
    byte_size: 4936
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/hidrocarburos/total_hidrocarburos_liquidacion_regalias_participaciones/datos.parquet
    sha256: 2da70364a0e98a82fe30c93038fcbed1b7e1b2bda6802cc4757f9fbee13e7f7b
    byte_size: 5046
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/hidrocarburos/precio_internacional_petroleo_wti/datos.parquet
    sha256: 6be3ead5d1acbc11bf24124ce39f029e0b7e0bb26ae895f8959881bc1e670414
    byte_size: 3175
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/hidrocarburos/precio_internacional_gas_licuado_petroleo/datos.parquet
    sha256: 646c89b54b2c73a98af023b4c0c2f120af14f604e5196b2e1a9c53c2ff17468d
    byte_size: 10478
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
      accrual_periodicity: P1M
---

# Hidrocarburos (`sectorial/hidrocarburos`)

Agrupa **10 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **10** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **9,169 filas** en **10 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [sectorial_hidrocarburos.datapackage.yaml](sectorial_hidrocarburos.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Sectorial](../concepts/area_sectorial.md)

## Cuadros incluidos (10)

- `c02020101` — Índices de cantidad, precio y valor del sector hidrocarburos [base_1988_base_1990] (estándar, 924 filas, nacional)
- `c02020102` — Índices de cantidad, precio y valor del sector hidrocarburos [variacion_porcentual_similar_periodo_ano_anterior_base_1988] (estándar, 884 filas, nacional)
- `c02020103` — Índices de cantidad, precio y valor del sector hidrocarburos [variacion_pct_base_1988] (estándar, 896 filas, nacional)
- `c02020104` — Comercialización mensual de derivados de petróleo (estándar, 2,574 filas, nacional)
- `c02020105` — Petróleo: liquidación de regalías y participaciones (estándar, 384 filas, departamento)
- `c02020106` — Gas natural: liquidación de regalías y participaciones (estándar, 377 filas, departamento)
- `c02020107` — Gas licuado de petróleo (GLP): liquidación de regalías y participaciones (estándar, 377 filas, departamento)
- `c02020108` — Total hidrocarburos: liquidación de regalías y participaciones (estándar, 377 filas, departamento)
- `c02020109` — Precio internacional del petróleo (wti) (estándar, 360 filas, nacional)
- `c02020110` — Precio internacional de gas licuado de petróleo (estándar, 2,016 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
