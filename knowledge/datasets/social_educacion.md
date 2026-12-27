---
type: Dataset
title: Educación (social)
description: 'Conjunto de 104 cuadros UDAPE de la subárea educacion (social): 104 estándar y 0 con modelo contable,
  sumando 181,634 filas en 104 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- social
- educacion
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
  - path: /datasets/social_educacion.datapackage.yaml
    sha256: 3b7963017ef8264e5f5a0f5533ed1d37c0450ec164f5d3715e23ae7fdd303eb3
    byte_size: 142640
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/principales_estadisticas_e_indicadores_educativos/datos.parquet
    sha256: 4e1b7d37519db8c8f8a2d604270eaeb103519345c3890cf1f317d66edd7c7bb4
    byte_size: 9279
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/alumnos_matriculados_subsistema_educacion_regular_departamento_nivel__2000_2025/datos.parquet
    sha256: b5ee8e4a2c8e90b5d116e517df61c72967ff6c566e7325ad86fd52bd49b5ce42
    byte_size: 14345
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/alumnos_matriculados_subsistema_educacion_regular_departamento_nivel__2000_2025_2/datos.parquet
    sha256: 0dd4067c83ea59f4dde5c5f0a07de1ceb534ed793bf38db3f6662f5319ffec05
    byte_size: 10348
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/alumnos_matriculados_subsistema_educacion_regular_municipio_o/datos.parquet
    sha256: 2185d7059e00b49810a5915fe83ceb6f89ddf3ceeb12ed026601d8af00964b17
    byte_size: 32306
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_abandono_subsistema_educacion_regular_departamento_nivel_sexo/datos.parquet
    sha256: 28657caeb561eb6b3985962141c9e842f08458b9319e548913b9d7c257ba101c
    byte_size: 5380
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_abandono_subsistema_educacion_regular_departamento_nivel/datos.parquet
    sha256: ed46ec7bea1eb4c26331eb3bbb155b10c73d6db219cb1fe4663250e330c5ddb2
    byte_size: 5082
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_abandono_subsistema_educacion_regular_municipio_o_autonomia/datos.parquet
    sha256: 111e1d73d3d3e62f3ef8b851bea33a1a9427f22bde3f91fb07c9b54bd334236d
    byte_size: 15645
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_promocion_subsistema_educacion_regular_departamento_nivel_sexo/datos.parquet
    sha256: 1c1849ae3fbe6890839a2094dc6843f44c3f420027077cabca19fc8ead68687c
    byte_size: 6142
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_promocion_subsistema_educacion_regular_departamento_nivel/datos.parquet
    sha256: 60cd942374bfda6c19133c312fbb8c6619cbd4edbfbb2c9c2839a4862eb68397
    byte_size: 5291
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_promocion_subsistema_educacion_regular_municipio_o_autonomia/datos.parquet
    sha256: 5422ce9a6a6cc539ccd9e5412e7a7eefb5d860b1275d03e01ae62678e185b79d
    byte_size: 16411
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_reprobacion_subsistema_educacion_regular_departamento_nivel_sexo/datos.parquet
    sha256: 574844594830534062999abadc44f9a98a2c28189360462a8c63c5736a86ada9
    byte_size: 4853
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_reprobacion_subsistema_educacion_regular_departamento_nivel/datos.parquet
    sha256: 102edb68c855679fc1f0988d87f6a996c49b99745d71c80c7f419d05e34f7347
    byte_size: 4569
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_reprobacion_subsistema_educacion_regular_municipio_o_autonomia/datos.parquet
    sha256: 041f563a1189647d5ced89a01cb1b116608550d4e6f9ee85ae7dc25f4ebed534
    byte_size: 15276
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_cobertura_neta_departamento_nivel_sexo/datos.parquet
    sha256: e8f0a4b65ee275bd9591fd25b96d58927ab633aeb66865650f5073134b9333a3
    byte_size: 5173
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_cobertura_bruta_departamento_nivel_sexo/datos.parquet
    sha256: 07067852bc80482b728f40975f418aa1034f211185bb8395797dc5ce29327cad
    byte_size: 5300
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_termino_neta_sexto_primaria_departamento_sexo/datos.parquet
    sha256: ffe43bae09cf81df122cf6f9be69c7c3dc76bb4c0a389f0e4e7ef4741d0ca4f1
    byte_size: 3161
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_termino_bruta_sexto_primaria_departamento_sexo/datos.parquet
    sha256: 1446c27e3b3cefd6741532ada6f70a514883b02db8d5bcc213cce62463330e64
    byte_size: 2783
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_termino_neta_sexto_secundaria_departamento_sexo/datos.parquet
    sha256: 7a2af355ca67cee6602b2c609fb31502c0b34ce099f74f7ef95b5f05ed4e1e07
    byte_size: 3086
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_termino_bruta_sexto_secundaria_departamento_sexo/datos.parquet
    sha256: 3a56d3c64cfceb1bdccf5eb0cb5aab4a6cde2f03dfef77a5aba1cb7497d4e42d
    byte_size: 3070
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_asistencia_poblacion_entre_6_19_anos_edad_sexo_area_departamento/datos.parquet
    sha256: 9f88827726cf7141d6de2c1423de721636dc6055e2ffcaf188c55568459d4f80
    byte_size: 3085
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_bachilleres_titulo_tecnico_humanistico_departamento_sexo/datos.parquet
    sha256: b546a49dcbbc30534010d453847f383d6711aa1b9643cd82e47dc74276f883cb
    byte_size: 3336
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_bachilleres_titulo_tecnico_humanistico_departamento_dependencia/datos.parquet
    sha256: 384f62d5d3210162263241e4bada5cf9d53fdcef135ad616cc2baff848a3a84e
    byte_size: 2294
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/porcentaje_bachilleres_titulo_tecnico_humanistico_departamento_sexo/datos.parquet
    sha256: 1fb6f78779ddcbc82498fad23117282df328cd305b77e92e51bca05931209977
    byte_size: 2907
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/porcentaje_bachilleres_titulo_tecnico_humanistico_departamento/datos.parquet
    sha256: da335b45ec161aa21034f4c67872e62950ffb316476451cf6fd5fd6c5d4d7a50
    byte_size: 2611
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_bachillerato_tecnico_humanistico_municipio_o/datos.parquet
    sha256: 344715e5cbc4450a68b278f8a030e140b932adb78c2890d23f385c117b87655d
    byte_size: 11430
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/porcentaje_estudiantes_bachillerato_tecnico_humanistico_municipio_o/datos.parquet
    sha256: 89e91ec7a6aa972422a05916a01c69165249da8ba6bee566840d96ef7ed2f2dd
    byte_size: 13594
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_beneficiarios_diploma_bachiller_gratuito_departamento_sexo/datos.parquet
    sha256: bc68d864612cee0a396c01a770285e4f993a14bb18c487ad70afd5984d9f8e54
    byte_size: 3235
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_beneficiarios_diploma_bachiller_gratuito_dependencia_subsistema/datos.parquet
    sha256: cf00938e734b2ab7cb341c0ffb21f443e60431a6a2ad280a83f38f47137fff46
    byte_size: 2361
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_beneficiarios_diploma_bachiller_gratuito_municipio_o_autonomia/datos.parquet
    sha256: 1a3c28c903a88596c4ca55bad3af9d9f922d38f5e5ce39c3832834e822cf2fe7
    byte_size: 11208
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_beneficiarios_bono_bachiller_destacado_departamento_sexo/datos.parquet
    sha256: d272b4eb41a50e34ef3493f3fee5953e15662d247e82fa8e94df3ac8d07fe456
    byte_size: 3067
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_beneficiarios_bono_bachiller_destacado_departamento_dependencia/datos.parquet
    sha256: f1ab78f0024ef417bc884b11427e2a75118b30924e0dee30b070f0a4220f766c
    byte_size: 3252
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_beneficiarios_bono_bachiller_destacado_municipio_o_autonomia/datos.parquet
    sha256: 85efe5c7bf0516142d4a92cfee9c9a51886286dd683e781c772ed00da69240d5
    byte_size: 9765
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_docente_educacion_regular_departamento_nivel_sexo/datos.parquet
    sha256: d6dbf4462e1365f5153d8ed47679ce05d66dc0b5bc8c76882c001c4e95999107
    byte_size: 10669
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_docente_educacion_regular_que_ejerce_nivel_acuerdo_formacion/datos.parquet
    sha256: 923cadfa563e0d1fb7db83a70dbd5d6017bc0d5f77daa2a93d59bb45549e6f1a
    byte_size: 10596
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_docente_educacion_regular_que_ejerce_nivel_acuerdo_formacion__pct/datos.parquet
    sha256: 9a1832241740d9d6af1c37fffe7fd65b809b9d01a2bfc1cf1d4673b89b33b8de
    byte_size: 8392
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_administrativo_educacion_regular_departamento_nivel_sexo/datos.parquet
    sha256: 62e9ba8d04dedbe3dbaf4efd868ddcff20604841d26f97ac617f5fd53bb95be1
    byte_size: 8400
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_docente_administrativo_educacion_regular_departamento_nivel/datos.parquet
    sha256: c32757892610ada3831641113e36f92cbb46bcce4d9d785842d012f70667a651
    byte_size: 10795
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_docente_formacion_postgradual_departamento_nivel_sexo/datos.parquet
    sha256: 6468d6658b600617eac8e1f2e6629e82a622cfb0adf51e5f7596357f7a8e64d0
    byte_size: 10081
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_docente_administrativo_formado_manejo_uso_una_lengua/datos.parquet
    sha256: d4391f2157d1ed9c1685a46813881045d09f5eeb6948d692d52ae9cdbb030dc2
    byte_size: 6316
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_docente_administrativo_formado_manejo_uso_una_lengua__pct/datos.parquet
    sha256: e2e4fec65ccc36743c6e41765a9e11f3bab005f41ad59bb8d449db5033fd4c8a
    byte_size: 8741
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_docente_formacion_bachillerato_tecnico_humanistico/datos.parquet
    sha256: 7ed8182ac4b44f7f2f78c80b80066596d6de910923238d2a1327a5a9fe22f1e0
    byte_size: 4210
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_docente_formacion_bachillerato_tecnico_humanistico__pct/datos.parquet
    sha256: 9ac78ce51e99058fe2fa7a2d3b71ed490c5d305c258ce5cc3edd717de0d743c6
    byte_size: 4113
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_docente_unidades_educativas_fiscales_departamento/datos.parquet
    sha256: bc53ba76fa0cb4508231e701da2b8fa8ed94f16226150009d1cfec475067c49e
    byte_size: 1926
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/unidades_educativas_subsistema_educacion_regular_departamento/datos.parquet
    sha256: 1f6c5ab1c3227f6cf619a4a757896a9d297aace5c175bc74f5e270a73d2597e4
    byte_size: 3764
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/unidades_educativas_subsistema_educacion_regular_departamento_nivel/datos.parquet
    sha256: 81be64bebaae7f2fa1329020b98af7eb0fbb594fb59b8589da181cd6f247465b
    byte_size: 6166
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/unidades_educativas_subsistema_educacion_regular_municipio_territorio/datos.parquet
    sha256: 40f4f444659d9db5693357caf3b871c4860fb67b5516287fd53729b40925d9b5
    byte_size: 15569
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/unidades_educativas_que_ofertan_bachillerato_tecnico_humanistico__2015_2025/datos.parquet
    sha256: 6d66853329bebd6c3d079034431a3720d4cbcc4846a6b71d75069b79b9a81416
    byte_size: 2528
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/unidades_educativas_que_ofertan_bachillerato_tecnico_humanistico__pct__2015_2025/datos.parquet
    sha256: 85c0b8c4efb6b495c1d94c66e71844030417da133b55d5ab660186bcd8ec22dd
    byte_size: 3254
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/unidades_educativas_que_ofertan_bachillerato_tecnico_humanistico__2015_2025_2/datos.parquet
    sha256: 05bfa6201b7dbfa504c7ea97c50c73e74f2ea344e91fc8b65d9d73480d876dee
    byte_size: 9467
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/unidades_educativas_que_ofertan_bachillerato_tecnico_humanistico__pct__2015_2025_2/datos.parquet
    sha256: b4a53df1ff3c0bec4949802a906187c48b2f5714372297dc9130e933ae7ab6e7
    byte_size: 11763
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_unidad_educativa_fiscal_departamento/datos.parquet
    sha256: f487da58f58dbee7a3c6cf8d815b4ca59a1c05aedb4265b148412e339b554fdf
    byte_size: 2214
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_unidad_educativa_fiscal_municipio_o_territorio/datos.parquet
    sha256: 2394d626faebd6f207cfd2daecbb952855556ad9b240838d21f1d4ca8e56c417
    byte_size: 18685
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_establecimientos_educativos_departamento/datos.parquet
    sha256: d7865d2a2c31c1da601a46991f3f76d1ec6d5335754ac85f9c141e358098deb1
    byte_size: 2302
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_establecimientos_educativos_municipio_o_territorio_indigena/datos.parquet
    sha256: e41930fd7e3904d2ad205345fdce63d4a21a1ce0c84df2b8286fea364bf9a01e
    byte_size: 15511
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_educacion_alternativa_sexo_departamento_area_nivel/datos.parquet
    sha256: b315fff25837f1329ddec0f1f57971b5016377af33a08b34d892929c78ca3875
    byte_size: 8820
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_matriculados_educacion_alternativa_municipio_o/datos.parquet
    sha256: b76ef9407e9b86793c306f8944da3e4d2dd3cebf362707d42938aae9162fdc41
    byte_size: 11541
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/docentes_educacion_alternativa_departamento/datos.parquet
    sha256: 888b37df1f8fa23a3d857f723a1a7a3aa65f1b3b56c7e96394ed098d15f37152
    byte_size: 2747
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/centros_educacion_alternativa_departamento_area_formacion/datos.parquet
    sha256: e79814724ec1eec78ca147c4121a1d6ad14b174b98eb66a5d8b45d2adb08fbc2
    byte_size: 2362
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_centros_educacion_alternativa_municipio_o_autonomia_indigena/datos.parquet
    sha256: e8660400bc99b3b8bbe167d3e048b63dff2990367f54b54aa12afd67e91c9cfb
    byte_size: 7968
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_participantes_programa_alfabetizacion_departamento_sexo/datos.parquet
    sha256: 7ea627db4b34b3584147bd72e0d053afb9cf899ee86e513ba7817904bcf6a9f9
    byte_size: 4097
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_graduados_programa_alfabetizacion_departamento_sexo/datos.parquet
    sha256: 82c1f5b995c7e090085e1e0e450646111e15af1726e934085b06b4bdcc6bb5a0
    byte_size: 4024
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_participantes_programa_post_alfabetizacion_departamento_sexo/datos.parquet
    sha256: 43d4f92a47c56d19a5491f49a5b70b241b9931308cf6f28d6243445b4c7f9085
    byte_size: 3552
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_graduados_tercero_primaria_programa_post_alfabetizacion/datos.parquet
    sha256: 43398387596ce368cf400ea30b98d3259253f0f6873a6ef1945e5d10f20935c4
    byte_size: 2917
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_graduados_sexto_primaria_programa_post_alfabetizacion/datos.parquet
    sha256: f363dee38b56426cab599986a3b97559afe764bd6678f8f9c98450db3f292617
    byte_size: 3137
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_beneficiarios_que_recibieron_certificacion_competencias/datos.parquet
    sha256: f2369fb4d0c6f03f6ba7cbce09ba34b2c8354cdc845225634a1cd003fa5b8acf
    byte_size: 3449
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_matriculados_educacion_especial_departamento_area/datos.parquet
    sha256: 3cfa747b86182e67152a628d6805d88258bef766e70edae2737da93be2408e90
    byte_size: 9826
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_matriculados_educacion_especial_municipio_o/datos.parquet
    sha256: 297b41608b6b8fb96640a41f711dc28c06857a0d33f13fe01486a3bfbbeabc8d
    byte_size: 10370
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/docentes_educacion_especial_departamento_sexo/datos.parquet
    sha256: 4cd52403beded2a6f3f34bd307e1bebde94e80f255c7f6da1cc8441a1cf0c052
    byte_size: 2611
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/centros_educacion_especial_departamento/datos.parquet
    sha256: 046d40b5179cf4b08da257bfa4bb7579b3c6643e29be582b7af4474755d55d48
    byte_size: 1628
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_centros_educacion_especial_municipio_o_autonomia_indigena/datos.parquet
    sha256: 5092f45d4e52d354823207eaf50e744bf3a80c204474e4fd46227ab79463a3a9
    byte_size: 8328
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/evolucion_matricula_universitaria_total_universidad_sede_sexo/datos.parquet
    sha256: 5d19189d0c7341fa5e3c8547dc3e987b2809f4b6b7519ffeb7b0493d4752af63
    byte_size: 8221
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/evolucion_matricula_universitaria_total_area_grado_sexo/datos.parquet
    sha256: dbb31d4e788c6e179dc00fd4af78b43909621fac209c381893c7da2684bdca05
    byte_size: 6705
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/evolucion_matricula_universitaria_nueva_universidad_sede_sexo/datos.parquet
    sha256: d009e2eb0c79e45cb35df25d9378100dcbf87aa08edcd2f94ba76aba562135ac
    byte_size: 7866
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/evolucion_matricula_universitaria_nueva_area_grado_sexo/datos.parquet
    sha256: 4b0eddd7edee017202c4c11e02adb99010e834b20d3b67e8fc7a16419233a932
    byte_size: 6202
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/evolucion_titulados_universitarios_universidad_sede_sexo/datos.parquet
    sha256: bb6cdd6a22dda094b52887e42b31fbd87b641f7f74c6dfdab9c11fe6d9e31369
    byte_size: 7364
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/evolucion_titulados_universitarios_area_grado_sexo/datos.parquet
    sha256: 916c37e20e8e4b2a1c9982e4cd562ebd9c8fbf4574f47ec429ff5bfe5045fa8c
    byte_size: 6078
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_docentes_universitarios_universidad_sexo/datos.parquet
    sha256: 3d572f2524aea7454f2f92c4e88432cab6a67b2c9fc2c074787f0a38c23f54c8
    byte_size: 5043
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/personal_administrativo_universidad_sexo/datos.parquet
    sha256: 4300cd2dd9b97ff26be854058aad4a69067aa2a8c5905ab6d76529745bdc1e31
    byte_size: 3131
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/matricula_total_nueva_numero_titulados_universidades_privadas/datos.parquet
    sha256: 6abc3f5404adcdd058ab61b662f012b5c54e4a1d1b221060071af5c438728bf5
    byte_size: 2849
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_universidades_privadas_numero_docentes_departamento/datos.parquet
    sha256: 0a81d7803fb4921b32e23b01a4ae5baa4f1b852a9c4de0ce8f9029bf24f8b901
    byte_size: 2461
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/matricula_total_universidades_indigenas_bolivianas_comunitarias/datos.parquet
    sha256: 62d107a25bdbcbe570034beea3028937789771fb571dd2417e8ab404678d377c
    byte_size: 2400
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/matricula_nueva_universidades_indigenas_bolivianas_comunitarias/datos.parquet
    sha256: b95a037a2b3364a2146145a866c4aff626d20ce43c6d713da7685d5e3febb284
    byte_size: 2834
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/estudiantes_egresados_universidades_indigenas_bolivianas_comunitarias/datos.parquet
    sha256: e86ea702277b47ad873e21521ba2298d5bf07094c00f7ce9346a71107210cf9d
    byte_size: 2599
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/estudiantes_titulados_universidades_indigenas_bolivianas_comunitarias/datos.parquet
    sha256: 13679458779583b4f725c199acc21ba14e9b26b3b8e31d5127215257aa4aed8f
    byte_size: 3432
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/docentes_universidades_indigenas_bolivianas_comunitarias/datos.parquet
    sha256: c2a6857861da076ff25684a82d90aa25d00f064cd3c853364842900cb2e8eb2d
    byte_size: 2229
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_beneficiarios_programa_becas_post_grado_departamento_sexo/datos.parquet
    sha256: 3df49ab19651d64709da4169160ce66a74e59abfee74e2a3a02109255861059b
    byte_size: 1872
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_matriculados_institutos_tecnicos_tecnologicos/datos.parquet
    sha256: 53d7c5bb84fb92cfe042c8e94c982fef3a9b87db69f59d3d34a2b14d5d28301c
    byte_size: 2492
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_titulados_institutos_tecnicos_tecnologicos_fiscales/datos.parquet
    sha256: dda10e43dd12c773503890dc8c11bb01edaa869bbd5d960ce2136baad5e39c65
    byte_size: 2781
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_institutos_tecnicos_tecnologicos_fiscales_convenio_numero/datos.parquet
    sha256: 79969e49647db1df2319695fe0a1e651908f7ea9e2a92d4829c8ed72923f2e23
    byte_size: 3576
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/matricula_total_escuelas_superiores_formacion_maestros_unidades__2010_2025/datos.parquet
    sha256: d0ff7d3bd634621cdcb4f793fd5d8204fc06ed548bc88942f87c2e745947f8c5
    byte_size: 3223
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/matricula_total_escuelas_superiores_formacion_maestros_unidades__2010_2025_2/datos.parquet
    sha256: 9686fbcb203892c7e0f80865136dd5882de4907f4a1081a1c2c61c13513d364f
    byte_size: 4854
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/matricula_nueva_escuelas_superiores_formacion_maestros_unidades/datos.parquet
    sha256: 57a8432a8caa1a3c055388668f967834d4133821143eb90d06c8cf4d77af9c95
    byte_size: 2988
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/egresados_escuelas_superiores_formacion_maestros_unidades_academicas/datos.parquet
    sha256: ba9bb78b6ee2b4e8822e3223a15dc64cfebd835bfe2e5b91ca265831f33c986f
    byte_size: 2680
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/docentes_escuelas_superiores_formacion_maestros_unidades_academicas/datos.parquet
    sha256: e77131cd34ce9a7aaf5388c73eff63a9a5a9da3fdf988e7d7d0fd2fce83dde20
    byte_size: 2594
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/escuelas_superiores_formacion_maestros_unidades_academicas/datos.parquet
    sha256: 4e8c5b40383288b7564cb8792026a7cc81ba6d63425f3e32662de533b16df357
    byte_size: 2041
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_matriculados_institutos_formacion_artistica/datos.parquet
    sha256: b720d1ab40141feb6564608392e74fc0f16e575c6eaaee11bc971d49e0c56075
    byte_size: 2207
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/numero_estudiantes_titulados_institutos_formacion_artistica_escuelas/datos.parquet
    sha256: 3a1b0022548266f3cd1bbf49f9e2effe04af233c4d580c13d83c005975faba07
    byte_size: 1921
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/institutos_formacion_artistica_escuelas_bolivianas_interculturales/datos.parquet
    sha256: 527b2534aa52b71bad0a5655da58751d13f90aa87e6947632ff20505a6b5186d
    byte_size: 1934
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/estudiantes_matriculados_escuela_gestion_publica_plurinacional/datos.parquet
    sha256: f4518ec46a1df7798097961077e2248d47f434089f52a1e60734a5c2c630330b
    byte_size: 4773
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/certificados_emitidos_escuela_gestion_publica_plurinacional/datos.parquet
    sha256: 2402876a72b8f80d4ebdacf499ef3d7d7066a1f37f09e611aca8175e7f28fe4d
    byte_size: 2094
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/tasa_alfabetismo_poblacion_15_anos_o_mas_edad_sexo_area_departamento/datos.parquet
    sha256: 03ff782c622c0f11fcacdc5ca67a18b4d983d53d7cc01a7f76544485253781fd
    byte_size: 3345
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/nivel_instruccion_alcanzado_poblacion_19_anos_o_mas_edad_sexo_area/datos.parquet
    sha256: 35d566d1fea54f5e8224b49870a4971a1b4bf700e5e4caa5fa0684507744a60b
    byte_size: 6255
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/nivel_instruccion_alcanzado_poblacion_19_anos_o_mas_edad_sexo/datos.parquet
    sha256: 6998c7455f9a70165aa167a5852cc1b65a2b926c35d36fd101c49ac5528a9512
    byte_size: 12106
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/educacion/anos_promedio_estudio_poblacion_19_anos_o_mas_edad_sexo_area/datos.parquet
    sha256: 130b3d31b8591f61f3699982e3643663755e754767d2f8d447501b73c5e4ecd6
    byte_size: 3018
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
    ref: https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_unidades_educativas_2020
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '2000-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1Y
---

