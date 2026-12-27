---
type: Dataset
title: Precios e Inflación (macroeconomico)
description: 'Conjunto de 67 cuadros UDAPE de la subárea precios (macroeconomico): 67 estándar y 0 con modelo contable,
  sumando 103,717 filas en 67 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- macroeconomico
- precios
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
  - path: /datasets/macroeconomico_precios.datapackage.yaml
    sha256: 5296683ed7a291ae0da8e3dcd95829936273daf17ac6dc4a675d5bcf829fbfb2
    byte_size: 84080
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/ipc_mensual__base_1991/datos.parquet
    sha256: 30e5e7791c80ab081299e5df531a52b87a0eb722ad63ff761089bd5a2e1aec08
    byte_size: 4590
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_general_mensual__pct__1980_2008/datos.parquet
    sha256: 86f49bba3ba854b36b757245a0af3781128be61b2c0391e2303fef2b5a1012d6
    byte_size: 3119
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_general_acumulada_ano__pct__1980_2008/datos.parquet
    sha256: 94e4111bb13fe5f144e7e0a485fc46db0d838d262c99556bb20ca3f272d83f03
    byte_size: 2991
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_general_doce_meses__pct__1981_2008/datos.parquet
    sha256: c8d4a67035cb096a2bbd250cdafde2bee5600b6ad9a6543941cb514449f1033f
    byte_size: 2967
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/ipc_mensual_nivel_nacional_general_capitulo/datos.parquet
    sha256: 1b420c4d930738e6a57b09c7525dbdbe413243ace9c98cdd8b6978528f4a4c83
    byte_size: 14661
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_mensual_general_capitulo_nivel_nacional/datos.parquet
    sha256: d10332899c600a9e88795372d4d35fe023aa4249dfce4ed447871f8a749958cd
    byte_size: 7281
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_acumulada_general_capitulo_nivel_nacional/datos.parquet
    sha256: a2f6362f4ee37e119ee540dc1fcf529a1990c6fd5cfd3b64da1127642e02587b
    byte_size: 9146
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_doce_meses_general_capitulo_nivel_nacional/datos.parquet
    sha256: cbfbcbe759969a44d705b59315dae520cc5f2e4b215b154a663be69e416af497
    byte_size: 10471
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/paz_ipc_capitulos/datos.parquet
    sha256: 2917fbe1392376c6c1529e113176b9a3c0454d2761b5d50c9910004a31472704
    byte_size: 10186
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/paz_inflacion_mensual_general_capitulos/datos.parquet
    sha256: 570e9362557de68a173fca34c503f4413f74833ecd0f14dc24ce2d3e5e1c89b4
    byte_size: 5879
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/alto_ipc_capitulos/datos.parquet
    sha256: de64f3f39901ccf7610b64a55f54524f9b973c16b1518268a174fe864223e9b7
    byte_size: 10217
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/alto_inflacion_mensual_general_capitulos/datos.parquet
    sha256: 6f14c91de3f8467fb7b98e4fcf4af233608dbbe5b5db7040f7ab3fc277c97814
    byte_size: 5971
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/cochabamba_ipc_capitulos/datos.parquet
    sha256: 885a8694d59be1d752f006008074197400a29ee9b3377816e8ecceb2fd6247d6
    byte_size: 11000
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/cochabamba_inflacion_mensual_general_capitulos/datos.parquet
    sha256: 28b403360939507fbf3662c120776ed1b7ffbd9ef8b628fa444fd30000fcb680
    byte_size: 6095
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/santa_cruz_ipc_capitulos/datos.parquet
    sha256: d2e0ae4da7dc2fbe2e97242522295ac2002e4a08cac42f3bde98da620633ba60
    byte_size: 10420
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/santa_cruz_inflacion_mensual_general_capitulos/datos.parquet
    sha256: a72d102f0b7b56849274f7b989442a6f67495a9c87a109c43d5206f71ae1c603
    byte_size: 5873
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/ipc_mensual__base_2007/datos.parquet
    sha256: 6cf7a942eaabd20b296af126daaf829bc1f8adf63f589139b7f875408a4326a7
    byte_size: 5197
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_general_mensual__pct__1980_2017/datos.parquet
    sha256: 15a2149ae5916096fd9d5360c8c0d71de187f101469cd108ea39e37036258c8c
    byte_size: 3714
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_general_acumulada_ano__pct__1980_2017/datos.parquet
    sha256: 57cc19d2de6f97b345f15e4c83a9aa7164adac5267796909ecb4dcec77f03166
    byte_size: 3142
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_general_doce_meses__pct__1981_2017/datos.parquet
    sha256: aba3380fe3c5e33e1227357667ce0f95ad0c4b43dea37139252c159674927a57
    byte_size: 3155
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/ipc_mensual_nivel_nacional_general_division__base_2007/datos.parquet
    sha256: 65083a2c80d2ab4bec5e74e830987b6f6d24895d126cd567a1158c791cff2770
    byte_size: 10572
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_mensual_general_division_nivel_nacional__pct__2008_2017/datos.parquet
    sha256: 942ca9f58ef6d09da16012c5054f0e49b7603c60d1303af695347d83379a2597
    byte_size: 6288
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/sucre_ipc_division__base_2007/datos.parquet
    sha256: 251b8cfd9352add8aa018f9dbcfe23b0b11aa9089db0a2e9e44c92f54f1c18b2
    byte_size: 9134
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/sucre_inflacion_mensual_general_division__pct__2008_2017/datos.parquet
    sha256: 2f2da4593611306c62e91d0b51d2434eb129b6d5b90a722ce71c1e554737b21a
    byte_size: 5589
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/paz_ipc_division/datos.parquet
    sha256: a2af062dd906aab779f2f1ff749aa561dc248466df4e606ab98aa62fb97b2a29
    byte_size: 9281
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/paz_inflacion_mensual_general_division/datos.parquet
    sha256: 839a9467a3fe75265ca2b28e76cac2822417b763c70ac6161f791d0eecadcb0f
    byte_size: 5425
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/cochabamba_ipc_division/datos.parquet
    sha256: bec695bbfb81adaf74ca9aeda308de1e4df57e59cdb8a30aecf90c21ab6471d5
    byte_size: 9180
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/cochabamba_inflacion_mensual_general_division/datos.parquet
    sha256: 35fe1c34a18b626c83791a61d4c058e9da862284d3832a2477ab4bae53baf3eb
    byte_size: 5531
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/oruro_ipc_division__base_2007/datos.parquet
    sha256: ea9652534db318e430d24359539fa541030a3b6f340216b905a343fe25f83994
    byte_size: 9075
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/oruro_inflacion_mensual_general_division__pct__2008_2017/datos.parquet
    sha256: 24aa2cc7cc3501ed21b325c0aa1b01b968296e417028f9cbef3a354257e29f69
    byte_size: 5537
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/potosi_ipc_division__base_2007/datos.parquet
    sha256: c41452d3dc3eaae67bc97ef08171b0918140822221d1c16bfe0ad5c69bad9082
    byte_size: 8989
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/potosi_inflacion_mensual_general_division__pct__2008_2017/datos.parquet
    sha256: fb45fcb68ecdd09b0c0a191ecc94aaa77de98c9af7b28d4f8e16e6a4ab530cd4
    byte_size: 5556
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/tarija_ipc_division__base_2007/datos.parquet
    sha256: 7f30131befc752189929fe7660c2414931526631b7ef0eb1680c65369ed68e23
    byte_size: 9154
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/tarija_inflacion_mensual_general_division__pct__2008_2017/datos.parquet
    sha256: cc7411af9525e4737fdf08697317a52c3c5ca0076ef3155f42e15113ebf86dbd
    byte_size: 5675
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/santa_cruz_ipc_division/datos.parquet
    sha256: 938e9a91863544cc3a8303588b873111ccd5b6b20ec78b5bb9018a9a7ba34a87
    byte_size: 9295
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/santa_cruz_inflacion_mensual_general_division/datos.parquet
    sha256: 645cccbec8bd1bbf898861de1257ccbbd8be875d10af3212a543d0a9a1240c56
    byte_size: 5442
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/trinidad_ipc_division__base_2007/datos.parquet
    sha256: 0b9784200fa01bb7c344c0ac84f277f806c0fcef7bb2e8a468c5a7f97d5dd809
    byte_size: 8723
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/trinidad_inflacion_mensual_general_division__pct__2008_2017/datos.parquet
    sha256: f386e734554c46d516da6aea9b55293dbd0ed7478e29780fc649b988118a500a
    byte_size: 5487
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/cobija_ipc_division__base_2007/datos.parquet
    sha256: 8ba4c233dc19c0f5e6df60a986f9adfcabb3cb4315436b6c35107a3bed475cc7
    byte_size: 8596
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/cobija_inflacion_mensual_general_division__pct__2008_2017/datos.parquet
    sha256: 9386280527c7b41a6f02192df9edc4ab51c3a987d6f53551e2cb14333f4bde47
    byte_size: 5599
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/ipc_mensual__base_2016/datos.parquet
    sha256: 640ada479c88bd48c88ead0efd94e44653ae2f141d81d0265f2bd895c54040d0
    byte_size: 5978
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_general_mensual__pct__1980_2025/datos.parquet
    sha256: 664050509c09bea5c1bbc6aef417aff04faefa0c60ed9e680322129f021c7932
    byte_size: 3377
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_general_acumulada_ano__pct__1980_2025/datos.parquet
    sha256: 6401bb103cf143558f7cf4f3b171a8656fa5c9bd7c451d4be45f44f3bb0ad7a2
    byte_size: 3417
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_general_doce_meses__pct__1980_2025/datos.parquet
    sha256: d77770bde854345acdc6d98b3dff38a8fb599c3f6599ad08caecfe37be9082e6
    byte_size: 3545
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/ipc_mensual_nivel_nacional_general_division__base_2016/datos.parquet
    sha256: ffeb9646bd1ce242854d9c66d2e1cb7c6b9d24226ea06ba0c1aa426fcd9d904a
    byte_size: 8571
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/inflacion_mensual_general_division_nivel_nacional__pct__2018_2025/datos.parquet
    sha256: c6e2102de166676cad5e2aa18acdecef0ea5e8cf50267609e3c6bfa16a866424
    byte_size: 5841
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/sucre_ipc_division__base_2016/datos.parquet
    sha256: 5d07ba49bb37d3f267a845b307bc220db846d354118d79bcc09ded60127b99ca
    byte_size: 7118
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/sucre_inflacion_mensual_general_division__pct__2018_2025/datos.parquet
    sha256: dcc7b368474648c24921d2f28631117163c3241e50e8e21c64e28f249a769c3f
    byte_size: 4464
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/conurbacion_paz_ipc_division/datos.parquet
    sha256: ed37ac00204d4bcfd66fc817afc809383c773efcf7923a7d41c6c4f958ff5968
    byte_size: 7244
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/conurbacion_paz_inflacion_mensual_general_division/datos.parquet
    sha256: b45adfe004ab7cba1ef46f7e1874d4a52307a0f1f3a84e688330ccf3ad76a5d9
    byte_size: 4545
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/region_metropolitana_kanata_1_ipc_division/datos.parquet
    sha256: bf5dc280ef63e2d88cc7a104864a6511f1c1fa8bd0bbeb3fbac80c11bb2c0e9b
    byte_size: 7268
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/region_metropolitana_kanata_1_inflacion_mensual_general_division/datos.parquet
    sha256: dd6c719db9191be6da51f468a05f7f61b6e071cfc3ee6a2768868379158cd762
    byte_size: 4247
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/oruro_ipc_division__base_2016/datos.parquet
    sha256: 90766212f17611748f079a5a3e3af5106a60aae1f48d3f0c1bcb5711f19697c9
    byte_size: 6987
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/oruro_inflacion_mensual_general_division__pct__2018_2025/datos.parquet
    sha256: 2723fb41bbf5611e5e0e054e8120ed0cc65f61e474285eafb3372c8066384174
    byte_size: 4463
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/potosi_ipc_division__base_2016/datos.parquet
    sha256: e1cb029c4aecdcfaee9e42d85a3f7749564a05d5215b9f6bd19398f583597d43
    byte_size: 7075
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/potosi_inflacion_mensual_general_division__pct__2018_2025/datos.parquet
    sha256: 6372ef2487ecabb9a1d8e775184f5c3947ef4bbbf38e08bd9311d71cdca6a108
    byte_size: 4564
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/tarija_ipc_division__base_2016/datos.parquet
    sha256: c8a71723f2e609dbb869547aa87cf01e592503ab94226fa99d2755c223aa05ce
    byte_size: 6951
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/tarija_inflacion_mensual_general_division__pct__2018_2025/datos.parquet
    sha256: 8da4c4f1f59dec5ba713f33e4ef6ec8bc6f538bd0bbef2d298f2f919a7837802
    byte_size: 4532
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/conurbacion_santa_cruz_ipc_division/datos.parquet
    sha256: 160b9f15a14ff8e5da560c1d51380cbe4917c4fc7c9c5ed7a63cacdb7a8c8453
    byte_size: 7410
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/conurbacion_santa_cruz_inflacion_mensual_general_division/datos.parquet
    sha256: d5b97c436adf94bf546685d61671da4d15d53d660b943c513a38468014a5b088
    byte_size: 4625
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/trinidad_ipc_division__base_2016/datos.parquet
    sha256: ff8e83825988d2404c5b03b2b8db36db21f1641f81faff1b3ea33a2fea92cee8
    byte_size: 7023
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/trinidad_inflacion_mensual_general_division__pct__2018_2025/datos.parquet
    sha256: e76f4f042dd1b4b85e000ce56e21df0b80778d14c7c514a979977f1a7d159947
    byte_size: 4580
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/cobija_ipc_division__base_2016/datos.parquet
    sha256: 831c6f5175b88dfe7953a6475752a41f99193f145f1caaac054b42a57e904d55
    byte_size: 7102
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/cobija_inflacion_mensual_general_division__pct__2018_2025/datos.parquet
    sha256: 559d5ad7e54c3b0755f695bab728cf14407d650c1945b208f65c8ea568650a92
    byte_size: 4674
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/ipc_principales_socios_comerciales_bolivia/datos.parquet
    sha256: b39b25785c64cdef69bddb11360585e12656303c3c45e20420c052d6a05cc410
    byte_size: 23785
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/variacion_doce_meses_ipc_principales_socios_comerciales_bolivia/datos.parquet
    sha256: 6c47243ec264ad0b3e84ec90600016c5630be1a556d1602fd0a9a6d42ab9f7c9
    byte_size: 15376
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/precios/variacion_mensual_ipc_principales_socios_comerciales_bolivia/datos.parquet
    sha256: 8eed023cbf81625f5632b87fa27ed9b23445cfec3574171553514e968531b199
    byte_size: 10032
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

