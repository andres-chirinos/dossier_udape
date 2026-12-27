---
type: Dataset
title: Sector Real (PIB) (macroeconomico)
description: 'Conjunto de 31 cuadros UDAPE de la subárea real (macroeconomico): 16 estándar y 15 con modelo contable,
  sumando 14,647 filas en 31 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- macroeconomico
- real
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
  - path: /datasets/macroeconomico_real.datapackage.yaml
    sha256: e1da19d3d8d5d52788a36b3ff2bf75ccec914dc12406e751d72d147db4a2a1ec
    byte_size: 36636
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/pib_actividad_economica__miles_bs_1990/pib_actividad.parquet
    sha256: fdb81cac9449a79fe6b4b732f0b8d1993f05ea203a0bb8ecae416c2c0bfcac2b
    byte_size: 10029
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/pib_tipo_actividad_economica_precios_constantes__variacion_pct/datos.parquet
    sha256: 58a31b7068972c1f8eeb8bdf9880a323675a876095d93190e1001f816d968cc9
    byte_size: 10539
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/pib_tipo_actividad_economica_precios_constantes__estructura_pct/pib_actividad.parquet
    sha256: e40cf0ad50016d3e01c617d6549f9667d68539725faa42de73e6f48930ecc2eb
    byte_size: 6956
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/pib_actividad_economica__miles_bs/pib_actividad.parquet
    sha256: 404f93f59507710d1d77416e0a74cd4ff82b4541bd231d9e6ef63efd5c8fbe3e
    byte_size: 10140
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/deflactores_implicitos_pib_rama_actividad_economica/datos.parquet
    sha256: 5bf8726facf2b0d3afa4912b7a18eb77565d83054b1921898f54d581fea688ae
    byte_size: 11960
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/pib_tipo_gasto__miles_bs_1990/pib_gasto.parquet
    sha256: 9f2aa24a700d335fa749d0663d0fc2575cb9e7e8ad1ba12f712c8186e6d3bc73
    byte_size: 3552
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/pib_tipo_gasto_precios_constantes__variacion_pct/datos.parquet
    sha256: e415488a2a36692f756ee8d058bb4372ed8ace4496774a1919f87b71c3e775c0
    byte_size: 3284
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/pib_tipo_gasto_precios_constantes__estructura_pct/pib_gasto.parquet
    sha256: 85772f98cf89d59e1b84d20e50f700228a171ca373634043cdc3b16c0956d8c2
    byte_size: 3088
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/pib_tipo_gasto__miles_bs/pib_gasto.parquet
    sha256: ac6e669a98112010f8463c73c55d8bf1f39a58a6f48d00e26972e6aaf7cdeb73
    byte_size: 3535
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/deflactor_implicito_pib_tipo_gasto/datos.parquet
    sha256: a4de2e6c6979888e294a79b740519cb047a5ec75caa734d4d878ce938635d4c8
    byte_size: 3328
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/oferta_demanda_final__miles_bs_1990/oferta_demanda.parquet
    sha256: eb5dc273339a630d7019a08745025968769272d472350b24dc91ac04d0b8eba2
    byte_size: 3932
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/oferta_demanda_final__variacion_pct/datos.parquet
    sha256: c2691b796e14527b83c0cef7c1e03044da5d36ae90270356472e34223dbafa2a
    byte_size: 4666
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/oferta_demanda_final_precios_constantes/oferta_demanda.parquet
    sha256: 9defa784ea5ecaef38016c2295865b06e691461f76f0a46b2503d5a065d2bc0b
    byte_size: 3423
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/oferta_demanda_final__miles_bs/oferta_demanda.parquet
    sha256: c0a9e04ff3e74714b2f6fe07277e9a40b4c60ce19294e11f8e4b2e5f06e5bd63
    byte_size: 3962
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/deflactor_implicito_oferta_demanda_final/datos.parquet
    sha256: 825ae376941e953af26dd789354a67a7e0e0bde74979c5d343dd549f7f466ba2
    byte_size: 5125
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/pib_enfoque_gasto/pib_gasto.parquet
    sha256: efafbebd38a53fcae0fa14f981f0e44528183f400e7d50e2ca2d8356acafcdbe
    byte_size: 1903
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/estructura_pib_enfoque_gasto/datos.parquet
    sha256: e7ca14350a8353b73784f359cdc2b719edacae62278d012ef67ee11d24c52e0a
    byte_size: 3469
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/pib_actividad_economica__base_2017_millones_bs_corrientes/pib_actividad.parquet
    sha256: 08e61a7e3c14e03b4b04f4c2f92b347bb4713ff9eb2611ff05c0bdf705c632c4
    byte_size: 2375
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/estructura_pib_actividad_economica/datos.parquet
    sha256: 8d6a7f7e864a0cf60ca681c77f36d17147bb6d70410c6ae7518a82eda8a7b564
    byte_size: 3739
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/vab_actividad_economica/vab_actividad.parquet
    sha256: b5bab3646fe16b82a5aa932fddd78f5347fb0131d4f230c3b5a9f81110a81192
    byte_size: 3755
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/estructura_vab_actividad_economica/datos.parquet
    sha256: 6c174830f6d7d0559faddbe64c9a07d5e0c9562d75f776b1feddbd35ce1dc0a4
    byte_size: 4918
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/medidas_volumen_encadenadas_pib_enfoque_gasto/pib_gasto.parquet
    sha256: 242196f559efdb2c724c331eebfca767a4d66e748fb3d62fa1d3b5eca87a6d1e
    byte_size: 1896
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/contribucion_variacion_medidas_volumen_encadenadas_pib_enfoque_gasto/datos.parquet
    sha256: 2d8238c780a701e87cc2338d31798c43b5e2efce59a9ed9acc2744df5a291482
    byte_size: 3412
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/medidas_volumen_encadenadas_vab_actividad_economica/vab_actividad.parquet
    sha256: 63d33fcf1382cd8e60f69233849a7b24222e5559c100469ff673595d5ff49ae3
    byte_size: 3735
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/indices_volumen_encadenadas_vab_actividad_economica/datos.parquet
    sha256: 0422d12d22c89c23e12803a784aa8441a5bd2dc12dbefc69f46db4bd922793b3
    byte_size: 5431
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/variacion_medidas_volumen_encadenadas_vab_actividad_economica/datos.parquet
    sha256: 4b91a9668716e1e70d4302b3315cebe6bbbfbda353578d64ce542a532848d35b
    byte_size: 5238
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/contribucion_variacion_medidas_volumen_encadenadas_pib_actividad__base_2017_pct__2017_2025/datos.parquet
    sha256: 0cd3e74d870292ace20f794a840a068c2fadabe5f171728d4b1120e68dbe94ff
    byte_size: 4711
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/medidas_volumen_encadenadas_pib_actividad_economica/pib_actividad.parquet
    sha256: 59a60d9b64cd837c880df1ab50e7ab22de1ed6f6a79b93a43a1591f9dd278b52
    byte_size: 2359
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/indices_volumen_encadenadas_pib_actividad_economica/datos.parquet
    sha256: d9f5e16ff6fdc16d99e6479781e91aa37bd9197a3128caf2d97a460006298cc7
    byte_size: 3876
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/variacion_medidas_volumen_encadenadas_pib_actividad_economica/datos.parquet
    sha256: e0c77d81688faef12eeb1f9379b14532995625fc978a4da5dccd27f0cc944647
    byte_size: 4032
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/real/contribucion_variacion_medidas_volumen_encadenadas_pib_actividad__base_2017_pct__2017_2025_2/datos.parquet
    sha256: d8b3f656757fe9c174654eb135188c7e044ddb537ae07ed2a5abf6531a870940
    byte_size: 3859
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
    ref: https://datos.bo/bundles/ine-data/datasets/familias_documentos_ine
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '1980-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1Y
---

