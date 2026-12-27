---
type: Dataset
title: Sector Externo (macroeconomico)
description: 'Conjunto de 45 cuadros UDAPE de la subárea externo (macroeconomico): 35 estándar y 10 con modelo contable,
  sumando 156,351 filas en 50 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- macroeconomico
- externo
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
  - path: /datasets/macroeconomico_externo.datapackage.yaml
    sha256: 08a203ec16ccb194bed0f7940e6270d08cb9f687b5bfbefa3e3d892cdea7e91f
    byte_size: 66829
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/cotizacion_mensual_oficial_paralela_dolar_norteamericano/datos.parquet
    sha256: aeebc23fc5eba3f3f7f4db1163e5cb3c0d448cfd0821e21c5aca064e6701fd4e
    byte_size: 8515
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/cotizacion_fin_mes_dolar_norteamericano/datos.parquet
    sha256: e9541cd8cd99e75c93564e1cf0b8e01bcefea97f4f63e3d66a4cf7aef0bdd822
    byte_size: 3741
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/cotizacion_oficial_monedas_promedio_anual/datos.parquet
    sha256: f452f9dbf843a9ea5836d58c05cc31f43c34030a2ad08f88627af7d4bb63f4cf
    byte_size: 5080
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/tipos_cambio_oficiales_fin_periodo/datos.parquet
    sha256: 9ca0b1d1a00bca4ddf5083d8358306974511214f5f0ad04128ea472cb41c08c1
    byte_size: 5443
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/tipos_cambio_oficiales_promedio/datos.parquet
    sha256: e7eed0380b1f878ff765903b6438deeb09834634089e8889e2b6da827bc5c2cd
    byte_size: 6756
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/tipo_cambio_dolar_d_e_g_e_c_u_euro/datos.parquet
    sha256: 9229cefe140917a50ce89d91294128bb7131ad24f0da557cf277f6ef19d1335e
    byte_size: 11527
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indices_tipo_cambio_real_bilateral_principales_socios_comerciales/datos.parquet
    sha256: 3e792632e9989fbe37222495f16819c20df865f87c74582aa5cee2faec95a9d0
    byte_size: 36889
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indices_tipo_cambio_real_multilateral_regionalizado_principales_socios/datos.parquet
    sha256: 32de2ed0209a05ae514c67c4edfaad54696ca390714adf5160aa50267de26be1
    byte_size: 9769
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indices_tipo_cambio_real_bilateral_multilateral_principales_socios__base_agosto_2003/datos.parquet
    sha256: e1c34c70bd3679c30396dc0e893628316cf1b1da0d1647d263bd282943c605c9
    byte_size: 22852
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indices_tipo_cambio_real_bilateral_multilateral_principales_socios__base_2022/datos.parquet
    sha256: f3977e4985419796bc921aead18f84127b2fa20ee661a46f9564b58148a7c227
    byte_size: 15009
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/composicion_exportaciones_productos_tradicionales_no_tradicionales/datos.parquet
    sha256: 390c76908140a2829a74e21eb54e8ed524f756384e10b2dd6569461a93c208ba
    byte_size: 9049
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/composicion_importaciones_uso_o_destino_economico/datos.parquet
    sha256: 84ee136d4c6df25a14330da4ff392bb7f8d42a2d353fa6537c369989da3440ff
    byte_size: 5245
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/resumen_exportaciones_paises/datos.parquet
    sha256: 2344fd61d781dc3bccf61226ba13d03d9be36fb94eaca6c6c0ad77b6d533df11
    byte_size: 6337
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/resumen_importaciones_paises/datos.parquet
    sha256: 75a95a801c9154aa80b69a358c7870f3b83e0fb3a954194753e1bec0e4c0c632
    byte_size: 7511
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/comercio_bolivia_regiones_economicas/datos.parquet
    sha256: 89a6423da24bd6616655b4c865bf802399863c978ed579aa1c78caf5049add9d
    byte_size: 14963
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/exportaciones_clasificacion_uniforme_comercio_internacional_cuci/datos.parquet
    sha256: 614627b72fdbbb8d6d9572f4e0a7adb5cc8b50cf20a419bded53dddafffbdd74
    byte_size: 11001
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/exportaciones_clasificacion_industrial_internacional_uniforme_ciiu_rev/datos.parquet
    sha256: 83ff4f7fe697530fbbd33d6432164572d869a56d163eb37c20a104e711248048
    byte_size: 9504
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/exportaciones_clasificacion_grandes_categorias_economicas/datos.parquet
    sha256: 6cefa0e9036f1fa45dbe938b8f27b09ee64c98f1990467aacc95955c84d655bf
    byte_size: 7788
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/exportacion_gas_natural/datos.parquet
    sha256: 4a7170ff2bfa1b8f539469b7db0c79050fa31115c2556b9266c3863dfdae7138
    byte_size: 11273
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/valor_exportacion_gas_natural_contrato/datos.parquet
    sha256: 2bf6b30f505d806d2cad479a953318464f1da216d1ac6c821cb41f05a407307f
    byte_size: 4592
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/volumen_exportacion_gas_natural_contrato__millones_pies_cubicos/datos.parquet
    sha256: 6976450916d954b373ea661446036f5047c19adb53ffaa5ce1621f322873f074
    byte_size: 4648
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/volumen_exportacion_gas_natural_contrato__millones_metros_cubicos_diarios/datos.parquet
    sha256: 30f96939f4bdfd5b7df7c56d5056a818eaac728cbacb3638e025f60081bd15f0
    byte_size: 4638
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/volumen_valor_exportaciones_minerales/datos.parquet
    sha256: ae7f96b72a549822240e9a295e92cc55cafc9229fad6ebfaf10714a95a6ba4ee
    byte_size: 16298
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/volumen_valor_exportacion_principales_minerales_paises_destino/datos.parquet
    sha256: 086ca439a5cf72d807b9221743081462602daaeb7686a889339904ebd99decbb
    byte_size: 49857
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/promedio_cotizaciones_minerales_mercado_internacional/datos.parquet
    sha256: ab305b14794c3240178f20eba49813f4d0abe320d41b01a266c064c9247e6450
    byte_size: 18344
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/exportacion_recursos_evaporiticos__toneladas_metricas/datos.parquet
    sha256: 48e5c0ceb3b916603b478b28e6f07c7e707a159bc71ca05eda5242fa8be3173f
    byte_size: 2933
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/exportacion_recursos_evaporiticos__millones_bs/datos.parquet
    sha256: 529a84ac16cf9335e66c589b7aec6170886541516c17a491f05d0c2e4d08e0a0
    byte_size: 3131
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/balanza_cambiaria/anual.parquet
    sha256: da1cfb4cb0953248a46e712ce508125781bca3a5f96a7c4e98e5b6208e2ca1da
    byte_size: 4928
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/balanza_cambiaria/mensual.parquet
    sha256: 65053d2b6c70955c6abd9362a1f412276705bf152da87e551812a0820922ab7c
    byte_size: 41460
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/reservas_internacionales_banco_central_bolivia/reservas_1980_1999.parquet
    sha256: c5b83e44ac89b31021930296960ba6e1e6d1413e20dc67b41206d3f68f218d7a
    byte_size: 3590
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/reservas_internacionales_banco_central_bolivia/reservas_2000_2019.parquet
    sha256: 87fde3d6c1243bc586b2cc6560bb8197564fe3efe448ffdadaa6bfaa11ccb163
    byte_size: 3788
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/reservas_internacionales_banco_central_bolivia/reservas_2020.parquet
    sha256: f60e2aa4eecc85589a28344fc2c44aea205d66aa1ca469377bfdecc079ecf83d
    byte_size: 2238
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indicadores_bolsin_banco_central_bolivia/datos.parquet
    sha256: 172eda9ee47fbe570ec325213df93dd1b4f5db6b541d9cde0e6500fa393dc1f0
    byte_size: 16934
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_acreedor__millones_usd__1996_2025/deuda.parquet
    sha256: b7fca4b2a3ac8d47356fcec370d2219b8e9ea901d561e2ae275bb5147b33a430
    byte_size: 14008
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_deudor__millones_usd__2000_2025/deuda.parquet
    sha256: f1212cac7901a08654aabf3a721a620cce928d45bc41b9ec1b071d55c3d26ee4
    byte_size: 8183
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/origen_alivio_ejecutado_hipc_i_hipc_ii_mas_alla_mdri/alivio.parquet
    sha256: 6d38ae76e533d54753bc226129ed6d1d1fdae59d1037c90c635ae256c2604a50
    byte_size: 7875
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/asignacion_recursos_hipc_ii_departamento/hipc_ii.parquet
    sha256: 3d3e0d1e3f00412f66d0f8b15fe3e514284f8e8c96861fe966154baee810326f
    byte_size: 7018
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_acreedor__millones_usd__2021_2025/deuda.parquet
    sha256: 290562fd5ef186c2ccc5f01b68a03a8a0c78931e985ffedafb42a5700c0490de
    byte_size: 4250
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/deuda_publica_externa_mediano_largo_plazo_deudor__millones_usd__2021_2025/deuda.parquet
    sha256: c1262103451f2b8bc83c6cfc7d2549912908a7aae5c7bcbb11354d57723b9202
    byte_size: 3701
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/balanza_pagos__millones_usd/mbp5.parquet
    sha256: 76c45ab87c2928699d02e6fdec83edb3b7bb24b902faf588b611a90b6f81eb38
    byte_size: 5986
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/balanza_pagos__millones_usd/mbp6.parquet
    sha256: bf07f7d81557fb0d7a18a4b01c2d046a3a24c6b3102864c0bb53ddaf40dd216d
    byte_size: 4681
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/balanza_pagos__pct_pib/mbp5.parquet
    sha256: 0705ae6702db153ba918ba281158f1b2496e1d0a0181df86603edf8c4bb49ca4
    byte_size: 3602
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/balanza_pagos__pct_pib/mbp6.parquet
    sha256: bf7c78ea42496e7fecf32d288a48158ae95c399fad3abdf68628bf40cdf6670d
    byte_size: 3335
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/resumen_indicadores_comercio_exterior/datos.parquet
    sha256: 08efe775507eab7360dcf96bf87ae6a94812e0b3ec0446ca64becda12bb100fb
    byte_size: 18532
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indices_valor_volumen_precios_exportaciones_productos_tradicionales_no__base_2006/datos.parquet
    sha256: 97454752fc16bfbba45f99da1a0f793acc28a3c59bd54851f90b627f329808ae
    byte_size: 6930
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indices_valor_volumen_precios_importaciones_clasificacion_uso_o__base_2006/datos.parquet
    sha256: 495e75c336b957d175ab8dc714890cc097f57fbb141b50e12cab4f9c5ff0be2a
    byte_size: 5569
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indices_valor_volumen_precios_exportaciones_productos_tradicionales_no__base_2012/datos.parquet
    sha256: c673377e822dd4aa9cf256207462bbd835a95252a01d39276182c34e60586c74
    byte_size: 12256
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indices_valor_volumen_precios_importaciones_clasificacion_uso_o__base_2012/datos.parquet
    sha256: cb7abaa7cc29a75141aca3dcf9f1174451d3cb9e2c7ad04311b103dbb6b01612
    byte_size: 9104
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indices_valor_volumen_precios_exportaciones_productos_tradicionales_no__base_2016/datos.parquet
    sha256: 7fcebd0e4ef29c9197928957fd70a83d58a20ceeecc1f02a13e529a71d620fff
    byte_size: 5888
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/externo/indices_valor_volumen_precios_importaciones_clasificacion_uso_o__base_2016/datos.parquet
    sha256: 594bb7b12167ede75e66c83158ca0115aef850959552bd0dd5d1389862650435
    byte_size: 4816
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
    ref: https://github.com/andres-chirinos/bo-comex/datasets/exportaciones
  - predicate: skos:relatedMatch
    ref: https://github.com/andres-chirinos/bo-comex/datasets/importaciones
  - predicate: skos:relatedMatch
    ref: https://datos.bo/bundles/bcb-data/datasets/estadisticas_semanales_bcb
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '1957-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1M
---

