---
type: Dataset
title: Vivienda (social)
description: 'Conjunto de 9 cuadros UDAPE de la subárea vivienda (social): 9 estándar y 0 con modelo contable, sumando
  12,705 filas en 9 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- social
- vivienda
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
  - path: /datasets/social_vivienda.datapackage.yaml
    sha256: 53fcfac26f0df7a0de3a2f29e40b4a7fbb1887a455e845d0987451795ef1583f
    byte_size: 14886
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/vivienda/distribucion_viviendas_area_geografica_disponibilidad_servicios/datos.parquet
    sha256: 5ce58b291244fa62935de6a93dab471a6996f3a9474623713c81eb8d2f436836
    byte_size: 11319
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/vivienda/distribucion_viviendas_tipo_tenencia_materiales_construccion_mas/datos.parquet
    sha256: dc48418ad2c55f092a2de42f6a839c6786986af0d14ae8b47cd09cb9c06d77b5
    byte_size: 11118
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/vivienda/consumo_agua_potable_departamento_tipo_servicio__miles_metros_cubicos/datos.parquet
    sha256: 64ea0f42d585c693f9e1c8265965c07072d2ad6bb9ed75bc9e1ff9ee010d5680
    byte_size: 8669
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/vivienda/consumo_agua_potable_departamento_tipo_servicio__estructura_pct/datos.parquet
    sha256: 51d618269b6cc9e90db8fda6b6222aab333fe9d8cbbaeef18bf32cd8d06dac3d
    byte_size: 7676
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/vivienda/consumo_agua_potable_departamento_tipo_servicio__variacion_pct/datos.parquet
    sha256: 0ec735bc5ef6231ea3e5e7e8d463501dd58b452ccd91029527cba474a9f862e2
    byte_size: 9209
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/vivienda/hogares_deficit_habitacional_area_geografica/datos.parquet
    sha256: a25dce6df25129e904b5cf3ceaefd0786b13fdd16427d2444aad63f3a0d82f81
    byte_size: 3374
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/vivienda/numero_viviendas_concluidas_tipo_intervencion/datos.parquet
    sha256: 605256416331c841d1ede3a74ff7127bdfa1e251425c5ad3e5398e90367658ac
    byte_size: 3394
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/vivienda/ejecucion_financiera_viviendas_tipo_intervencion/datos.parquet
    sha256: a8197494b8f3410581919777c425eb8fba06022c8aa2ecf0f68e75c6463b1d02
    byte_size: 4094
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/vivienda/personas_vulnerables_beneficiadas_viviendas_nuevas_o_cualitativas/datos.parquet
    sha256: 236eea4a1bad9472e884abd91d41d3c07263588958197d6b243f0ce44fd34d85
    byte_size: 4415
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:wasDerivedFrom
    path: /datasets/dim_cuadros.md
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q750
  - predicate: dct:conformsTo
    path: /concepts/area_social.md
  - predicate: skos:relatedMatch
    ref: https://datos.bo/bundles/censo-2024/dataset
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '1990-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1Y
---

# Vivienda (`social/vivienda`)

Agrupa **9 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **9** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **12,705 filas** en **9 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [social_vivienda.datapackage.yaml](social_vivienda.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Social](../concepts/area_social.md)

## Cuadros incluidos (9)

- `c03050101` — Distribución de viviendas por área geográfica, según disponibilidad de servicios básicos (estándar, 3,489 filas, nacional)
- `c03050102` — Distribución de viviendas según tipo, tenencia y materiales de construcción más utilizados, por año y área geográfica (estándar, 2,940 filas, nacional)
- `c03050103` — Consumo de agua potable, según departamento y tipo de servicio [miles_metros_cubicos] (estándar, 1,430 filas, departamento)
- `c03050104` — Consumo de agua potable, según departamento y tipo de servicio [estructura_pct] (estándar, 1,430 filas, departamento)
- `c03050105` — Consumo de agua potable, según departamento y tipo de servicio [variacion_pct] (estándar, 1,394 filas, departamento)
- `c03050106` — Hogares y déficit habitacional según área geográfica (estándar, 216 filas, nacional)
- `c03050107` — Número de viviendas concluidas, por tipo de intervención (estándar, 540 filas, departamento)
- `c03050108` — Ejecución financiera en viviendas, por tipo de intervención (estándar, 513 filas, departamento)
- `c03050109` — Personas vulnerables beneficiadas con viviendas nuevas o cualitativas (estándar, 753 filas, departamento)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
