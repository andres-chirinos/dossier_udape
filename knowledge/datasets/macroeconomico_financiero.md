---
type: Dataset
title: Sistema Financiero (macroeconomico)
description: 'Conjunto de 73 cuadros UDAPE de la subárea financiero (macroeconomico): 56 estándar y 17 con modelo
  contable, sumando 186,193 filas en 113 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- macroeconomico
- financiero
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
  - path: /datasets/macroeconomico_financiero.datapackage.yaml
    sha256: 46c49334293a8f9e57c6e4cdeba7d77324ad4f823c01f8c230b61652cbeffb6b
    byte_size: 136051
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/sistema_intermediacion_financiera_cartera/datos.parquet
    sha256: 885c3af761ae0a689f24d36bb539a0c0f4c4b37ecb8b46036bf4a922f9d1ea67
    byte_size: 8255
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/sistema_intermediacion_financiera_depositos/datos.parquet
    sha256: 83835f9f6c29ec656358c8e244cd99ca0dcad2c00c2a94dca601d99bf3876787
    byte_size: 8180
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_bancarios/situacion_patrimonial.parquet
    sha256: 8febc0c1edd44357f8e294ab88e80a57c21bc9f59d765b4f54b21c1823119e7d
    byte_size: 6649
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_bancarios/fuera_de_balance.parquet
    sha256: 0b81cd743692916c8aaa8781c0cbc37f142a426fb567b29ac7a808c87cede2c4
    byte_size: 2346
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_bancarios/estado_resultados.parquet
    sha256: cf15d2e206f217e3878b2a06742f706bc9b88f084c1c55ee1cf947590d1aefe2
    byte_size: 4089
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_1998_1999.parquet
    sha256: 74a0cd491e5a69240e02cbde92d6c835ba2e5ecaf723d3a7f52fd13d3a7a7e2a
    byte_size: 7445
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_1998_1999.parquet
    sha256: 2cf39ed462b14cd6575fbdfe9a6a6584c7948841259542312916c8f40fd54090
    byte_size: 2708
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_1998_1999.parquet
    sha256: 6bd3c0e558132f4addf71098ccb570eddaa38a07ff91b4a79e3c4761dc90ba80
    byte_size: 5155
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2000_2000.parquet
    sha256: 73b64972f6a365f63542c4b81b1afcaaeeee508d0268cee7705d26ab1e2b982a
    byte_size: 4341
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2000_2000.parquet
    sha256: 6e380ff5b3a224ee9a9c05ea431ba8badd6b0f1dc538d3bfcff19fbd3dea73cf
    byte_size: 2140
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2000_2000.parquet
    sha256: 90b4100c07a07ff36f1ec793f4f1a62a2651bdce6683e6429b12ed815422bdc7
    byte_size: 3053
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2001_2003.parquet
    sha256: ab8cf42d22a047e898884aba2eb804df16d1014e8607e1967e1378dfec2a3187
    byte_size: 8973
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2001_2003.parquet
    sha256: dc4cd6e7d12046eb42f2bb2d088dcb24b40468b85985fd9745a9adf7aa05b8de
    byte_size: 2773
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2001_2003.parquet
    sha256: e001d850ddacc6463705972d7f7904a3a91f1628c21c2f8b070588934f9e6963
    byte_size: 5036
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2004_2007.parquet
    sha256: bcc6e36aca79f474d84a48beb20ae444bf4c30d22c4dae947f1155e042eb3363
    byte_size: 11094
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2004_2007.parquet
    sha256: 1eb18e0a0db05ad3740528b291fa22365c323e398f1c900adaa3a083c6ad6bc0
    byte_size: 3032
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2004_2007.parquet
    sha256: 56cae55c0fd41e1131ac012a5937c7cb2f4409a067f6fa73419fed558173f6bf
    byte_size: 6034
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/situacion_patrimonial_2008.parquet
    sha256: ee12498fa345a6d4edeb2b7025cc94d5e09726a82a35069f6d6ed606a61cbb90
    byte_size: 16420
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/fuera_de_balance_2008.parquet
    sha256: 1f93a1be69d8a3e80a1881e2571e2701e33cf3e30dbd3d6ca6f493e33db3dc06
    byte_size: 3700
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/estados_financieros_banco/estado_resultados_2008.parquet
    sha256: 160bfaaecdfc9409702f9b5ebb102312d159aae850670c2f20d3baa53fe7357d
    byte_size: 8592
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/indicadores_financieros_bancarios/datos.parquet
    sha256: 9661e662f0a3536d187c1f92af78714a653f0b1994c477ff72c63513963e05b8
    byte_size: 13960
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/indicadores_financieros_banco/datos.parquet
    sha256: a394f37ca72f9abfeecf99fefcc037bc341d4e3ef4453dceea4ee1536d986fb6
    byte_size: 52525
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cartera_sistema_bancario/datos.parquet
    sha256: c7b5a71111a1f971688ad596cb5921f619a06f085af5c1731f94349455086283
    byte_size: 4704
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/obligaciones_sistema_bancario/datos.parquet
    sha256: 26e2a4f98c9fb00eca8e2f630d38e0a256176b706ab97af6c27e10ff00094150
    byte_size: 5442
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_multiples_estados_financieros/situacion_patrimonial.parquet
    sha256: 582d955a3acb60423b9ec561b944f174ac410f56f3c5a415ef39efbde0a57c11
    byte_size: 5033
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_multiples_estados_financieros/fuera_de_balance.parquet
    sha256: 699bfb58054dacf16f57f4224035337eba5bdfcd22d15223bf1e2986a6c6a07e
    byte_size: 2674
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_multiples_estados_financieros/estado_resultados.parquet
    sha256: 14acebee9cd337eac5c405c8084308b08ee14add019d8a79eeb860589f678b3b
    byte_size: 3101
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_multiples_indicadores_financieros/datos.parquet
    sha256: a1dc314e115ed820ffea3e2750f086c3c0898489da3b06f9c0872ac3f48f8083
    byte_size: 10149
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_multiples_estados_financieros_banco/situacion_patrimonial.parquet
    sha256: 3bc26c0382e7242269aafc0f3d2836ba5bf9c7f690305a2c58f1736e652f4ac1
    byte_size: 37231
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_multiples_estados_financieros_banco/fuera_de_balance.parquet
    sha256: f27c682491c8a3764974263d1963270f3d39573fc3955ef32ee3470a4fee0872
    byte_size: 11817
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_multiples_estados_financieros_banco/estado_resultados.parquet
    sha256: 18998d72b5586eb7965ced82b5455135f15b14011063ae2ccccce01b3ef5ddf4
    byte_size: 19442
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_multiples_indicadores_financieros_banco/datos.parquet
    sha256: bd5509756b4993e31d5b1d31ff703cbf812040a7757890e24e7ae8448a093a38
    byte_size: 47741
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_pyme_estados_financieros/situacion_patrimonial.parquet
    sha256: 718a5ff29444f7894f55bcc58f1efe722a28831408503ae11c437c91c84eade1
    byte_size: 3822
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_pyme_estados_financieros/fuera_de_balance.parquet
    sha256: fccf1412668a67d6c704af02aedbb7a6627f75a4e21685aa1d8f8e05c23aa1b1
    byte_size: 1744
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_pyme_estados_financieros/estado_resultados.parquet
    sha256: f6b21de6cde8310f6bdf54c6c1df678ccc7272bb144d4702543d31218c6a05b0
    byte_size: 3000
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancos_pyme_indicadores_financieros/datos.parquet
    sha256: aaf8db86c8db0f64ded470e15843e9ec4d889ee925ebf18c4722d852728cfda5
    byte_size: 10253
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/fondos_financieros_privados_estados_financieros/situacion_patrimonial.parquet
    sha256: 46c6dd76de8df5693756a4d7f5d724b4c4a8a791ec9415ed0e6dc8ea577e55e9
    byte_size: 5201
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/fondos_financieros_privados_estados_financieros/fuera_de_balance.parquet
    sha256: f8c04d88e9ec59072e1389e35fa32a48589be4183420b131318b7395500a5df8
    byte_size: 1851
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/fondos_financieros_privados_estados_financieros/estado_resultados.parquet
    sha256: cbb581ef9dfb9ee7b8e34d5b0af25a6d6a43a368773bff86d515a72e9170cbb6
    byte_size: 3358
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_usd/situacion_patrimonial.parquet
    sha256: 49f29a15187828596353706ba87c92e8113f12460a0da74c9937ace776a5d907
    byte_size: 5608
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_usd/fuera_de_balance.parquet
    sha256: 3f67bb20d7d11a8b010e7fca0d93804e2b0e0f85ec18382a4bae5a117ee28525
    byte_size: 1911
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_usd/estado_resultados.parquet
    sha256: cc4a886092ed3d50fa3d5a34168ae651d5f2b07cc373c851129ab7877244a880
    byte_size: 3539
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__miles_usd/situacion_patrimonial.parquet
    sha256: 5eb086a58fbef0be8baf54eb61d8f8c4cf1f8271d7036d2a41017fbb931c73cc
    byte_size: 5287
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__miles_usd/fuera_de_balance.parquet
    sha256: 849440cf4845c5784a387cc1b836f39cbd672532ced8fb4e74aa911d243a775b
    byte_size: 1646
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__miles_usd/estado_resultados.parquet
    sha256: 45273ff4d044cbe42cf7fe83182f0c48b40f59648e1e5bb1f49012e2cfec8455
    byte_size: 3521
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/indicadores_financieros_fondos_financieros_privados/datos.parquet
    sha256: 7f4a67c8e5a1f7674594ace19d50e1d19b0749e81b5ddf2d377cf9f9faebd827
    byte_size: 12376
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/indicadores_financieros_mutuales_ahorro_prestamo__numero_dias_pct/datos.parquet
    sha256: 70394df0cb5373a7cc9334800534e63bc822c9c28af032c9e622f5a1769e91c9
    byte_size: 12034
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_bs/situacion_patrimonial.parquet
    sha256: 7256c9215dec157b90c7f7345458aaaeb2d1c8ef3ef2dea4adc0dfe6c281bdfd
    byte_size: 2096
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_bs/fuera_de_balance.parquet
    sha256: 877562e8389b2fc3967aa036ec8631c2c1d458370f67ed94e7ce369363ebaced
    byte_size: 1420
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/mutuales_ahorro_prestamo_estados_financieros__miles_bs/estado_resultados.parquet
    sha256: b2f61599296a17aadf2ec45e569d32314f56f93ed343bb3f99fb7121f2f3d0f2
    byte_size: 1834
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/indicadores_financieros_mutuales_ahorro_prestamo__pct/datos.parquet
    sha256: 9bee3f6b3ef3875288ad5012ded3c99c3614f58a7f74388130a7eb3f0952ee6d
    byte_size: 6377
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/entidades_financieras_vivienda_estados_financieros/situacion_patrimonial.parquet
    sha256: 36eca5efc3d7d4cc20bd27b32a69d2975292ff1ee0132fbe95187bca9a45228d
    byte_size: 3768
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/entidades_financieras_vivienda_estados_financieros/fuera_de_balance.parquet
    sha256: 0b7e05a295c6d3e675bdbbe19dc8415206759335d2014fff2f808473abfa36bf
    byte_size: 1699
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/entidades_financieras_vivienda_estados_financieros/estado_resultados.parquet
    sha256: e9d9f4d64e1f184a903ccc00f757a32f88dabd744950618d0596c2e1e0d7fb75
    byte_size: 3137
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/entidades_financieras_vivienda_indicadores_financieros/datos.parquet
    sha256: ff935b1949e4ae03c2f2e7065caa0aa54d997ffb114de091efadd350b04822fe
    byte_size: 9869
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/situacion_patrimonial_2014_2020.parquet
    sha256: 870f7c2de7a81b6d6d6d9c79880898e1d60ecf6174ed097968a4ad7b7c197e50
    byte_size: 3584
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/fuera_de_balance_2014_2020.parquet
    sha256: 0d06b20ed220dfe9c1b5bd77344c5391d4f055afe6ab3599c7027a0b3e3f589f
    byte_size: 1488
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/estado_resultados_2014_2020.parquet
    sha256: f96ff93e109e4e30afb8e8ec2667317156acc9744f4af4ff11abdf1b225c2c0f
    byte_size: 2809
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/situacion_patrimonial_2021.parquet
    sha256: ee2c913e085f875de7f1a53513e7ee628b824c00d2cd7296cbe06300930a0c2e
    byte_size: 3012
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/fuera_de_balance_2021.parquet
    sha256: 34b403502b7ce563c880eac6b660ca5aec7ebec7955d227ecfd0e0924e4a2103
    byte_size: 1448
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cooperativas_ahorro_credito_estados_financieros__bs/estado_resultados_2021.parquet
    sha256: 63eab4ba422f7aa100b78f9490d2d145d0cab21d1ca447ff6d7bf1a7cd8b72fd
    byte_size: 2429
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/cooperativas_ahorro_credito_indicadores_financieros/datos.parquet
    sha256: 56cf17f5418b161d0895aea92a8d2c7385e936359f7330415c297eee17f0724e
    byte_size: 10012
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2000_2013/situacion_patrimonial.parquet
    sha256: 4c9eb35bb78ad859d05632d46128c57ecee95e431be7e4514cf34056959754ac
    byte_size: 6488
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2000_2013/estado_resultados.parquet
    sha256: f5a2903d96730efc9a652bfed2ea602c6e1f717cc5b7c2ce1c1733f8a239789f
    byte_size: 5438
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2008_2013/situacion_patrimonial.parquet
    sha256: 5188e7537601fae8e40da23219afd70320bf9237e5fbfe91d3c8c8189d60b778
    byte_size: 13736
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_estados__usd__2008_2013/estado_resultados.parquet
    sha256: 10cb709937d568dd5060317ffc4da7407eece35e3230b1867a3d3c5163467612
    byte_size: 10770
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifd_autoreguladas_indicadores/datos.parquet
    sha256: 2e7c6b4dbc3c2a432d757bf512dc0b101ad0697dd24bdd8bbc9e934a19ba06f2
    byte_size: 5278
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/instituciones_financieras_desarrollo_ifds_autoreguladas_tasas_interes/datos.parquet
    sha256: f2842befdc12a55516010f4dfb4c0f3337d16a3f01c77e63751d4b66b7fe9062
    byte_size: 2947
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/instituciones_financieras_desarrollo_estados_financieros/situacion_patrimonial.parquet
    sha256: 5056d7e3c02b5af4a7bf9930db0606dd1375f329d2e44928e52ee01aac9d92d7
    byte_size: 3514
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/instituciones_financieras_desarrollo_estados_financieros/estado_resultados.parquet
    sha256: 773d829357031cf21f19eac69b692d531e5ca71ee2f0602b58ec2e1431a4450a
    byte_size: 2973
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/instituciones_financieras_desarrollo_indicadores_financieros/datos.parquet
    sha256: 826b6c3ea14c3c602bf91361de4e78c3df9e13e09cec0ba51d948a601efc59fd
    byte_size: 8692
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/vivienda_interes_social_cartera_renegociados_nuevos_totales__millones_bs/datos.parquet
    sha256: 56fbdc1719819be05e5ebe816aa78a02c6dad64db4138cf2b539129ccedf917a
    byte_size: 2309
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/vivienda_interes_social_cartera_renegociados_nuevos_totales__numero_operaciones/datos.parquet
    sha256: 813782204222c29c62ecfcb1d0c364c374eebe140f7ffb140a4316542d6b1112
    byte_size: 2403
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/sector_productivo_cartera_creditos_sectores_economicos/datos.parquet
    sha256: 075deef93b7e66b94dd38946d0251a2954042b8557ad872cf3b4365a80ef45a7
    byte_size: 2786
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancarizacion_e_inclusion_financiera_evolucion_puntos_atencion/datos.parquet
    sha256: 732e2e316824d22e0c874e27358451375b51b097fbf37b405bb1be324f15fddd
    byte_size: 2503
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancarizacion_e_inclusion_financiera_evolucion_numero_puntos_atencion/datos.parquet
    sha256: f78786f60cc6612c07d90c523088b1689d2052aebade2abf1b5495529e422f4d
    byte_size: 1914
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancarizacion_e_inclusion_financiera_profundizacion_financiera_cartera/datos.parquet
    sha256: 4f2a5f3cbe1927745dcdcb7f5eef717f2de62610f6552e2c704778ba99f897bb
    byte_size: 1540
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/bancarizacion_e_inclusion_financiera_profundizacion_financiera/datos.parquet
    sha256: 51586349e86fd37cbcee6236938ca9d41aa978f09fe2100c798cb9915ff98ad8
    byte_size: 1519
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/total_montos_negociados_bolsa/datos.parquet
    sha256: 8b4963d39be95875a586d57925220e956bd18cf02cfd42b7a035ff2100fc3e80
    byte_size: 8100
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/montos_negociados_bolsa_compraventa/datos.parquet
    sha256: 2c02dfa25bc3d6642a728dbd46dfb568ddae163d533bb485f7258627ed91e0ec
    byte_size: 7711
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/montos_negociados_bolsa_reporto/datos.parquet
    sha256: e84f536ae26a59db8451e953a0406deff1599156f40f998c39be7f97a57bcc4c
    byte_size: 6290
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/fondos_inversion_abiertos/datos.parquet
    sha256: 8464e0deccf881eccb758c7d13a0ef3c3e37a774fb256893678207aa6ad73c20
    byte_size: 14447
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/fondos_inversion_cerrados/datos.parquet
    sha256: e961c6253fefce24faa9bd0a1c80ae915c3691b44faefef573699e8f154c2419
    byte_size: 8278
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/tasas_rendimiento_fondos_inversion_abiertos_promedio_ponderadas_dias/datos.parquet
    sha256: 1b3c6ac73ae072f83a4e4ccd58902d1bb384cd137b396715f245ef6661ec335f
    byte_size: 8236
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/tasas_rendimiento_fondos_inversion_cerrados_promedio_ponderadas_dias/datos.parquet
    sha256: b7a10214fc1a52cc04ecb62012cd779af9096c89b79ac075a15501a2bef7d7c4
    byte_size: 6461
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/numero_aportantes_seguridad_social_largo_plazo_mes/datos.parquet
    sha256: 77f46e4878257f5886a52438fc88228ba44151fe4859132005ad809dcd0deffd
    byte_size: 14882
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/numero_asegurados_registrados_seguridad_social_largo_plazo/datos.parquet
    sha256: 9a5a51286ea258e86a6004f2682cb6422f60d386c01ca1406c79dd20d2516be9
    byte_size: 11911
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/numero_aportantes_seguridad_social_largo_plazo_mes_dependencia/datos.parquet
    sha256: fc48a5ef0f40fb1360e7c2b4d4178318f90f354f54581e0d048e2fb3874e0321
    byte_size: 17350
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/numero_empleadores_registrados_gestora_publica_seguridad_social_largo/datos.parquet
    sha256: e0fcb636c6af9ef68651e6a0e031fdfa3d8a6945a06c6a285afb4ac9a027a978
    byte_size: 6954
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/recaudaciones_afp_futuro_bolivia_departamento/datos.parquet
    sha256: fe1425ed24064dc47e075f5c153d8c8e91779542c2e238fec501dc433125d59f
    byte_size: 16756
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/recaudaciones_afp_prevision_bbva_departamento/datos.parquet
    sha256: 3c1af5dd3fe4d96cc722a9b383e646d8681c2f194872a95fd3f3f4682bd1938b
    byte_size: 16086
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/total_recaudaciones_gestora_publica_seguridad_social_largo_plazo/datos.parquet
    sha256: 5318db80752514c48cecd5d09f6f235f1d1620e7b881c1ff4ee6339bb9e3b31c
    byte_size: 22881
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/distribucion_recaudaciones_sip_gestora_publica_seguridad_social_largo/datos.parquet
    sha256: c4555eca8f67ef198f01385c8e0bd04ab6649b2aa95e0220ba3300180afb6b72
    byte_size: 19880
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/rentas_pagadas_afp_riesgo_profesional_sistema_reparto/datos.parquet
    sha256: d31a70762c6a0c1c44bcbcc921236bf66cc75032d365f634f841ee78d2197fc6
    byte_size: 13290
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/numero_casos_e_importe_pensiones_muerte_e_invalidez_riesgo_profesional/datos.parquet
    sha256: 6ab26861b99d047316ee1da3abf978e5fb319b7dc53ff71e1aca646e9a0156c4
    byte_size: 33089
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/numero_casos_e_importe_pensiones_muerte_e_invalidez_riesgo_comun_sip/datos.parquet
    sha256: 655720d6e130c47e40f0d1cdeca7897c35ffae31dbc38ac7b6aa0749cff6680b
    byte_size: 34745
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/numero_casos_pension_promedio_jubilacion_sip/datos.parquet
    sha256: 0d8b6de9461c659a14332e264eead4f78ba7421badc485741c826707d6204efc
    byte_size: 10942
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/inversiones_valor_fondos_sip_tipo_instrumento_afp_futuro_bolivia/inversiones.parquet
    sha256: 774a8985ca303fd07b0b4c625aa4cddb40c96973ed37bd3f37f12b98199d0462
    byte_size: 18362
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/inversiones_valor_fondos_sip_tipo_instrumento_afp_prevision_bbva/inversiones.parquet
    sha256: d2ddd9534d07373c1b0898d4a35c1c38dfddb02c93a3f35098183851a54ab22d
    byte_size: 19860
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/inversiones_valor_fondos_sip_gestora_publica_seguridad_social_largo/inversiones.parquet
    sha256: 6916529401e0f50e9205e23f6e55c50cc812835ad02a62e8ef05574de92f9a77
    byte_size: 20119
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/rentistas_invalidez_vejez_muerte/datos.parquet
    sha256: 9ec01d461d86059d499b7c7826df77d27c0ae192dafd5411940177e0f5386061
    byte_size: 9705
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/rentistas_riesgos_profesionales/datos.parquet
    sha256: 4fa69244fa8fb03da039ec206804816c75d149f5ec66128f48be0a57fcef9e5c
    byte_size: 7582
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/valor_mensual_rentas_invalidez_vejez_muerte/datos.parquet
    sha256: 44fb8a140b687b782421da5e9eb6ea88278f37aabb205e5ffdb0bac08c3b5d72
    byte_size: 12164
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/valor_mensual_rentas_riesgos_profesionales/datos.parquet
    sha256: b46f48de3dd6e77cae98721f131d7d1ff58ced600ba8c6e82d1f01756278d219
    byte_size: 10523
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/rentas_promedio_mensuales_invalidez_vejez_muerte/datos.parquet
    sha256: 6e067199e39b0f8ac8de63c302785f49b315dff72c7599d55b9ff74273251228
    byte_size: 9938
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/rentas_promedio_mensuales_riesgos_profesionales/datos.parquet
    sha256: 6d663cc7a247974e372d91a31718d7243c8c396e516a392ddb978dd81199f3bd
    byte_size: 9558
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/numero_compensacion_cotizaciones_emitidas_modalidad_mes_tipo/datos.parquet
    sha256: bdc028991e3fcb7f86744c5df8b24e9ca438a08a129257b244342986fd2bdbf4
    byte_size: 7927
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/valor_mensual_compensacion_cotizaciones_emitidas_modalidad_mes_tipo/datos.parquet
    sha256: 8a674e0855bbb1993a541ab3ff515bed0c42e42e28e48ab19a79ae5edf1eb85e
    byte_size: 15756
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/numero_compensacion_cotizaciones_pagadas_modalidad_mes_tipo/datos.parquet
    sha256: 091dc54e950e659a2efa9298c1b8c6a89f48f54f549e01d06262ee255abe995a
    byte_size: 8696
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/valor_mensual_compensacion_cotizaciones_pagadas_modalidad_tipo/datos.parquet
    sha256: 51c9b4dd348cf4f4d1b53f7d055007f02c191c2ff52ee8010e7322ab9f834fac
    byte_size: 13069
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/numero_compensacion_cotizaciones_pagadas_sexo_rangos_edad_tipo/datos.parquet
    sha256: 693be4cfca226fc2d164170ee449585f3b40352526759ce9e5309a9cb727cf33
    byte_size: 6151
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/seguros_produccion/datos.parquet
    sha256: f3f81ba6c91846558dfea71341ceaf6472b4cf02561ce30144afec2a0b501e87
    byte_size: 8225
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/financiero/seguros_siniestros/datos.parquet
    sha256: e02efe81658045493f7fc2e5eaec99f570a3b893def6dc3b6fae54572fc7d703
    byte_size: 7883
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
      start: '1990-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1M