# Sector Externo (`macroeconomico/externo`)

Agrupa **45 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **35** cuadros jerárquicos estándar y **10** cuadros con modelo contable, con **156,351 filas** en **50 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [macroeconomico_externo.datapackage.yaml](macroeconomico_externo.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Macroeconómica](../concepts/area_macroeconomico.md)

## Cuadros incluidos (45)

- `c01020101` — Cotización mensual oficial y paralela del dólar norteamericano (estándar, 3,610 filas, nacional)
- `c01020102` — Cotización a fin de mes del dólar norteamericano (estándar, 1,590 filas, nacional)
- `c01020103` — Cotización oficial de monedas - promedio anual (estándar, 898 filas, nacional)
- `c01020104` — Tipos de cambio oficiales a fin de periodo (estándar, 888 filas, nacional)
- `c01020105` — Tipos de cambio oficiales promedio (estándar, 896 filas, nacional)
- `c01020106` — Tipo de cambio del dólar por d.e.g. y e.c.u./euro (estándar, 1,872 filas, nacional)
- `c01020107` — Índices de tipo de cambio real bilateral con los principales socios comerciales de Bolivia (estándar, 20,226 filas, nacional)
- `c01020108` — Índices de tipo de cambio real multilateral y regionalizado con los principales socios comerciales de Bolivia (estándar, 3,818 filas, nacional)
- `c01020109` — Índices de tipo de cambio real bilateral y multilateral con los principales socios comerciales de Bolivia [base_agosto_2003] (estándar, 11,322 filas, nacional)
- `c01020110` — Índices de tipo de cambio real bilateral y multilateral con los principales socios comerciales de Bolivia [base_2022] (estándar, 6,006 filas, nacional)
- `c01020201` — Composición de las exportaciones según productos tradicionales y no tradicionales (estándar, 1,426 filas, nacional)
- `c01020202` — Composición de las importaciones según uso o destino económico (estándar, 450 filas, nacional)
- `c01020203` — Resumen de las exportaciones por países (estándar, 751 filas, país)
- `c01020204` — Resumen de las importaciones por países (estándar, 1,242 filas, país)
- `c01020205` — Comercio de Bolivia por regiones económicas (estándar, 2,597 filas, nacional)
- `c01020206` — Exportaciones según la clasificación uniforme de comercio internacional (cuci) (estándar, 2,273 filas, nacional)
- `c01020207` — Exportaciones según la clasificación industrial internacional uniforme (CIIU rev. 3) (estándar, 1,742 filas, nacional)
- `c01020208` — Exportaciones según clasificación de grandes categorías económicas (estándar, 1,176 filas, nacional)
- `c01020209` — Exportación de gas natural (estándar, 2,028 filas, nacional)
- `c01020210` — Valor de exportación de gas natural por contrato (estándar, 342 filas, nacional)
- `c01020211` — Volumen de exportación de gas natural por contrato [millones_pies_cubicos] (estándar, 350 filas, nacional)
- `c01020212` — Volumen de exportación de gas natural por contrato [millones_metros_cubicos_diarios] (estándar, 359 filas, nacional)
- `c01020213` — Volumen y valor de exportaciones de minerales (estándar, 2,753 filas, nacional)
- `c01020214` — Volumen y valor de la exportación de los principales minerales por países de destino (estándar, 14,161 filas, país)
- `c01020215` — Promedio de cotizaciones de minerales en el mercado internacional (estándar, 5,672 filas, nacional)
- `c01020216` — Exportación de recursos evaporíticos [toneladas_metricas] (estándar, 468 filas, nacional)
- `c01020217` — Exportación de recursos evaporíticos [millones_bs] (estándar, 585 filas, nacional)
- `c01020301` — Balanza cambiaria (modelo, 24,330 filas, nacional)
- `c01020302` — Reservas internacionales del banco central de Bolivia (modelo, 1,574 filas, nacional)
- `c01020303` — Indicadores del bolsín del banco central de Bolivia (estándar, 5,092 filas, nacional)
- `c01020401` — Deuda pública externa de mediano y largo plazo según acreedor [millones_usd__1996_2025] (modelo, 7,310 filas, nacional)
- `c01020402` — Deuda pública externa de mediano y largo plazo según deudor [millones_usd__2000_2025] (modelo, 3,600 filas, nacional)
- `c01020403` — Origen del alivio ejecutado HIPC i, HIPC ii, más allá y MDRI (modelo, 7,304 filas, nacional)
- `c01020404` — Asignación de recursos HIPC ii según departamento (modelo, 1,820 filas, departamento)
- `c01020405` — Deuda pública externa de mediano y largo plazo según acreedor [millones_usd__2021_2025] (modelo, 690 filas, nacional)
- `c01020406` — Deuda pública externa de mediano y largo plazo según deudor [millones_usd__2021_2025] (modelo, 768 filas, nacional)
- `c01020501` — Balanza de pagos [millones_usd] (modelo, 1,550 filas, nacional)
- `c01020502` — Balanza de pagos [pct_pib] (modelo, 1,559 filas, nacional)
- `c01020601` — Resumen de indicadores de comercio exterior (estándar, 3,318 filas, nacional)
- `c01020602` — Índices de valor, volumen y precios de las exportaciones, según productos tradicionales y no tradicionales [base_2006] (estándar, 1,092 filas, nacional)
- `c01020603` — Índices de valor, volumen y precios de las importaciones, según clasificación de uso o destino económico (cuode) [base_2006] (estándar, 630 filas, nacional)
- `c01020604` — Índices de valor, volumen y precios de las exportaciones, según productos tradicionales y no tradicionales [base_2012] (estándar, 3,198 filas, nacional)
- `c01020605` — Índices de valor, volumen y precios de las importaciones, según clasificación de uso o destino económico (cuode) [base_2012] (estándar, 1,845 filas, nacional)
- `c01020606` — Índices de valor, volumen y precios de las exportaciones, según productos tradicionales y no tradicionales [base_2016] (estándar, 720 filas, nacional)
- `c01020607` — Índices de valor, volumen y precios de las importaciones, según clasificación de uso o destino económico (cuode) [base_2016] (estándar, 450 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
