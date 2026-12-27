---
type: Dataset
title: Transporte (sectorial)
description: 'Conjunto de 8 cuadros UDAPE de la subárea transporte (sectorial): 8 estándar y 0 con modelo contable,
  sumando 5,527 filas en 8 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- sectorial
- transporte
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
  - path: /datasets/sectorial_transporte.datapackage.yaml
    sha256: 2c70eca9259e73caa0d6531c72ea447e425a93703d38ea52b943dd0feb6f9d88
    byte_size: 10978
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/transporte/indice_general_transporte_modalidad_ano_trimestre__base_1990_100/datos.parquet
    sha256: 0477c062f2f92fd67d249858b055a5189fb7dfdeecbc34780223a3329216889c
    byte_size: 7938
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/transporte/indice_general_transporte_modalidad_ano_trimestre__variacion_porcentual_similar_periodo_ano_anterior/datos.parquet
    sha256: 491728ce55118658413d412d237540f331929ff3e8d033de06a123d12b25ed44
    byte_size: 7309
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/transporte/indice_general_transporte_modalidad_ano_trimestre__variacion_pct_base_1990_100/datos.parquet
    sha256: 6923be0c6fdc092e9b45aedeb043ea38182a656036c3677fdab7bf6acc818b46
    byte_size: 7298
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/transporte/trafico_internacional_pasajeros_origen_destino_empresa_aerea/datos.parquet
    sha256: 56d62f034568dad8f94b64dd2410f92d5849afaf7449e47ec6a271cfd686eb8a
    byte_size: 3596
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/transporte/trafico_nacional_pasajeros_origen_destino_empresa_aerea/datos.parquet
    sha256: ebaf79f6303eee3d376fa577a27092749a0902aca0254970434d443fd710eea5
    byte_size: 2505
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/transporte/movimiento_internacional_carga_origen_destino_empresa_aerea/datos.parquet
    sha256: e884b035fd2d62a74a67b66af7e9dcb1bee11fff3a0c399ed74a1078e3d33af8
    byte_size: 3564
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/transporte/movimiento_nacional_carga_origen_destino_empresa_aerea/datos.parquet
    sha256: 2f04ff45657d6ece6f0dfe5bc602ea5e35a7909d2548d1984f0963070b1f4b73
    byte_size: 2641
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/transporte/paz_oruro_numero_pasajeros_transportados_cable_ano_mes/datos.parquet
    sha256: 42929a14886766c2f2a03d546b5fbead579e56546f28e67c9c930c78a44d9ffb
    byte_size: 3768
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
    ref: https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_abc_red_vial_fundamental_2024
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '1990-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1M
---

# Transporte (`sectorial/transporte`)

Agrupa **8 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **8** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **5,527 filas** en **8 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [sectorial_transporte.datapackage.yaml](sectorial_transporte.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Sectorial](../concepts/area_sectorial.md)

## Cuadros incluidos (8)

- `c02070101` — Índice general de transporte por modalidad según año y trimestre [base_1990_100] (estándar, 1,145 filas, nacional)
- `c02070102` — Índice general de transporte por modalidad según año y trimestre [variacion_porcentual_similar_periodo_ano_anterior] (estándar, 1,090 filas, nacional)
- `c02070103` — Índice general de transporte por modalidad según año y trimestre [variacion_pct_base_1990_100] (estándar, 1,090 filas, nacional)
- `c02070104` — Tráfico internacional de pasajeros origen/destino por empresa aérea (estándar, 648 filas, nacional)
- `c02070105` — Tráfico nacional de pasajeros origen/destino por empresa aérea (estándar, 264 filas, nacional)
- `c02070106` — Movimiento internacional de carga origen/destino según empresa aérea (estándar, 719 filas, nacional)
- `c02070107` — Movimiento nacional de carga origen/destino según empresa aérea (estándar, 311 filas, nacional)
- `c02070108` — La Paz - Oruro: número de pasajeros transportados por cable, por año según mes (estándar, 260 filas, ciudad)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
