---
type: Dataset
title: Sector Monetario (macroeconomico)
description: 'Conjunto de 21 cuadros UDAPE de la subárea monetario (macroeconomico): 11 estándar y 10 con modelo
  contable, sumando 92,707 filas en 35 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- macroeconomico
- monetario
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
  - path: /datasets/macroeconomico_monetario.datapackage.yaml
    sha256: 89b9cb882a603de49436a716fad8191413d80492b5e7239415ef05ece7802ece
    byte_size: 42694
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/base_monetaria_origen_destino/base_monetaria.parquet
    sha256: 18138f40b8ae45dfd96e5854f875ad4db94030b82b4e3b96f1a078d9063105e8
    byte_size: 27510
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/base_monetaria_origen_destino/base_monetaria_anual.parquet
    sha256: 9a07370f2dcd7fc8efc9ff310cf8fecae6d6d569d2d60945d8763c4676b4cbc1
    byte_size: 4172
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/variables_monetarias__miles_bs/datos.parquet
    sha256: b71f978330e1ae683f0115b50395c77f4ebde5d4752b08fac622aa3eec2a42e4
    byte_size: 42881
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/agregados_monetarios__miles_bs/datos.parquet
    sha256: 34edeb2d7dd93da86edac4dbe44afb5163ade26bb209a2815212b9630888ad56
    byte_size: 19921
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/agregados_monetarios__pct_pib/datos.parquet
    sha256: 95503253ceb80742c99653537abcebfefd027c52485b8a1ae22f81534bcaae60
    byte_size: 2584
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/velocidad_circulacion_dinero/datos.parquet
    sha256: 19b3c00bb9fda6ab3b832f4664cfb0448d0805977a14d86fc3e77abb0b0387f2
    byte_size: 2293
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/variables_monetarias__pct_pib/datos.parquet
    sha256: 9e575fec918c43f86f087319805c0f51aa59976091720107f01c6ba8dbbb6ad5
    byte_size: 3371
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/activos_sistema_bancario/activos_1980_2011.parquet
    sha256: a6780d3d3f2e7bc6eb20584e53b8997e70bb83ef0f7a696a98fe661930a3734f
    byte_size: 21558
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/activos_sistema_bancario/activos_1980_2011_anual.parquet
    sha256: ea71728c4c5a6d538f3011490589563e6a3d455943205e6bfaad73a68437ac05
    byte_size: 4594
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/activos_sistema_bancario/activos_2012.parquet
    sha256: f119a67898542e28a07c8d3459bdaa79027999a0365a161ea3ff2429a44f0e51
    byte_size: 15449
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/activos_sistema_bancario/activos_2012_anual.parquet
    sha256: 73a3f299f6af346aadd0558de99c164089deb4e5304ce8f9c6f4b9e6e4256681
    byte_size: 3015
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_1980_1999.parquet
    sha256: 8bdeb85cc295985a69736352dd21c45964fe8ebcca414d07d836fa0fb5455f0d
    byte_size: 15188
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_1980_1999_anual.parquet
    sha256: 8faa7adb2a8a2f3e56740c8c1ce52a8563959420c2b1fb303e56065854e8a591
    byte_size: 3924
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_2000.parquet
    sha256: d23a74c45c6ec3174c696ffdd56cf6d24d761da15d5fd37c2527c3ab574f36e2
    byte_size: 37609
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/pasivos_sistema_bancario_primera_parte/pasivos_2000_anual.parquet
    sha256: 81395b8d41653ef910a999f01917b7074304dafd8c585439ec466b9fe9b8c0fb
    byte_size: 5312
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_1980_2003.parquet
    sha256: 10e465381e583a656da792f30a48645e34ee57c464c4569910ce84ad7f1d4ed5
    byte_size: 9469
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_1980_2003_anual.parquet
    sha256: a9955d9fb5bc5f80f4d014a009668e6b490495153e31944cce9f871770e869a2
    byte_size: 3092
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_2004.parquet
    sha256: fd48f5fc2dc500f0f32e99a308f1be2f956017681ecde63e235af2af0cc84dad
    byte_size: 15224
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/pasivos_sistema_bancario_segunda_parte/pasivos_2004_anual.parquet
    sha256: fa4e2bc5974920ad03898ebde82cb4a43fb384fa9fd29b055a9befe57ad413b1
    byte_size: 3262
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/tasas_interes_anuales_activas_sistema_bancario/datos.parquet
    sha256: dce8a814906f945ec0bf8aa9a9ea071a5d51fd0516bfe300e2065a4f57076d0f
    byte_size: 10387
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/tasas_interes_anuales_pasivas_sistema_bancario/datos.parquet
    sha256: fba7c4768b4c0db90fa85b915ae8c7ff067fb2d17ff99c7071f421593e1c7c17
    byte_size: 13524
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/tasas_interes_reales_anuales/datos.parquet
    sha256: c81f9e1f66fb7db9a8c8dc09905ec27f3d09c1fb2a9868e9b973ef804a411073
    byte_size: 9736
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/tasas_interes_internacionales/datos.parquet
    sha256: ffd905bab4bfb31d13336927bf19698e2659f88a8a30de0b9c341ad4dbf7f6da
    byte_size: 7362
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/tasas_encaje_legal/datos.parquet
    sha256: 0a03f022482ce7b986900079211282eac5fef2550c8e16e81911fcfcb1800edb
    byte_size: 2614
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/situacion_encaje_legal_sistema_bancario_moneda_nacional/encaje_legal.parquet
    sha256: ffd96af072363bdb7108e17052239997475d3abddb672847eb2db651f96bff63
    byte_size: 42952
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/situacion_encaje_legal_sistema_bancario_moneda_extranjera/encaje_legal.parquet
    sha256: 8acb03f96300f3f5e0b54c5ef1ba77ed10d57da5c8f328204891350ad7995072
    byte_size: 40011
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/situacion_encaje_legal_sistema_bancario_moneda_nacional_mantenimiento__miles_bs__1998_2025/encaje_legal.parquet
    sha256: 1bb32d09d993805b0d909f9cf1017e71c448f0889d30a838f8f715fa6a8a4fe6
    byte_size: 22229
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/situacion_encaje_legal_sistema_bancario_moneda_nacional_mantenimiento__miles_bs__2002_2025/encaje_legal.parquet
    sha256: 3eb7d66c95ece724708f6a0a12adebef35f05b441a82bbea8e531e062e3cf5b9
    byte_size: 30553
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/tipo_cambio_para_ajuste_cuentas_bancarias/datos.parquet
    sha256: d9c4a15bf98f1f1357cc782e7f787f18fd405733cee9b4e4a42bc50ba9814b5c
    byte_size: 2334
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/reservas_internacionales_sistema_bancario_consolidado/reservas_1990_2012.parquet
    sha256: a011a7dfb32219f20a972adab13a70ed9c3fb8e02d4e7697ecb46e3c7999a2fa
    byte_size: 10170
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/reservas_internacionales_sistema_bancario_consolidado/reservas_1990_2012_anual.parquet
    sha256: 1126459ef8d7fe73905fda347ca868affdd6a890e79e5ed39838d0dc088adf87
    byte_size: 2175
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/reservas_internacionales_sistema_bancario_consolidado/reservas_2013.parquet
    sha256: 3810858651df82b431cc4d79385aaf362dd4eb6f73e4a557fbfbbfedc59f5bcb
    byte_size: 3321
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/reservas_activos_externos_consolidados/reservas_1990_2012.parquet
    sha256: c7d5bd5e4adee47211d688d1fccdbce35d85525d655a1b415acdd8517e8d4fee
    byte_size: 10838
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/reservas_activos_externos_consolidados/reservas_1990_2012_anual.parquet
    sha256: aea50f309d6074e1d931c33c478084b2ae1650b028287c09d876c355b1ad8610
    byte_size: 2203
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/monetario/reservas_activos_externos_consolidados/reservas_2013.parquet
    sha256: 6e7e990e357e89b573013a94916bb78473f69f5418c8a46d62df365db3faec46
    byte_size: 10278
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:wasDerivedFrom
    path: /datasets/dim_cuadros.md
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q750
  - predicate: dct:conformsTo
    path: /concepts/area_macroeconomico.md
  - predicate: skos:relatedMatch
    ref: https://datos.bo/bundles/bcb-data/datasets/estadisticas_semanales_bcb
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