---

# Sistema Financiero (`macroeconomico/financiero`)

Agrupa **73 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **56** cuadros jerárquicos estándar y **17** cuadros con modelo contable, con **186,193 filas** en **113 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [macroeconomico_financiero.datapackage.yaml](macroeconomico_financiero.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Macroeconómica](../concepts/area_macroeconomico.md)

> **Aviso de revisión**: Incluye el cuadro `c01060802` marcado con `revisar=si`. Consulte [la regla c01060802](../rules/c01060802_revisar.md).


## Cuadros incluidos (73)

- `c01060101` — Sistema de intermediación financiera - cartera (estándar, 1,436 filas, nacional)
- `c01060102` — Sistema de intermediación financiera - depósitos (estándar, 1,407 filas, nacional)
- `c01060201` — Estados financieros bancarios (modelo, 1,658 filas, nacional)
- `c01060202` — Estados financieros por banco (modelo, 15,111 filas, nacional)
- `c01060203` — Indicadores financieros bancarios (estándar, 1,713 filas, nacional)
- `c01060204` — Indicadores financieros por banco (estándar, 16,477 filas, nacional)
- `c01060205` — Cartera del sistema bancario (estándar, 225 filas, nacional)
- `c01060206` — Obligaciones del sistema bancario (estándar, 416 filas, nacional)
- `c01060207` — Bancos múltiples - estados financieros (modelo, 1,017 filas, nacional)
- `c01060208` — Bancos múltiples - indicadores financieros (estándar, 1,044 filas, nacional)
- `c01060209` — Bancos múltiples - estados financieros por banco (modelo, 13,011 filas, nacional)
- `c01060210` — Bancos múltiples - indicadores financieros por banco (estándar, 14,733 filas, nacional)
- `c01060211` — Bancos pyme - estados financieros (modelo, 741 filas, nacional)
- `c01060212` — Bancos pyme - indicadores financieros (estándar, 1,055 filas, nacional)
- `c01060301` — Fondos financieros privados - estados financieros (modelo, 1,317 filas, nacional)
- `c01060302` — Mutuales de ahorro y préstamo - estados financieros [miles_usd] (modelo, 1,457 filas, nacional)
- `c01060303` — Cooperativas de ahorro y crédito - estados financieros [miles_usd] (modelo, 1,315 filas, nacional)
- `c01060304` — Indicadores financieros - fondos financieros privados (estándar, 1,381 filas, nacional)
- `c01060305` — Indicadores financieros - mutuales de ahorro y préstamo [numero_dias_pct] (estándar, 1,385 filas, nacional)
- `c01060306` — Mutuales de ahorro y préstamo - estados financieros [miles_bs] (modelo, 79 filas, nacional)
- `c01060307` — Indicadores financieros - mutuales de ahorro y préstamo [pct] (estándar, 86 filas, nacional)
- `c01060308` — Entidades financieras de vivienda - estados financieros (modelo, 662 filas, nacional)
- `c01060309` — Entidades financieras de vivienda - indicadores financieros (estándar, 957 filas, nacional)
- `c01060310` — Cooperativas de ahorro y crédito - estados financieros [bs] (modelo, 776 filas, nacional)
- `c01060311` — Cooperativas de ahorro y crédito - indicadores financieros (estándar, 1,044 filas, nacional)
- `c01060401` — Instituciones financieras de desarrollo (ifds) autoreguladas - estados financieros (modelo, 1,533 filas, nacional)
- `c01060402` — Instituciones financieras de desarrollo (ifds) autoreguladas - estados financieros por IFD (modelo, 4,340 filas, nacional)
- `c01060403` — Instituciones financieras de desarrollo (IFD) autoreguladas - indicadores financieros (estándar, 675 filas, nacional)
- `c01060404` — Instituciones financieras de desarrollo (ifds) autoreguladas - tasas de interés anuales activas (estándar, 823 filas, nacional)
- `c01060405` — Instituciones financieras de desarrollo - estados financieros (modelo, 624 filas, nacional)
- `c01060406` — Instituciones financieras de desarrollo - indicadores financieros (estándar, 956 filas, nacional)
- `c01060501` — Vivienda de interés social cartera renegociados, nuevos y totales [millones_bs] (estándar, 216 filas, nacional)
- `c01060502` — Vivienda de interés social cartera renegociados, nuevos y totales [numero_operaciones] (estándar, 216 filas, nacional)
- `c01060601` — Sector productivo - cartera de créditos por sectores económicos (estándar, 231 filas, nacional)
- `c01060701` — Bancarización e inclusión financiera - evolución de puntos de atención financiera (estándar, 133 filas, nacional)
- `c01060702` — Bancarización e inclusión financiera - evolución de número de puntos de atención financiera (estándar, 57 filas, nacional)
- `c01060703` — Bancarización e inclusión financiera - profundización financiera de la cartera de créditos (estándar, 63 filas, nacional)
- `c01060704` — Bancarización e inclusión financiera - profundización financiera de los depósitos del público (estándar, 63 filas, nacional)
- `c01060801` — Total montos negociados en bolsa (estándar, 680 filas, nacional)
- `c01060802` — Montos negociados en bolsa - compraventa (estándar, 612 filas, nacional)
- `c01060803` — Montos negociados en bolsa - reporto (estándar, 454 filas, nacional)
- `c01060804` — Fondos de inversión abiertos (estándar, 2,795 filas, nacional)
- `c01060805` — Fondos de inversión cerrados (estándar, 1,711 filas, nacional)
- `c01060806` — Tasas de rendimiento de fondos de inversión abiertos promedio ponderadas por días (estándar, 2,986 filas, nacional)
- `c01060807` — Tasas de rendimiento de fondos de inversión cerrados promedio ponderadas por días (estándar, 1,778 filas, nacional)
- `c01060901` — Número de aportantes a la seguridad social de largo plazo por mes (estándar, 3,504 filas, nacional)
- `c01060902` — Número de asegurados registrados en la seguridad social de largo plazo por departamento según dependencia (estándar, 1,971 filas, departamento)
- `c01060903` — Número de aportantes a la seguridad social de largo plazo por mes y dependencia (estándar, 3,168 filas, nacional)
- `c01060904` — Número de empleadores registrados en la gestora pública de la seguridad social de largo plazo por departamento y por sectores (estándar, 1,134 filas, departamento)
- `c01060905` — Recaudaciones AFP futuro de Bolivia por departamento (estándar, 3,114 filas, departamento)
- `c01060906` — Recaudaciones AFP previsión BBVA por departamento (estándar, 3,114 filas, departamento)
- `c01060907` — Total recaudaciones de la gestora pública de la seguridad social de largo plazo por departamento (estándar, 3,850 filas, departamento)
- `c01060908` — Distribución de las recaudaciones del SIP gestora pública de la seguridad social de largo plazo (estándar, 3,744 filas, nacional)
- `c01060909` — Rentas pagadas por las administradoras de fondos de pensiones por riesgo profesional del sistema de reparto (estándar, 2,448 filas, nacional)
- `c01060910` — Número de casos e importe de pensiones por muerte e invalidez, por riesgo profesional, del SIP (estándar, 8,316 filas, nacional)
- `c01060911` — Número de casos e importe de pensiones por muerte e invalidez, de riesgo común, del SIP (estándar, 8,316 filas, nacional)
- `c01060912` — Número de casos y pensión promedio de jubilación del SIP (estándar, 3,125 filas, departamento)
- `c01060913` — Inversiones y valor de los fondos del SIP por tipo de instrumento AFP futuro de Bolivia (modelo, 4,247 filas, nacional)
- `c01060914` — Inversiones y valor de los fondos del SIP por tipo de instrumento AFP previsión BBVA (modelo, 4,351 filas, nacional)
- `c01060915` — Inversiones y valor de los fondos del SIP gestora pública de la seguridad social de largo plazo (modelo, 4,630 filas, nacional)
- `c01061001` — Rentistas por invalidez, vejez y muerte (estándar, 2,088 filas, nacional)
- `c01061002` — Rentistas por riesgos profesionales (estándar, 2,088 filas, nacional)
- `c01061003` — Valor mensual de las rentas invalidez, vejez y muerte (estándar, 2,088 filas, nacional)
- `c01061004` — Valor mensual de las rentas - riesgos profesionales (estándar, 2,088 filas, nacional)
- `c01061005` — Rentas promedio mensuales - invalidez, vejez y muerte (estándar, 2,088 filas, nacional)
- `c01061006` — Rentas promedio mensuales - riesgos profesionales (estándar, 2,088 filas, nacional)
- `c01061007` — Número de compensación de cotizaciones emitidas por modalidad, mes y tipo (estándar, 2,799 filas, nacional)
- `c01061008` — Valor mensual de compensación de cotizaciones emitidas por modalidad, mes y tipo (estándar, 2,788 filas, nacional)
- `c01061009` — Número de compensación de cotizaciones pagadas por modalidad, mes y tipo (estándar, 1,973 filas, nacional)
- `c01061010` — Valor mensual de compensación de cotizaciones pagadas por modalidad y tipo (estándar, 2,138 filas, nacional)
- `c01061011` — Número de compensación de cotizaciones pagadas por sexo,por rangos de edad y tipo (estándar, 1,299 filas, nacional)
- `c01061101` — Seguros - producción (estándar, 1,072 filas, nacional)
- `c01061102` — Seguros - siniestros (estándar, 1,115 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
