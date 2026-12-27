---
type: Dataset
title: Electricidad (sectorial)
description: 'Conjunto de 4 cuadros UDAPE de la subárea electricidad (sectorial): 4 estándar y 0 con modelo contable,
  sumando 4,272 filas en 4 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- sectorial
- electricidad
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
  - path: /datasets/sectorial_electricidad.datapackage.yaml
    sha256: 11b54b3720d8ddc0fa8ba8f57cedc2272b0c747a11e657d5e34e783dd719dad8
    byte_size: 5878
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/electricidad/indice_cantidad_precio_valor_consumo_energia_electrica__base_1988_100_base_1990_100/datos.parquet
    sha256: d35697c14f25137f05ed3a4a820f56238b5d376a50eb3f7f1a4ef9bd0226e5c8
    byte_size: 5536
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/electricidad/indice_cantidad_precio_valor_consumo_energia_electrica__variacion_porcentual_similar_periodo_ano_anterior_base_1988/datos.parquet
    sha256: 520dc2d647563da8e73a63983659338238b145560f0050203c9dc72ba211888b
    byte_size: 5542
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/electricidad/indice_cantidad_precio_valor_consumo_energia_electrica__variacion_pct_base_1988_100/datos.parquet
    sha256: 70c7208ed50eed7126a840d1ae6419f3643b5877bd7ae1ef43bae917bd42a438
    byte_size: 5631
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/electricidad/ventas_totales_electricidad_consumidor_final/datos.parquet
    sha256: 7032cba9b855cbb448c0ee4157ffb54d38ec4d84f7a74c59c44d7623a5cb631e
    byte_size: 11294
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:wasDerivedFrom
    path: /datasets/dim_cuadros.md
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q750
  - predicate: dct:conformsTo
    path: /concepts/area_sectorial.md
  - predicate: skos:relatedMatch
    ref: https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_lineas_media_tension_2024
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

# Electricidad (`sectorial/electricidad`)

Agrupa **4 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **4** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **4,272 filas** en **4 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [sectorial_electricidad.datapackage.yaml](sectorial_electricidad.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Sectorial](../concepts/area_sectorial.md)

## Cuadros incluidos (4)

- `c02010101` — Índice de cantidad, precio y valor del consumo de energía eléctrica (estándar, 678 filas, nacional)
- `c02010102` — Índice de cantidad, precio y valor de consumo de energía eléctrica [variacion_porcentual_similar_periodo_ano_anterior_base_1988] (estándar, 675 filas, nacional)
- `c02010103` — Índice de cantidad, precio y valor de consumo de energía eléctrica [variacion_pct_base_1988_100] (estándar, 663 filas, nacional)
- `c02010104` — Ventas totales de electricidad a consumidor final (estándar, 2,256 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