# Sector Monetario (`macroeconomico/monetario`)

Agrupa **21 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **11** cuadros jerárquicos estándar y **10** cuadros con modelo contable, con **92,707 filas** en **35 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [macroeconomico_monetario.datapackage.yaml](macroeconomico_monetario.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Macroeconómica](../concepts/area_macroeconomico.md)

## Cuadros incluidos (21)

- `c01040101` — Base monetaria por origen y destino (modelo, 4,693 filas, nacional)
- `c01040102` — Variables monetarias [miles_bs] (estándar, 7,176 filas, nacional)
- `c01040103` — Agregados monetarios [miles_bs] (estándar, 3,743 filas, nacional)
- `c01040104` — Agregados monetarios [pct_pib] (estándar, 288 filas, nacional)
- `c01040105` — Velocidad de circulación del dinero (estándar, 288 filas, nacional)
- `c01040106` — Variables monetarias [pct_pib] (estándar, 552 filas, nacional)
- `c01040107` — Activos del sistema bancario (modelo, 6,837 filas, nacional)
- `c01040108` — PASIVOS DEL SISTEMA BANCARIO (Primera Parte) (modelo, 10,110 filas, nacional)
- `c01040109` — PASIVOS DEL SISTEMA BANCARIO (Segunda Parte) (modelo, 4,196 filas, nacional)
- `c01040201` — Tasas de interés anuales activas del sistema bancario (estándar, 5,730 filas, nacional)
- `c01040202` — Tasas de interés anuales pasivas del sistema bancario (estándar, 9,829 filas, nacional)
- `c01040203` — Tasas de interés reales anuales (estándar, 4,404 filas, nacional)
- `c01040204` — Tasas de interés internacionales (estándar, 2,438 filas, nacional)
- `c01040301` — Tasas de encaje legal (estándar, 591 filas, nacional)
- `c01040302` — Situación de encaje legal del sistema bancario - moneda nacional (modelo, 6,453 filas, nacional)
- `c01040303` — Situación de encaje legal del sistema bancario - moneda extranjera (modelo, 6,453 filas, nacional)
- `c01040304` — Situación de encaje legal del sistema bancario - moneda nacional con mantenimiento de valor (modelo, 6,451 filas, nacional)
- `c01040305` — Situación de encaje legal del sistema bancario - moneda nacional con mantenimiento de valor con relación a la UFV (modelo, 5,414 filas, nacional)
- `c01040401` — Tipo de cambio para ajuste de cuentas bancarias (estándar, 552 filas, nacional)
- `c01040501` — Reservas internacionales del sistema bancario consolidado (modelo, 2,140 filas, nacional)
- `c01040502` — Reservas y activos externos consolidados (modelo, 4,369 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
