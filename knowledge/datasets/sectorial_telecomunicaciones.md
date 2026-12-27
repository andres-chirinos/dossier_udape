---
type: Dataset
title: Telecomunicaciones (sectorial)
description: 'Conjunto de 6 cuadros UDAPE de la subárea telecomunicaciones (sectorial): 6 estándar y 0 con modelo
  contable, sumando 3,787 filas en 6 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- sectorial
- telecomunicaciones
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
  - path: /datasets/sectorial_telecomunicaciones.datapackage.yaml
    sha256: c692dd14837c0625a99b2d504580fae2d580977b2618836e7c4986cd2ca18009
    byte_size: 7335
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/telecomunicaciones/indice_cantidad_precio_valor_telecomunicaciones_ano_trimestre__base_2007_100/datos.parquet
    sha256: 7efdd6bf64726989913f5e0f011048d14343f5d37f64ca52fc7bf5d5371d1ff5
    byte_size: 7352
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/telecomunicaciones/indice_cantidad_precio_valor_telecomunicaciones_ano_trimestre__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet
    sha256: 9ae81f484a82ea2de8ad4ac18b7778dec20f95a7f8a4df9ad8022f51f1e71507
    byte_size: 7348
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/telecomunicaciones/indice_cantidad_precio_valor_telecomunicaciones_ano_trimestre__variacion_pct/datos.parquet
    sha256: 0c55f6c1f3bee1beb037e7d328b27c90256a2fee9d7bf14ff357cd30db024e51
    byte_size: 6687
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/telecomunicaciones/lineas_moviles_departamento/datos.parquet
    sha256: aff2b0037d34f503092cf0a9ea094fd6091e0bdacac795b2a3f4ae9e32e504bc
    byte_size: 2497
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/telecomunicaciones/lineas_moviles_modalidad_pago_prepago_postpago/datos.parquet
    sha256: 6b7e10c363f534270023ac4cdc4f4a952199d186cbef49c27f12dd71cfdab34e
    byte_size: 1703
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/telecomunicaciones/conexiones_internet_departamento/datos.parquet
    sha256: 5ccbb5504bfe4b4a2919b91f995a513f0f5fccdec6bb452eeb72dc232fc1c1ce
    byte_size: 2019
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
    ref: https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_radiobase_nov24
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '2000-01-01'
      end: '2025-12-31'
      accrual_periodicity: P3M
---

# Telecomunicaciones (`sectorial/telecomunicaciones`)

Agrupa **6 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **6** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **3,787 filas** en **6 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [sectorial_telecomunicaciones.datapackage.yaml](sectorial_telecomunicaciones.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Sectorial](../concepts/area_sectorial.md)

## Cuadros incluidos (6)

- `c02050101` — Índice de cantidad, precio y valor de telecomunicaciones según año y trimestre [base_2007_100] (estándar, 1,170 filas, nacional)
- `c02050102` — Índice de cantidad, precio y valor de telecomunicaciones según año y trimestre [variacion_porcentual_similar_periodo_ano_anterior] (estándar, 1,125 filas, nacional)
- `c02050103` — Índice de cantidad, precio y valor de telecomunicaciones según año y trimestre [variacion_pct] (estándar, 1,125 filas, nacional)
- `c02050104` — Líneas móviles según departamento (estándar, 181 filas, departamento)
- `c02050105` — Líneas móviles según modalidad de pago (prepago y postpago) (estándar, 60 filas, nacional)
- `c02050106` — Conexiones a internet según departamento (estándar, 126 filas, departamento)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