# Educación (`social/educacion`)

Agrupa **104 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **104** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **181,634 filas** en **104 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [social_educacion.datapackage.yaml](social_educacion.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Social](../concepts/area_social.md)

## Cuadros incluidos (104)

- `c03030101` — Principales estadísticas e indicadores educativos (estándar, 1,244 filas, nacional)
- `c03030201` — Alumnos matriculados en el subsistema de educación regular, según departamento, nivel y sexo (estándar, 2,808 filas, departamento)
- `c03030202` — Alumnos matriculados en el subsistema de educación regular, según departamento, nivel y dependencia (estándar, 1,872 filas, departamento)
- `c03030203` — Alumnos matriculados en el subsistema de educación regular, según municipio o autonomía indígena originario campesina (estándar, 8,944 filas, municipio)
- `c03030204` — Tasa de abandono del subsistema de educación regular, según departamento, nivel y sexo (estándar, 3,000 filas, departamento)
- `c03030205` — Tasa de abandono del subsistema de educación regular, según departamento, nivel y dependencia (estándar, 1,999 filas, departamento)
- `c03030206` — Tasa de abandono del subsistema de educación regular, según municipio o autonomía indígena originario campesina (estándar, 8,825 filas, municipio)
- `c03030207` — Tasa de promoción del subsistema de educación regular, según departamento, nivel y sexo (estándar, 3,000 filas, departamento)
- `c03030208` — Tasa de promoción del subsistema de educación regular, según departamento, nivel y dependencia (estándar, 2,000 filas, departamento)
- `c03030209` — Tasa de promoción del subsistema de educación regular, según municipio o autonomía indígena originario campesina (estándar, 8,825 filas, municipio)
- `c03030210` — Tasa de reprobación del subsistema de educación regular, según departamento, nivel y sexo (estándar, 2,250 filas, departamento)
- `c03030211` — Tasa de reprobación en el subsistema de educación regular, según departamento, nivel y dependencia (estándar, 1,500 filas, departamento)
- `c03030212` — Tasa de reprobación del subsistema de educación regular, según municipio o autonomía indígena originario campesina (estándar, 8,825 filas, municipio)
- `c03030213` — Tasa de cobertura neta, según departamento, nivel y sexo (estándar, 1,680 filas, departamento)
- `c03030214` — Tasa de cobertura bruta, según departamento, nivel y sexo (estándar, 1,680 filas, departamento)
- `c03030215` — Tasa de término neta de sexto de primaria, según departamento y sexo (estándar, 390 filas, departamento)
- `c03030216` — Tasa de término bruta de sexto de primaria, según departamento y sexo (estándar, 390 filas, departamento)
- `c03030217` — Tasa de término neta de sexto de secundaria, según departamento y sexo (estándar, 390 filas, departamento)
- `c03030218` — Tasa de término bruta de sexto de secundaria, según departamento y sexo (estándar, 390 filas, departamento)
- `c03030219` — Tasa de asistencia de la población entre 6 y 19 años de edad según sexo, área y departamento (estándar, 504 filas, departamento)
- `c03030220` — Número bachilleres con título técnico - humanístico, según departamento y sexo (estándar, 326 filas, departamento)
- `c03030221` — Número bachilleres con título técnico - humanístico, según departamento y dependencia (estándar, 198 filas, departamento)
- `c03030222` — Porcentaje de bachilleres con título técnico - humanístico, según departamento y sexo (estándar, 330 filas, departamento)
- `c03030223` — Porcentaje de bachilleres con título técnico - humanístico, según departamento y dependencia (estándar, 220 filas, departamento)
- `c03030224` — Número de estudiantes con bachillerato técnico humanístico, según municipio o autonomía indígena originario campesina (estándar, 3,784 filas, municipio)
- `c03030225` — Porcentaje de estudiantes con bachillerato técnico humanístico, según municipio o autonomía indígena originario campesina (estándar, 3,883 filas, municipio)
- `c03030226` — Número de beneficiarios con el diploma de bachiller gratuito, según departamento y sexo (estándar, 483 filas, departamento)
- `c03030227` — Número de beneficiarios con el diploma de bachiller gratuito por dependencia y subsistema, según departamento y dependencia (estándar, 180 filas, departamento)
- `c03030228` — Número de beneficiarios con el diploma de bachiller gratuito, según municipio o autonomía indígena originario campesina (estándar, 1,720 filas, municipio)
- `c03030229` — Número de beneficiarios con el bono al bachiller destacado, según departamento y sexo (estándar, 328 filas, departamento)
- `c03030230` — Número de beneficiarios con el bono al bachiller destacado, según departamento y dependencia (estándar, 360 filas, departamento)
- `c03030231` — Número de beneficiarios con el bono al bachiller destacado, según municipio o autonomía indígena originario campesina (estándar, 3,440 filas, municipio)
- `c03030232` — Personal docente de educación regular, según departamento, nivel y sexo (estándar, 2,808 filas, departamento)
- `c03030233` — Personal docente en educación regular que ejerce en el nivel de acuerdo a su formación (pertinente), según departamento, nivel y sexo (estándar, 2,808 filas, departamento)
- `c03030234` — Personal docente en educación regular, que ejerce en el nivel de acuerdo a su formación (pertinente), según departamento, nivel y sexo (estándar, 3,120 filas, departamento)
- `c03030235` — Personal administrativo en educación regular, según departamento, nivel y sexo (estándar, 2,808 filas, departamento)
- `c03030236` — Personal docente y administrativo en educación regular, según departamento, nivel y sexo (estándar, 2,808 filas, departamento)
- `c03030237` — Personal docente con formación postgradual, según departamento, nivel y sexo (estándar, 2,400 filas, departamento)
- `c03030238` — Personal docente y administrativo formado en el manejo y uso de una lengua originaria, según departamento, nivel y sexo [2000-2025] (estándar, 2,808 filas, departamento)
- `c03030239` — Personal docente y administrativo formado en el manejo y uso de una lengua originaria, según departamento, nivel y sexo [pct] (estándar, 3,120 filas, departamento)
- `c03030240` — Personal docente con formación en bachillerato técnico humanístico, según departamento y sexo [2000-2025] (estándar, 702 filas, departamento)
- `c03030241` — Personal docente con formación en bachillerato técnico humanístico, según departamento y sexo [pct] (estándar, 780 filas, departamento)
- `c03030242` — Número de estudiantes por docente en unidades educativas fiscales, según departamento (estándar, 260 filas, departamento)
- `c03030243` — Unidades educativas del subsistema de educación regular, según departamento y dependencia (estándar, 702 filas, departamento)
- `c03030244` — Unidades educativas del subsistema de educación regular, según departamento y nivel ofertado (estándar, 2,124 filas, departamento)
- `c03030245` — Unidades educativas del subsistema de educación regular, según municipio y territorio indígena originario campesino (estándar, 8,944 filas, municipio)
- `c03030246` — Unidades educativas que ofertan el bachillerato técnico humanistico, según departamento y dependencia [2015_2025] (estándar, 297 filas, departamento)
- `c03030247` — Unidades educativas que ofertan el bachillerato técnico humanistico, según departamento y dependencia [pct__2015_2025] (estándar, 330 filas, departamento)
- `c03030248` — Unidades educativas que ofertan el bachillerato técnico humanistico, según municipio o territorio indígena originario campesino [2015_2025_2] (estándar, 3,786 filas, municipio)
- `c03030249` — Unidades educativas que ofertan el bachillerato técnico humanistico, según municipio o territorio indígena originario campesino [pct__2015_2025_2] (estándar, 3,883 filas, municipio)
- `c03030250` — Número de estudiantes por unidad educativa fiscal, según departamento (estándar, 260 filas, departamento)
- `c03030251` — Número de estudiantes por unidad educativa fiscal, según municipio o territorio indígena originario campesino (estándar, 9,178 filas, municipio)
- `c03030252` — Número de establecimientos educativos, según departamento (estándar, 234 filas, departamento)
- `c03030253` — Número de establecimientos educativos por municipio o territorio indígena originario campesino (estándar, 8,944 filas, municipio)
- `c03030301` — Número de estudiantes en educación alternativa por sexo, según departamento, área y nivel (estándar, 1,728 filas, departamento)
- `c03030302` — Número de estudiantes matriculados en educación alternativa, según municipio o territorio indígena originario campesino (estándar, 2,752 filas, municipio)
- `c03030303` — Docentes de educación alternativa, según departamento (estándar, 351 filas, departamento)
- `c03030304` — Centros de educación alternativa, según departamento y área de formación (estándar, 288 filas, departamento)
- `c03030305` — Número de centros de educación alternativa, según municipio o autonomía indígena originario campesina (estándar, 2,752 filas, municipio)
- `c03030306` — Número de participantes del programa de alfabetización, según departamento y sexo (estándar, 492 filas, departamento)
- `c03030307` — Número de graduados del programa de alfabetización, según departamento y sexo (estándar, 492 filas, departamento)
- `c03030308` — Número de participantes del programa de post-alfabetización, según departamento y sexo (estándar, 459 filas, departamento)
- `c03030309` — Número de graduados de tercero de primaria del programa de post-alfabetización, según departamento y sexo (estándar, 378 filas, departamento)
- `c03030310` — Número de graduados de sexto de primaria del programa de post-alfabetización, según departamento y sexo (estándar, 378 filas, departamento)
- `c03030311` — Número de beneficiarios que recibieron certificación de competencias laborales, según departamento y sexo (estándar, 500 filas, departamento)
- `c03030401` — Número de estudiantes matriculados en educación especial, según departamento área de atención y sexo (estándar, 4,212 filas, departamento)
- `c03030402` — Número de estudiantes matriculados en educación especial, según municipio o autonomía indígena originario campesina (estándar, 4,472 filas, municipio)
- `c03030403` — Docentes de educación especial, según departamento y sexo (estándar, 351 filas, departamento)
- `c03030404` — Centros de educación especial, según departamento (estándar, 117 filas, departamento)
- `c03030405` — Número de centros de educación especial, según municipio o autonomía indígena originario campesina (estándar, 4,472 filas, municipio)
- `c03030501` — Evolución de la matrícula universitaria total según universidad, sede y sexo (estándar, 1,275 filas, nacional)
- `c03030502` — Evolución de la matrícula universitaria total según área, grado y sexo (estándar, 825 filas, nacional)
- `c03030503` — Evolución de la matrícula universitaria nueva según universidad, sede y sexo (estándar, 1,275 filas, nacional)
- `c03030504` — Evolución de la matrícula universitaria nueva según área, grado y sexo (estándar, 825 filas, nacional)
- `c03030505` — Evolución de titulados universitarios según universidad, sede y sexo (estándar, 1,275 filas, nacional)
- `c03030506` — Evolución de titulados universitarios, según área, grado y sexo (estándar, 825 filas, nacional)
- `c03030507` — Número de docentes universitarios, según universidad y sexo (estándar, 1,080 filas, nacional)
- `c03030508` — Personal administrativo, según universidad y sexo (estándar, 360 filas, nacional)
- `c03030509` — Matrícula total nueva y número de titulados en universidades privadas, por departamento (estándar, 432 filas, departamento)
- `c03030510` — Número de universidades privadas y número de docentes, por departamento (estándar, 160 filas, departamento)
- `c03030511` — Matricula total en universidades indígenas bolivianas comunitarias interculturales productivas (UNIBOL), según universidad y sexo (estándar, 204 filas, nacional)
- `c03030512` — Matricula nueva en universidades indígenas bolivianas comunitarias interculturales productivas (UNIBOL), según universidad y sexo (estándar, 204 filas, nacional)
- `c03030513` — Estudiantes egresados de universidades indígenas bolivianas comunitarias interculturales productivas (UNIBOL), según universidad y sexo (estándar, 144 filas, nacional)
- `c03030514` — Estudiantes titulados en universidades indígenas bolivianas comunitarias interculturales productivas (UNIBOL), según universidad, nivel y sexo (estándar, 432 filas, nacional)
- `c03030515` — Docentes en universidades indígenas bolivianas comunitarias interculturales productivas (UNIBOL), según universidad y sexo (estándar, 204 filas, nacional)
- `c03030516` — Número de beneficiarios del programa de becas de post-grado, según departamento y sexo (estándar, 135 filas, departamento)
- `c03030517` — Número de estudiantes matriculados en institutos técnicos tecnológicos fiscales y de convenio, según departamento (estándar, 234 filas, departamento)
- `c03030518` — Número de estudiantes titulados de institutos técnicos tecnológicos fiscales y de convenio, según departamento, sexo y nivel (estándar, 243 filas, departamento)
- `c03030519` — Número de institutos técnicos tecnológicos fiscales y de convenio y número de docentes, según departamento (estándar, 473 filas, departamento)
- `c03030520` — Matricula total en escuelas superiores de formación de maestros y unidades académicas, según municipio de ubicación [2010_2025] (estándar, 432 filas, municipio)
- `c03030521` — Matricula total en escuelas superiores de formación de maestros y unidades académicas, según municipio de ubicación [2010_2025_2] (estándar, 864 filas, municipio)
- `c03030522` — Matricula nueva en escuelas superiores de formación de maestros y unidades académicas, según departamento (estándar, 432 filas, departamento)
- `c03030523` — Egresados de las escuelas superiores de formación de maestros y unidades académicas, según departamento y sexo (estándar, 324 filas, departamento)
- `c03030524` — Docentes en escuelas superiores de formación de maestros y unidades académicas, según departamento (estándar, 432 filas, departamento)
- `c03030525` — Escuelas superiores de formación de maestros y unidades académicas, según departamento (estándar, 432 filas, departamento)
- `c03030526` — Número de estudiantes matriculados en institutos de formación artística y escuelas bolivianas interculturales, por sexo según departamento (estándar, 81 filas, departamento)
- `c03030527` — Número de estudiantes titulados de institutos de formación artística y escuelas bolivianas interculturales, según departamento (estándar, 108 filas, departamento)
- `c03030528` — Institutos de formación artística y escuelas bolivianas interculturales y docentes, según departamento (estándar, 108 filas, departamento)
- `c03030529` — Estudiantes matriculados en la escuela de gestión pública plurinacional, según departamento, sexo, modalidad y evento de capacitación (estándar, 330 filas, departamento)
- `c03030530` — Certificados emitidos por la escuela de gestión pública plurinacional, según departamento (estándar, 100 filas, departamento)
- `c03030601` — Tasa de alfabetismo en la población de 15 años o más de edad segun sexo, área y departamento (estándar, 540 filas, departamento)
- `c03030602` — Nivel de instrucción alcanzado por la población de 19 años o más de edad segun sexo y área (estándar, 810 filas, nacional)
- `c03030603` — Nivel de instrucción alcanzado por la población de 19 años o más de edad según sexo y departamento (estándar, 2,430 filas, departamento)
- `c03030604` — Años promedio de estudio de la población de 19 años o más de edad segun sexo, área y departamento (estándar, 540 filas, departamento)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