# Precios e Inflación (`macroeconomico/precios`)

Agrupa **67 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **67** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **103,717 filas** en **67 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [macroeconomico_precios.datapackage.yaml](macroeconomico_precios.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Macroeconómica](../concepts/area_macroeconomico.md)

## Cuadros incluidos (67)

- `c01050101` — Índice de precios al consumidor mensual [base_1991] (estándar, 368 filas, nacional)
- `c01050102` — Inflación general mensual [pct__1980_2008] (estándar, 367 filas, nacional)
- `c01050103` — Inflación general acumulada por año [pct__1980_2008] (estándar, 339 filas, nacional)
- `c01050104` — Inflación general a doce meses [pct__1981_2008] (estándar, 327 filas, nacional)
- `c01050105` — Índice de precios al consumidor mensual a nivel nacional, general y por capítulo (estándar, 2,710 filas, nacional)
- `c01050106` — Inflación mensual general y por capítulo, a nivel nacional (estándar, 2,250 filas, nacional)
- `c01050107` — Inflación acumulada general y por capítulo, a nivel nacional (estándar, 2,250 filas, nacional)
- `c01050108` — Inflación a doce meses general y por capítulo, a nivel nacional (estándar, 2,250 filas, nacional)
- `c01050109` — La Paz: índice de precios al consumidor por capítulos (estándar, 1,840 filas, ciudad)
- `c01050110` — La Paz: inflación mensual general y por capítulos (estándar, 1,842 filas, ciudad)
- `c01050111` — El Alto: índice de precios al consumidor por capítulos (estándar, 1,843 filas, ciudad)
- `c01050112` — El Alto: inflación mensual general y por capítulos (estándar, 1,843 filas, ciudad)
- `c01050113` — Cochabamba: índice de precios al consumidor por capítulos (estándar, 1,853 filas, ciudad)
- `c01050114` — Cochabamba: inflación mensual general y por capítulos (estándar, 1,843 filas, ciudad)
- `c01050115` — Santa Cruz: índice de precios al consumidor por capítulos (estándar, 1,843 filas, ciudad)
- `c01050116` — Santa Cruz: inflación mensual general y por capítulos (estándar, 1,843 filas, ciudad)
- `c01050201` — Índice de precios al consumidor mensual [base_2007] (estándar, 494 filas, nacional)
- `c01050202` — Inflación general mensual [pct__1980_2017] (estándar, 507 filas, nacional)
- `c01050203` — Inflación general acumulada por año [pct__1980_2017] (estándar, 456 filas, nacional)
- `c01050204` — Inflación general a doce meses [pct__1981_2017] (estándar, 444 filas, nacional)
- `c01050205` — Índice de precios al consumidor mensual a nivel nacional, general y por división [base_2007] (estándar, 1,820 filas, nacional)
- `c01050206` — Inflación mensual general y por división, a nivel nacional [pct__2008_2017] (estándar, 1,677 filas, nacional)
- `c01050207` — Sucre: índice de precios al consumidor por división [base_2007] (estándar, 1,573 filas, ciudad)
- `c01050208` — Sucre: inflación mensual general y por división [pct__2008_2017] (estándar, 1,560 filas, ciudad)
- `c01050209` — La Paz: índice de precios al consumidor por división (estándar, 1,573 filas, ciudad)
- `c01050210` — La Paz: inflación mensual general y por división (estándar, 1,560 filas, ciudad)
- `c01050211` — Cochabamba: índice de precios al consumidor por división (estándar, 1,573 filas, ciudad)
- `c01050212` — Cochabamba: inflación mensual general y por división (estándar, 1,560 filas, ciudad)
- `c01050213` — Oruro: índice de precios al consumidor por división [base_2007] (estándar, 1,573 filas, ciudad)
- `c01050214` — Oruro: inflación mensual general y por división [pct__2008_2017] (estándar, 1,560 filas, ciudad)
- `c01050215` — Potosí: índice de precios al consumidor por división [base_2007] (estándar, 1,573 filas, ciudad)
- `c01050216` — Potosí: inflación mensual general y por división [pct__2008_2017] (estándar, 1,560 filas, ciudad)
- `c01050217` — Tarija: índice de precios al consumidor por división [base_2007] (estándar, 1,573 filas, ciudad)
- `c01050218` — Tarija: inflación mensual general y por división [pct__2008_2017] (estándar, 1,560 filas, ciudad)
- `c01050219` — Santa Cruz: índice de precios al consumidor por división (estándar, 1,573 filas, ciudad)
- `c01050220` — Santa Cruz: inflación mensual general y por división (estándar, 1,560 filas, ciudad)
- `c01050221` — Trinidad: índice de precios al consumidor por división [base_2007] (estándar, 1,573 filas, ciudad)
- `c01050222` — Trinidad: inflación mensual general y por división [pct__2008_2017] (estándar, 1,560 filas, ciudad)
- `c01050223` — Cobija: índice de precios al consumidor por división [base_2007] (estándar, 1,573 filas, ciudad)
- `c01050224` — Cobija: inflación mensual general y por división [pct__2008_2017] (estándar, 1,534 filas, ciudad)
- `c01050301` — Índice de precios al consumidor mensual [base_2016] (estándar, 598 filas, nacional)
- `c01050302` — Inflación general mensual [pct__1980_2025] (estándar, 598 filas, nacional)
- `c01050303` — Inflación general acumulada por año [pct__1980_2025] (estándar, 552 filas, nacional)
- `c01050304` — Inflación general a doce meses [pct__1980_2025] (estándar, 552 filas, nacional)
- `c01050305` — Índice de precios al consumidor mensual a nivel nacional, general y por división [base_2016] (estándar, 1,456 filas, nacional)
- `c01050306` — Inflación mensual general y por división, a nivel nacional [pct__2018_2025] (estándar, 1,352 filas, nacional)
- `c01050307` — Sucre: índice de precios al consumidor por división [base_2016] (estándar, 1,261 filas, ciudad)
- `c01050308` — Sucre: inflación mensual general y por división [pct__2018_2025] (estándar, 1,248 filas, ciudad)
- `c01050309` — Conurbación La Paz: índice de precios al consumidor por división (estándar, 1,261 filas, ciudad)
- `c01050310` — Conurbación La Paz: inflación mensual general y por división (estándar, 1,248 filas, ciudad)
- `c01050311` — Región metropolitana de kanata (1): índice de precios al consumidor por división (estándar, 1,261 filas, nacional)
- `c01050312` — Región metropolitana de kanata (1): inflación mensual general y por división (estándar, 1,248 filas, nacional)
- `c01050313` — Oruro: índice de precios al consumidor por división [base_2016] (estándar, 1,261 filas, ciudad)
- `c01050314` — Oruro: inflación mensual general y por división [pct__2018_2025] (estándar, 1,248 filas, ciudad)
- `c01050315` — Potosí: índice de precios al consumidor por división [base_2016] (estándar, 1,261 filas, ciudad)
- `c01050316` — Potosí: inflación mensual general y por división [pct__2018_2025] (estándar, 1,248 filas, ciudad)
- `c01050317` — Tarija: índice de precios al consumidor por división [base_2016] (estándar, 1,261 filas, ciudad)
- `c01050318` — Tarija: inflación mensual general y por división [pct__2018_2025] (estándar, 1,248 filas, ciudad)
- `c01050319` — Conurbación Santa Cruz: índice de precios al consumidor por división (estándar, 1,261 filas, ciudad)
- `c01050320` — Conurbación Santa Cruz: inflación mensual general y por división (estándar, 1,248 filas, ciudad)
- `c01050321` — Trinidad: índice de precios al consumidor por división [base_2016] (estándar, 1,261 filas, ciudad)
- `c01050322` — Trinidad: inflación mensual general y por división [pct__2018_2025] (estándar, 1,248 filas, ciudad)
- `c01050323` — Cobija: índice de precios al consumidor por división [base_2016] (estándar, 1,261 filas, ciudad)
- `c01050324` — Cobija: inflación mensual general y por división [pct__2018_2025] (estándar, 1,248 filas, ciudad)
- `c01050401` — Índices de precios al consumidor de los principales socios comerciales de Bolivia (estándar, 5,616 filas, nacional)
- `c01050402` — Variación a doce meses de los índices de precios al consumidor de los principales socios comerciales de Bolivia (estándar, 5,616 filas, nacional)
- `c01050403` — Variación mensual de los índices de precios al consumidor de los principales socios comerciales de Bolivia (estándar, 5,616 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