# Sector Real (PIB) (`macroeconomico/real`)

Agrupa **31 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **16** cuadros jerárquicos estándar y **15** cuadros con modelo contable, con **14,647 filas** en **31 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [macroeconomico_real.datapackage.yaml](macroeconomico_real.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Macroeconómica](../concepts/area_macroeconomico.md)

## Cuadros incluidos (31)

- `c01010101` — Producto interno bruto por actividad económica [miles_bs_1990] (modelo, 1,514 filas, nacional)
- `c01010102` — Producto interno bruto por tipo de actividad económica a precios constantes [variacion_pct] (estándar, 1,486 filas, nacional)
- `c01010103` — Producto interno bruto por tipo de actividad económica a precios constantes [estructura_pct] (modelo, 1,514 filas, nacional)
- `c01010104` — Producto interno bruto por actividad económica [miles_bs] (modelo, 1,514 filas, nacional)
- `c01010105` — Deflactores implícitos del PIB por rama de actividad económica (estándar, 1,515 filas, nacional)
- `c01010106` — Producto interno bruto por tipo de gasto [miles_bs_1990] (modelo, 315 filas, nacional)
- `c01010107` — Producto interno bruto por tipo de gasto a precios constantes [variacion_pct] (estándar, 308 filas, nacional)
- `c01010108` — Producto interno bruto por tipo de gasto a precios constantes [estructura_pct] (modelo, 315 filas, nacional)
- `c01010109` — Producto interno bruto por tipo de gasto [miles_bs] (modelo, 315 filas, nacional)
- `c01010110` — Deflactor implícito del PIB por tipo de gasto (estándar, 315 filas, nacional)
- `c01010111` — Oferta y demanda final [miles_bs_1990] (modelo, 450 filas, nacional)
- `c01010112` — Oferta y demanda final [variacion_pct] (estándar, 440 filas, nacional)
- `c01010113` — Oferta y demanda final a precios constantes (modelo, 450 filas, nacional)
- `c01010114` — Oferta y demanda final [miles_bs] (modelo, 450 filas, nacional)
- `c01010115` — Deflactor implícito de la oferta y demanda final (estándar, 450 filas, nacional)
- `c01010116` — Producto interno bruto por el enfoque del gasto (modelo, 72 filas, nacional)
- `c01010117` — Estructura del producto interno bruto por el enfoque del gasto (estándar, 72 filas, nacional)
- `c01010118` — Producto interno bruto por actividad económica [base_2017_millones_bs_corrientes] (modelo, 162 filas, nacional)
- `c01010119` — Estructura del producto interno bruto por actividad económica (estándar, 162 filas, nacional)
- `c01010120` — Valor agregado bruto por actividad económica (modelo, 360 filas, nacional)
- `c01010121` — Estructura del valor agregado bruto por actividad económica (estándar, 360 filas, nacional)
- `c01010122` — Medidas de volumen encadenadas del producto interno bruto por el enfoque del gasto (modelo, 72 filas, nacional)
- `c01010123` — Contribución a la variación de las medidas de volumen encadenadas del producto interno bruto por el enfoque del gasto (estándar, 64 filas, nacional)
- `c01010124` — Medidas de volumen encadenadas del valor agregado bruto por actividad económica (modelo, 360 filas, nacional)
- `c01010125` — Índices de volumen encadenadas del valor agregado bruto por actividad económica (estándar, 360 filas, nacional)
- `c01010126` — Variación de las medidas de volumen encadenadas del valor agregado bruto por actividad económica (estándar, 320 filas, nacional)
- `c01010127` — Contribución a la variación de las medidas de volumen encadenadas del producto interno bruto por actividad económica [base_2017_pct__2017_2025] (estándar, 320 filas, nacional)
- `c01010128` — Medidas de volumen encadenadas del producto interno bruto por actividad económica (modelo, 162 filas, nacional)
- `c01010129` — Índices de volumen encadenadas del producto interno bruto por actividad económica (estándar, 162 filas, nacional)
- `c01010130` — Variación de las medidas de volumen encadenadas del producto interno bruto por actividad económica (estándar, 144 filas, nacional)
- `c01010131` — Contribución a la variación de las medidas de volumen encadenadas del producto interno bruto por actividad económica [base_2017_pct__2017_2025_2] (estándar, 144 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
