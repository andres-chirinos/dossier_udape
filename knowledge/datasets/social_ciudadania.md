---
type: Dataset
title: Ciudadanía (social)
description: 'Conjunto de 12 cuadros UDAPE de la subárea ciudadania (social): 11 estándar y 1 con modelo contable,
  sumando 4,566 filas en 12 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- social
- ciudadania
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
  - path: /datasets/social_ciudadania.datapackage.yaml
    sha256: 4377ee1c4920558f1238dc8d3afc3605049fa3dfeaed8684a370be281d2b6d65
    byte_size: 14766
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/cedulas_identidad_emitidas_ano_departamento_sexo/datos.parquet
    sha256: d6cb0cedeaf40fabedea5aa4ca67c27ca41dd9b7b8432c6e690a830ed5429ba3
    byte_size: 9047
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/cedulas_identidad_emitidas_ano_grupos_edad/datos.parquet
    sha256: 17ca033790a2779174b522b25361cc96bdafbe78d7238e53ff321e696298b4c1
    byte_size: 4240
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/cedulas_identidad_emitidas_bolivianas_bolivianos_exterior_ano_sexo/datos.parquet
    sha256: d80066fcedf8f6d1ad9721ce4857ad59ec76d6eaba280183c0c88fb8b91bfdd7
    byte_size: 3231
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/cedulas_identidad_extranjero_emitidas_ano_departamento/datos.parquet
    sha256: f23cf058b2a6773c37f1cc72e760ca235e74fa72b6e7531bc762358b74044e16
    byte_size: 3169
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/licencias_para_conducir_emitidas_dentro_fuera_territorio_nacional_ano/licencias.parquet
    sha256: e369771008b8b5e4eb35dd8ed1c368f5039f8e4e93e16c99ba267ec83386b126
    byte_size: 4666
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/emision_distribucion_porcentual_pasaportes_corrientes_ano_departamento/datos.parquet
    sha256: f23ca1e80d4090863ed6725823474ee71efd09197c8d7ca3f26cb8a8c43910a0
    byte_size: 2112
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/emision_pasaportes_diplomaticos_oficiales_ano_tipo_sexo/datos.parquet
    sha256: 4826304f5ca0645f9a2ac094df59831cb643b526ea9eb35753fe912782bfe902
    byte_size: 2158
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/flujo_migratorio_ano_nacionalidad/datos.parquet
    sha256: 08a205087edb85325146a032944e1f3636e9723f4e5ba6bf60826f94cd42ae0a
    byte_size: 4379
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/flujo_migratorio_ano_tipo_puesto_control_migratorio/datos.parquet
    sha256: 57ac9ec21425f318d91eeaf0a7ff2c493d0a9aa0ab833280b1b5db5fb1c80813
    byte_size: 2891
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/flujo_viajeros_provenientes_exterior_ano_motivo_viaje/datos.parquet
    sha256: 83094a903373cf6d183097435d18046c1135ad7efcd51dbb3d4e367427ab85f9
    byte_size: 2237
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/poblacion_inscrita_padron_electoral_biometrico_sexo_departamento/datos.parquet
    sha256: efa5ee2d33701808de6db484e064833b9a04bf9f54c20a55a37b05fb4774efae
    byte_size: 3262
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/ciudadania/poblacion_inscrita_padron_electoral_biometrico_ano_sexo_grupos_edad/datos.parquet
    sha256: 552663b1e74d2e58b83130685c8a6b6c65f0849f2f7be03f9f70daed6e1a0dea
    byte_size: 3710
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:wasDerivedFrom
    path: /datasets/dim_cuadros.md
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q750
  - predicate: dct:conformsTo
    path: /concepts/area_social.md
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '2006-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1Y
---

# Ciudadanía (`social/ciudadania`)

Agrupa **12 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **11** cuadros jerárquicos estándar y **1** cuadros con modelo contable, con **4,566 filas** en **12 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [social_ciudadania.datapackage.yaml](social_ciudadania.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Social](../concepts/area_social.md)

## Cuadros incluidos (12)

- `c03090101` — Cédulas de identidad emitidas por año, según departamento y sexo (estándar, 1,350 filas, departamento)
- `c03090102` — Cédulas de identidad emitidas por año, según grupos de edad (estándar, 360 filas, nacional)
- `c03090103` — Cédulas de identidad emitidas a bolivianas y bolivianos en el exterior por año, según sexo (estándar, 168 filas, nacional)
- `c03090104` — Cédulas de identidad de extranjero emitidas por año, según departamento (estándar, 504 filas, departamento)
- `c03090105` — Licencias para conducir emitidas dentro y fuera del territorio nacional por año, según lugar de emisión (modelo, 532 filas, nacional)
- `c03090106` — Emisión y distribución porcentual de pasaportes corrientes por año, según departamento (estándar, 144 filas, departamento)
- `c03090107` — Emisión de pasaportes diplomáticos y oficiales por año, según tipo y sexo (estándar, 180 filas, nacional)
- `c03090108` — Flujo migratorio por año, según nacionalidad (estándar, 416 filas, nacional)
- `c03090109` — Flujo migratorio por año, según tipo de puesto de control migratorio (estándar, 96 filas, nacional)
- `c03090110` — Flujo de viajeros provenientes del exterior por año, según motivo de viaje (estándar, 60 filas, nacional)
- `c03090111` — Población inscrita en el padrón electoral biométrico, según sexo y departamento (estándar, 324 filas, departamento)
- `c03090112` — Población inscrita en el padrón electoral biométrico por año, según sexo y grupos de edad (estándar, 432 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
