---
type: Dataset
title: Turismo (sectorial)
description: 'Conjunto de 8 cuadros UDAPE de la subárea turismo (sectorial): 8 estándar y 0 con modelo contable,
  sumando 4,372 filas en 8 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- sectorial
- turismo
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
  - path: /datasets/sectorial_turismo.datapackage.yaml
    sha256: 0aca181695448a5382db9cb369e36c5258924b25e808994f01e568fb3021bae8
    byte_size: 12395
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/turismo/ingreso_visitantes_extranjeros_meses__numero_personas/datos.parquet
    sha256: c8b7b8ac1b0ac1757e314805a1282f5f8219e5583a1fe6e1d81280f223dc0c96
    byte_size: 4054
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/turismo/ingreso_visitantes_extranjeros_meses__estructura_pct/datos.parquet
    sha256: c06e646f4e216ab62226161f39c2b90cb6e3a1951081e8cfe7d885e0abec7e0d
    byte_size: 2570
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/turismo/establecimientos_hospedaje_categoria_hotelera/datos.parquet
    sha256: dcbc783eb8d2efee3adb2563a2e9f96009e7bad17c80400d7e498327f9c0e058
    byte_size: 4432
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/turismo/camas_categoria_hotelera/datos.parquet
    sha256: 1efda332db87c1af5c22054d4616e4b4b3107a8e90fa304a708beb3056bb812f
    byte_size: 5042
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/turismo/habitaciones_disponibles_categoria_hotelera/datos.parquet
    sha256: 0a05607852919acb62fc2cd7e2ed2e8cc2f596c78a9e2164a35fbf21690a8a4f
    byte_size: 4934
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/turismo/llegada_visitantes_establecimientos_hospedaje_principales_ciudades/datos.parquet
    sha256: b8042ce7ac0cb659fbdcb396166b913ee5aaf49db42939d931af185db716ee41
    byte_size: 8038
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/turismo/llegada_viajeros_internacionales_modo_transporte_tipo_viajero/datos.parquet
    sha256: 4454ef0063441c800dd06217502be44b938ad77fc92d007916859f6cc5029737
    byte_size: 4673
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/turismo/salida_viajeros_internacionales_modo_transporte_tipo_viajero/datos.parquet
    sha256: e860e0e3645150dbb246b4381060f7f8d905bb19887cd8470decfbbe3d2df408
    byte_size: 4651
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
      start: '1982-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1M
---

# Turismo (`sectorial/turismo`)

Agrupa **8 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **8** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **4,372 filas** en **8 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [sectorial_turismo.datapackage.yaml](sectorial_turismo.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Sectorial](../concepts/area_sectorial.md)

## Cuadros incluidos (8)

- `c02060101` — Ingreso de visitantes extranjeros según meses [numero_personas] (estándar, 572 filas, nacional)
- `c02060102` — Ingreso de visitantes extranjeros según meses [estructura_pct] (estándar, 572 filas, nacional)
- `c02060103` — Establecimientos de hospedaje según categoría hotelera (estándar, 510 filas, nacional)
- `c02060104` — Camas según categoría hotelera (estándar, 510 filas, nacional)
- `c02060105` — Habitaciones disponibles, según categoría hotelera (estándar, 510 filas, nacional)
- `c02060106` — Llegada de visitantes a establecimientos de hospedaje en las principales ciudades (estándar, 990 filas, departamento)
- `c02060107` — Llegada de viajeros internacionales, según modo de transporte y tipo de viajero (estándar, 354 filas, nacional)
- `c02060108` — Salida de viajeros internacionales, según modo de transporte y tipo de viajero (estándar, 354 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
