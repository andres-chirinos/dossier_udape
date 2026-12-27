---
type: Dataset
title: Empleo y Salarios (social)
description: 'Conjunto de 55 cuadros UDAPE de la subárea empleo_y_salarios (social): 54 estándar y 1 con modelo
  contable, sumando 109,676 filas en 56 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- social
- empleo_y_salarios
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
  - path: /datasets/social_empleo_y_salarios.datapackage.yaml
    sha256: 1f6dd43cb9b63d763202d955d36c341132251901f921c3499312a0e12a14f5ac
    byte_size: 82345
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_estimada_10_anos_o_mas_area_geografica_condicion_actividad/anual.parquet
    sha256: e8d49bed6067ca6d027efab8ba1c8f97f183635efaae065b0ce66ac7388f21af
    byte_size: 6613
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_estimada_10_anos_o_mas_area_geografica_condicion_actividad/trimestral.parquet
    sha256: 851aa30e4d4edd4046caac4e4118cad0023e713fada016f2beebcc9d6de6e5fa
    byte_size: 12172
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/indicadores_empleo_poblacion_10_anos_o_mas_area_geografica_sexo/datos.parquet
    sha256: 6a435a31271b46158f997cd4aea798c836e20e3e24ef9191c6a70624ebbfa2d5
    byte_size: 11243
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/indicadores_empleo_poblacion_10_anos_o_mas_area_geografica_condicion/datos.parquet
    sha256: e513023b9ad1a3dfe01856c79c17671c72f856066cc9dd8995a32e67a98a2f74
    byte_size: 11988
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_area_geografica_actividad_economica/datos.parquet
    sha256: 02b815e16f401e76a494d6569cf6168ee3d9609b892516ad084acd92098e6f7e
    byte_size: 11526
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_area_geografica_grupo_ocupacional_sexo/datos.parquet
    sha256: e8fb54be9063a3d83ce661b4359383ab8f897de13aa033f88e4173a3f8185ae8
    byte_size: 11224
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_area_geografica_categoria_ocupacional/datos.parquet
    sha256: 64afb82f8eac3b9181972096bf09b2fb6a7d029a96828ceac55f0428c116b01b
    byte_size: 9524
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_area_geografica_sexo_tipo/datos.parquet
    sha256: fa45ba1783ce755efffb176f0a0e88b27b5824d63f833e86a1b90987854f537f
    byte_size: 6415
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_urbana_10_anos_mas_sexo_condicion_empleo/datos.parquet
    sha256: 2aad25f3be8bee829f5938dce99d78a6b0ddc324bc9ce2eb9b6e2101c74ba5f7
    byte_size: 6959
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/indicadores_empleo_poblacion_10_anos_o_mas_sexo_ciudades_capitales/datos.parquet
    sha256: 75e588308ace77318a5da4f98e601769f40d3cde8df3458de908af41d34e2777
    byte_size: 5663
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_actividad_economica_ciudades_capitales/datos.parquet
    sha256: 86fac7c5b97e8af43a833878fb7c34d7e7a78960eb596df5d85c5de0bb3ae0d5
    byte_size: 4416
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_sexo_sectores_mercado_trabajo_ciudades/datos.parquet
    sha256: cda515cdb7d68be0ac1be7537adfb0690c4b2f035921d92f9e1b0fd8efffed1d
    byte_size: 7082
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_sexo_situacion_empleo_ciudades/datos.parquet
    sha256: 69b6bc5ad03398338c18ebcdb5db7f67b3a7af5f4bed2b7f57927cc3887db070
    byte_size: 6618
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_14_anos_o_mas_tipo_administracion_unidad_economica/datos.parquet
    sha256: 0def8db75f99c712b2f37eb0d0ea03ecc1a2f4c528d0dd9d576acc59489a0e95
    byte_size: 3863
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/horas_promedio_trabajadas_semana_referencia_poblacion_ocupada_10_anos/datos.parquet
    sha256: 96bcf184109e5220a313340805b1749800a71c65b7ac1a7164be1d4254ba30aa
    byte_size: 3182
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_que_tiene_actividad_secundaria/datos.parquet
    sha256: a560b8f9b3dd51deaf26689df71655bd42006756d174dad6dbb2c35df1c5750c
    byte_size: 4151
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/condicion_actividad_poblacion_10_anos_o_mas_sexo_trimestre_ciudades__miles_personas_pct/datos.parquet
    sha256: c022d9eb33a381b79354bb88f1a70de5522f00febccf91255d61ae52ed06e365
    byte_size: 9033
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/condicion_actividad_poblacion_10_anos_o_mas_sexo_trimestre_ciudades__pct/datos.parquet
    sha256: 7ece3220bb5b0650c3a4d71a9dff74ba4f5c1358ade6ce47574c85342c7e56ea
    byte_size: 6345
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/condicion_actividad_poblacion_10_anos_o_mas_ciudades_eje_troncal/datos.parquet
    sha256: 4e7243cb54188adc626538d8fbf8b267f7b5d15b06aa18897487c2ef45bcc914
    byte_size: 7772
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_sexo_situacion_empleo_actividad/datos.parquet
    sha256: ff125b324c7983a05baed3cdd203ffa5f8bb325193c432af04a077e3fa5432bd
    byte_size: 5403
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_sexo_rangos_edad_trimestre_ciudades/datos.parquet
    sha256: c242e9bdd1831a470bf5b98865f556325016cf3372c80764f3ad905eb8fef49c
    byte_size: 5287
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_sexo_condicion_analfabetismo_trimestre/datos.parquet
    sha256: 7ee2bf79434df1df620461b652bca4ffe5388577495379f3aebd8769319a2001
    byte_size: 4020
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_sexo_nivel_educacion_trimestre/datos.parquet
    sha256: e8e5715dea3da9f45d0412704e918e0ad1f2996202391d508bb1ee33bb1407b1
    byte_size: 5548
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_sexo_actividad_economica_actividad/datos.parquet
    sha256: 8ca42aeb2d646e1ba218c1b50a3cb2c45e6142aab38130559a4576adebc022bb
    byte_size: 6468
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_ocupada_10_anos_o_mas_sexo_grupo_ocupacional_trimestre/datos.parquet
    sha256: f2176d679cb0a492a04043885cb94e006002caddd90b525a38632c0db6118af1
    byte_size: 6481
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_desocupada_cesante_10_anos_o_mas_sexo_situacion_ultimo/datos.parquet
    sha256: fbab7d2f90d5602a0a6340e2471328ffd332198f3820234cd9215f73d7d2a5f0
    byte_size: 2690
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_desocupada_10_anos_mas_sexo_rangos_edad_trimestre_ciudades/datos.parquet
    sha256: 83afbe3d7bf65d054d14a3a891e9401d36000b9346bcabde491e1ddf04da3e0f
    byte_size: 5103
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_desocupada_10_anos_o_mas_sexo_condicion_analfabetismo/datos.parquet
    sha256: 0a42ea2e4f1711f4d8e9b22a049e9d0fa6c8d31a6d026f2e31a5679d25706b5d
    byte_size: 3459
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_desocupada_10_anos_mas_sexo_nivel_educacion_trimestre/datos.parquet
    sha256: b23e833458d897ff26962f2709eeb623942826f114d852c92bc6bbe1ade97b4a
    byte_size: 5164
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_desocupada_cesante_10_anos_mas_sexo_sector_economico_ultimo/datos.parquet
    sha256: f17aef35d045d2226d04eafc192842ffab8770834c0ca8d3f5cb8d90f0abd2f5
    byte_size: 6037
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_desocupada_cesante_10_anos_mas_sexo_grupo_ocupacional_ultimo/datos.parquet
    sha256: a89555545f350b98bcc9835b963f7c75be344114e49d4dcbc870b75758a8b39e
    byte_size: 5953
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_desocupada_10_anos_o_mas_sexo_tiempo_busqueda_un_empleo/datos.parquet
    sha256: 726804aaeffe5be5d23b2d2c20502e556a03750f508eb7e2c25337d3966f112e
    byte_size: 5268
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/salario_minimo_nacional_ano/datos.parquet
    sha256: 8bbf98938170d8629ed604b8ab92e951689c39e3ee15b79bcefc8127fe197d32
    byte_size: 2887
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/indice_salarios_medios_nominales_reales_trimestre/datos.parquet
    sha256: f9d3c1d7c8a90473fd30a6b8bc8aec7745b9e2da9627fb1dc7f5fb3f4e6fbc68
    byte_size: 6803
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/salario_remuneracion_media_nominal_sector_publico_grupo_institucional/datos.parquet
    sha256: 05d387593010704dc408d39b124e4dee028a5897eee330decc5998a56828d6e7
    byte_size: 12156
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/salario_remuneracion_media_nominal_sector_privado_actividad_economica/datos.parquet
    sha256: 202ce95acefbd2305e905ebb193710cdad104dc485e496ca1172b58bc9ee2e5d
    byte_size: 26501
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/salario_remuneracion_media_real_sector_publico_grupo_institucional/datos.parquet
    sha256: 21d7f3559e2b8cd4a05d9725b364f8976b2b35c2732cbc99f7af14e0f9df493a
    byte_size: 12379
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/salario_remuneracion_media_real_sector_privado_actividad_economica/datos.parquet
    sha256: 69b85dcc8e6611dc5354f7fed805f8fe95bbcde434b68f16e8724b5dd151a652
    byte_size: 24611
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/indice_empleo_sector_publico_grupo_institucional/datos.parquet
    sha256: 5d1062f0dd8e86b4864cc6afba634de80598385756b66611ba3292ef75f09fc2
    byte_size: 5448
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/indice_empleo_sector_privado_rama_actividad/datos.parquet
    sha256: fc41b776f0eb0f89745b2c1ecb7f7a5796d6a94cf7ecb1e0ad484b75d7be8866
    byte_size: 12297
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_departamento/datos.parquet
    sha256: 1045a5ee6a61b55a7b316b0771fac4e3a51dc711e046d1755db9bd8cef8fe164
    byte_size: 1858
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_tipo_societario/datos.parquet
    sha256: 200e63f50c16a0dca42000922dbcd91f8c93474f49d37ca628a7e5e1316d9eb5
    byte_size: 2132
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/numero_nuevas_empresas_registradas_actividad_economica/datos.parquet
    sha256: 24fb0bf1745bc494f28d761235c345dabf575343ede420a35364a2c0b9cd16ad
    byte_size: 3363
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/oferta_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2006_2025/datos.parquet
    sha256: 47a2138aad4a86ff9aa1084586aaff98ba9abb32dbb5ef5c27cdfae622949540
    byte_size: 8202
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/oferta_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2006_2025_2/datos.parquet
    sha256: 1535921f07de9832f9749007fdefd7152e356108b7844e6217e9f69746549d22
    byte_size: 8165
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/oferta_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2006_2025_3/datos.parquet
    sha256: 977d9746df895904f494d39d54668f84a3dea1eafe2b36378ea55b0abde95ed5
    byte_size: 7884
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/pretension_salarial_promedio_mensual_oferta_laboral_registrada/datos.parquet
    sha256: aef67827bb39e4e5044916e3e9a7626f9591880e9a00cdab8779a7267dd5f22f
    byte_size: 12310
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/demanda_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2008_2025/datos.parquet
    sha256: 7833ad239833c680b1a4006afe72793c64d8985e2b0b8024071c9bf1d14541f6
    byte_size: 6638
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/demanda_laboral_registrada_ministerio_trabajo_empleo_prevision_social__2006_2025/datos.parquet
    sha256: c05169481b36a6360980404a6fce369e7c149ff9dc98bceef90ddd6234d128ad
    byte_size: 3123
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/salario_promedio_mensual_ofrecido_demanda_laboral_registrada/datos.parquet
    sha256: c5dcea577416437e52c9be941a25eec2a6f694e1a54aa44097d0ac90baa3d5ef
    byte_size: 10051
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/numero_empresas_registradas_ministerio_trabajo_empleo_prevision_social/datos.parquet
    sha256: c494fc2577402ff5cb5d1417b047446111c89e342b1c490cf9b4af28a055a1d9
    byte_size: 7022
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/numero_accidentes_trabajo_reportados_ministerio_trabajo_empleo/datos.parquet
    sha256: 3667a144d8ee44b7712ea675182c5d7c6df1c60554e93af779a0785bb27d74f8
    byte_size: 6789
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_5_17_anos_que_realizan_una_actividad_laboral_o_trabajo/datos.parquet
    sha256: 58ed8f53051da2a8e6cca4ced236d7514cb0ebb770525fe08595a7602d5740cf
    byte_size: 2477
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/condicion_actividad_poblacion_5_17_anos_ano_area_sexo/datos.parquet
    sha256: 63504bd82ab42778a9e770829f7d44ee661e13ec576628d8e2aec82f7587d979
    byte_size: 3369
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_5_17_anos_que_trabaja_o_tiene_actividad_laboral_ano_area/datos.parquet
    sha256: ccbab533c2a6fafac69f1e9af2b6766bf563bb2dc1a973e52c9405ab1949cfd8
    byte_size: 3140
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/empleo_y_salarios/poblacion_5_17_anos_que_estudia_trabaja_o_tiene_actividad_laboral_o/datos.parquet
    sha256: 65030704535d629798d577275d30c830d780cfcd26cc3fb13e636999109c6499
    byte_size: 2239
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
      start: '1989-01-01'
      end: '2026-12-31'
      accrual_periodicity: P1M
---

# Empleo y Salarios (`social/empleo_y_salarios`)

Agrupa **55 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **54** cuadros jerárquicos estándar y **1** cuadro con modelo contable, con **109,676 filas** en **56 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [social_empleo_y_salarios.datapackage.yaml](social_empleo_y_salarios.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Social](../concepts/area_social.md)

## Cuadros incluidos (55)

- `c03020101` — Población estimada de 10 años o más por área geográfica según condición de actividad y sexo (modelo, 5,445 filas, nacional)
- `c03020102` — Indicadores de empleo de la población de 10 años o más, por área geográfica según sexo (estándar, 3,591 filas, nacional)
- `c03020103` — Indicadores de empleo de la población de 10 años o más, por área geográfica según condición étnico lingüística (estándar, 3,465 filas, nacional)
- `c03020104` — Población ocupada de 10 años o más, por área geográfica según actividad económica y sexo (estándar, 5,535 filas, nacional)
- `c03020105` — Población ocupada de 10 años o más por área geográfica, según grupo ocupacional y sexo (estándar, 5,535 filas, nacional)
- `c03020106` — Población ocupada de 10 años o más, por área geográfica según categoría ocupacional y sexo (estándar, 3,330 filas, nacional)
- `c03020107` — Población ocupada de 10 años o más, por área geográfica según sexo y tipo de administración de la unidad económica (estándar, 1,539 filas, nacional)
- `c03020108` — Población ocupada urbana de 10 años y más, según sexo y condición de empleo (estándar, 1,332 filas, nacional)
- `c03020109` — Indicadores de empleo de la población de 10 años o más, según sexo en ciudades capitales (estándar, 1,200 filas, ciudad)
- `c03020110` — Población ocupada de 10 años o más por actividad económica en ciudades capitales (estándar, 692 filas, ciudad)
- `c03020111` — Población ocupada de 10 años o más, según sexo y sectores del mercado de trabajo en ciudades capitales (estándar, 1,848 filas, ciudad)
- `c03020112` — Población ocupada de 10 años o más, según sexo y situación en el empleo en ciudades capitales (estándar, 1,536 filas, ciudad)
- `c03020113` — Población ocupada de 14 años o más, según tipo de administración de la unidad económica en ciudades capitales (estándar, 204 filas, ciudad)
- `c03020114` — Horas promedio trabajadas en la semana de referencia por la población ocupada de 10 años o más, según sexo en ciudades capitales (estándar, 192 filas, ciudad)
- `c03020115` — Población ocupada de 10 años o más, que tiene actividad secundaria, según situación en el empleo de la actividad principal en ciudades capitales (estándar, 472 filas, ciudad)
- `c03020116` — Condición de actividad de la población de 10 años o más, según sexo por trimestre en ciudades capitales [miles_personas_pct] (estándar, 1,830 filas, ciudad)
- `c03020117` — Condición de actividad de la población de 10 años o más, según sexo por trimestre en ciudades capitales [pct] (estándar, 1,200 filas, ciudad)
- `c03020118` — Condición de actividad de la población de 10 años o más, según ciudades del eje troncal por trimestre (estándar, 1,203 filas, departamento)
- `c03020119` — Población ocupada de 10 años o más, según sexo y situación en el empleo de su actividad principal por trimestre en ciudades capitales (estándar, 960 filas, ciudad)
- `c03020120` — Población ocupada de 10 años o más, según sexo y rangos de edad por trimestre en ciudades capitales (estándar, 1,320 filas, ciudad)
- `c03020121` — Población ocupada de 10 años o más, según sexo y condición de analfabetismo por trimestre en ciudades capitales (estándar, 450 filas, ciudad)
- `c03020122` — Población ocupada de 10 años o más, según sexo y nivel de educación por trimestre en ciudades capitales (estándar, 1,200 filas, ciudad)
- `c03020123` — Población ocupada de 10 años o más, según sexo y actividad económica en su actividad principal por trimestre en ciudades capitales (estándar, 1,650 filas, ciudad)
- `c03020124` — Población ocupada de 10 años o más, según sexo y grupo ocupacional por trimestre en ciudades capitales (estándar, 1,800 filas, ciudad)
- `c03020125` — Población desocupada cesante de 10 años o más, según sexo y situación del último empleo por trimestre en ciudades capitales (estándar, 240 filas, ciudad)
- `c03020126` — Población desocupada de 10 años y más, según sexo y rangos de edad por trimestre en ciudades capitales (estándar, 1,200 filas, ciudad)
- `c03020127` — Población desocupada de 10 años o más, según sexo y condición de analfabetismo por trimestre en ciudades capitales (estándar, 450 filas, ciudad)
- `c03020128` — Población desocupada de 10 años y más, según sexo y nivel de educación por trimestre en ciudades capitales (estándar, 1,170 filas, ciudad)
- `c03020129` — Población desocupada cesante de 10 años y más, según sexo y sector económico del último empleo por trimestre en ciudades capitales (estándar, 1,650 filas, ciudad)
- `c03020130` — Población desocupada cesante de 10 años y más, según sexo y grupo ocupacional del último empleo por trimestre en ciudades capitales (estándar, 1,800 filas, ciudad)
- `c03020131` — Población desocupada de 10 años o más, según sexo y tiempo de búsqueda de un empleo por trimestre en ciudades capitales (estándar, 1,200 filas, ciudad)
- `c03020201` — Salario mínimo nacional por año (estándar, 36 filas, nacional)
- `c03020202` — Índice de salarios medios nominales y reales por trimestre (estándar, 1,110 filas, nacional)
- `c03020203` — Salario y remuneración media nominal del sector público según grupo institucional (estándar, 2,700 filas, nacional)
- `c03020204` — Salario y remuneración media nominal del sector privado según actividad económica (estándar, 8,580 filas, nacional)
- `c03020205` — Salario y remuneración media real del sector público según grupo institucional (estándar, 2,700 filas, nacional)
- `c03020206` — Salario y remuneración media real del sector privado según actividad económica (estándar, 8,580 filas, nacional)
- `c03020207` — Índice de empleo del sector público según grupo institucional (estándar, 1,350 filas, nacional)
- `c03020208` — Índice de empleo del sector privado según rama de actividad (estándar, 4,290 filas, nacional)
- `c03020301` — Número de nuevas empresas registradas según departamento (estándar, 189 filas, departamento)
- `c03020302` — Número de nuevas empresas registradas según tipo societario (estándar, 215 filas, nacional)
- `c03020303` — Número de nuevas empresas registradas según actividad económica (estándar, 380 filas, nacional)
- `c03020401` — Oferta laboral registrada en el ministerio de trabajo, empleo y previsión social, por sexo, según departamento y trimestre (estándar, 2,682 filas, departamento)
- `c03020402` — Oferta laboral registrada en el ministerio de trabajo, empleo y previsión social, según sexo y grupo ocupacional por trimestre (estándar, 2,752 filas, nacional)
- `c03020403` — Oferta laboral registrada en el ministerio de trabajo, empleo y previsión social, según sexo y rango de edad por trimestre (estándar, 2,760 filas, nacional)
- `c03020404` — Pretensión salarial (promedio mensual) de la oferta laboral registrada en el ministerio de trabajo, empleo y previsión social, según sexo y grupo ocupacional por trimestre (estándar, 2,745 filas, nacional)
- `c03020405` — Demanda laboral registrada en el ministerio de trabajo, empleo y previsión social, según sexo y departamento por trimestre (estándar, 3,216 filas, departamento)
- `c03020406` — Demanda laboral registrada en el ministerio de trabajo, empleo y previsión social, según sexo y grupo ocupacional por trimestre (estándar, 734 filas, nacional)
- `c03020407` — Salario promedio mensual ofrecido por la demanda laboral registrada en el ministerio de trabajo, empleo y previsión social, según sexo y grupo ocupacional por trimestre (estándar, 3,668 filas, nacional)
- `c03020408` — Número de empresas registradas en el ministerio de trabajo, empleo y previsión social, por actividad económica según año y departamento (estándar, 2,910 filas, departamento)
- `c03020409` — Número de accidentes de trabajo reportados al ministerio de trabajo, empleo y previsión social, por gestión y sexo según departamento y trimestre (estándar, 2,426 filas, departamento)
- `c03020501` — Población de 5 a 17 años que realizan una actividad laboral o trabajo peligroso, prohibido e insalubre, por año según área y sexo (estándar, 72 filas, nacional)
- `c03020502` — Condición de actividad de la población de 5 a 17 años, por año y área según sexo (estándar, 126 filas, nacional)
- `c03020503` — Población de 5 a 17 años que trabaja o tiene actividad laboral, por año y área según sexo (estándar, 144 filas, nacional)
- `c03020504` — Población de 5 a 17 años que estudia, trabaja o tiene actividad laboral o realiza tareas del hogar, por año y área según sexo (estándar, 72 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
