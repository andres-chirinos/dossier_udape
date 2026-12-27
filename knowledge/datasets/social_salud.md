---
type: Dataset
title: Salud (social)
description: 'Conjunto de 54 cuadros UDAPE de la subárea salud (social): 52 estándar y 2 con modelo contable, sumando
  171,175 filas en 54 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- social
- salud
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
  - path: /datasets/social_salud.datapackage.yaml
    sha256: ec1a0b57dadb32487eb6e6cf56b0a94962c39176ef189c47cf75377340bcc17d
    byte_size: 77914
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/indicadores_salud/datos.parquet
    sha256: 4a8766a94d6ed3b683a51c8cfa7b7783330cce689052f283a4759fb751cb8563
    byte_size: 6187
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/establecimientos_salud_nivel_atencion_bancos_sandre_centros_medicina/datos.parquet
    sha256: 958fa20032eebaf02c4b5cc645c7cf2aafd481fc699411885ac9346cff0dceb4
    byte_size: 3832
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/recursos_humanos_subsector_publico_salud_departamento/datos.parquet
    sha256: 030cb4aadb809342e8e51f844955bb1f662eca0c102ee9557ebaddb782465fad
    byte_size: 5025
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_prestaciones_o_servicios_salud_costos_mismas_departamento/datos.parquet
    sha256: 972f8d9f02be45f7bc3547b7a2dd1e6357ba6ec9a5ec052d875be4cb8f326fc7
    byte_size: 3817
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_prestaciones_o_servicios_salud_costos_mismas_nivel_atencion/datos.parquet
    sha256: f99b4dbb356436a2575b24f2cc115a0044856e1c584ba063f556031987ac56ac
    byte_size: 7177
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/programa_safci_mi_salud_numero_atenciones_realizadas_lugar_atencion/atenciones.parquet
    sha256: 48c5ef368ac1bf5158fbcd4ff0575d83a7522503958823742c12a9fae06d0bf7
    byte_size: 3915
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_prestaciones_sumi_subsector_nivel_atencion/datos.parquet
    sha256: c2a2f73ddccd1ac92ba4fc5c2cbc687608cb4fa99d2de2d0e7c16356e8c46867
    byte_size: 4109
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/afiliados_presupuesto_ejecutado_seguro_salud_para_adulto_mayor_sspam/datos.parquet
    sha256: a7e5657f6bc393a0dc22b75f3f45a1eac38a01a66fa93c08fc85f9312c5e86eb
    byte_size: 2813
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/indicadores_demografia_salud_nutricion/indicadores.parquet
    sha256: 9f75805309ec970fb0ceae4e3f27b8cf584bc27a2cbdffef37e17722b8bfd128
    byte_size: 2539
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_consultas_externas_subsector_departamento/datos.parquet
    sha256: 55a37d4942b701408bab4a465934cf2cea36c67a73c3528cae6966d289c298a1
    byte_size: 9251
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/acciones_programa_nacional_salud_oral_departamento/datos.parquet
    sha256: bb9c74f22ef87baff48985c0f4c7b17f611aa2b74b04faa5a6e8f0c798e60a60
    byte_size: 3716
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_atenciones_consultas_externas_realizadas_telesalud_departamento/datos.parquet
    sha256: 20810cdcb7d9cf57a368bf415ababc54d3d05f0bcf9ccf07a63c892fbccd187c
    byte_size: 3628
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_prestadores_servicios_medicina_tradicional_ancestral/datos.parquet
    sha256: 199d771e1e7592d0a5939b61de429cf3ccb4daf14f1169ac3cd7066baed4ef4f
    byte_size: 3047
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_prestadores_medicina_tradicional_registrados_acreditados/datos.parquet
    sha256: 8b13b08786490ea5a497fa744abe383298bd1dcc893048cf06fdb0ffe032a7b9
    byte_size: 2346
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/razon_mortalidad_materna_departamento/datos.parquet
    sha256: dce1f5269a53d11e702ac41a9be6d548f054c8286bbeb7690bea4e838b7f5abe
    byte_size: 1454
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_casos_rabia_canina_rabia_humana_departamento/datos.parquet
    sha256: b67f8a49a862a752594c4c1c1878df1c14cac94f59333d81a62e0ce7d452b227
    byte_size: 2461
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_mujeres_embarazadas_que_hicieron_cuarto_control_prenatal_numero/datos.parquet
    sha256: a649d44f307b0b042f2fae13722bca2e7bfc6436e65fd3792dee0288e542e425
    byte_size: 5899
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_vacunas_aplicadas_ninas_os_menores_un_ano_departamento/datos.parquet
    sha256: d48a543aa69fc12b855b07ed4cf34f394d348db4d91010e80e8ac2749fbdc18b
    byte_size: 6822
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/mujeres_embarazadas_que_hicieron_cuarto_control_prenatal_municipio/datos.parquet
    sha256: bb9d7a84c46a1ef130f9e0e7cbe03ef14b3b77715df501d2ad163fac86d19ce9
    byte_size: 18203
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/cobertura_cuarto_control_prenatal_municipio_autonomia_indigena/datos.parquet
    sha256: ced9465f78246060629b860e7ea2ca042ba2b6e918f1049522280ae59b2cefef
    byte_size: 20663
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/partos_atendidos_institucionalmente_servicios_salud_domicilio/datos.parquet
    sha256: 215495a9e435b4dd8594f81a6db73d10d14c5ee6746abe5f7af6657530dece53
    byte_size: 18359
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/cobertura_partos_atentidos_institucionalmente_municipio_autonomia/datos.parquet
    sha256: 21eb02c56585ebec8e483daafad774b536bfb708b9347e109872625fa521b8b9
    byte_size: 22304
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/vacuna_pentavalente_3ra_dosis_aplicadas_menores_1_ano_municipio/datos.parquet
    sha256: 4564f8b75c1bf4f9f9e0470f6f10cca94ba03c2f5b89f77ae0e16221a7780d51
    byte_size: 18638
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/cobertura_vacuna_pentavalente_3ra_dosis_ninas_ninos_menores_1_ano/datos.parquet
    sha256: c3f7f6ea23eb1f29dc6d3bc1a4f5c32fe8469bf64db47bfd9a65fa4d413f7996
    byte_size: 22476
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/vacuna_bcg_aplicada_menores_1_ano_municipio_autonomia_indigena/datos.parquet
    sha256: 119878a506dc2f4bc8397e3017210321bbfbc8d4ac59b0f23ff56f57aeba68c3
    byte_size: 18648
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/cobertura_vacuna_bcg_ninas_ninos_menores_1_ano_municipio_autonomia/datos.parquet
    sha256: ca8550c01cc1767232a54d97128b2fa35ab39c74f8afa361075226cc0829239f
    byte_size: 17283
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/vacuna_antipoliomielitis_3ra_dosis_aplicadas_menores_1_ano_municipio/datos.parquet
    sha256: 3b5ab3f919925fefddc2a1c1cf9e1aad80383a6b431c1fb85f2b32eb3a7c548e
    byte_size: 18660
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/cobertura_vacuna_antipoliomielitis_3ra_dosis_aplicadas_menores_1_ano/datos.parquet
    sha256: 3fc00487a823f0ec61632010a2ee6c9605cc447946d0745141f53e858fc4841b
    byte_size: 17084
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/cobertura_atencion_neumonias_menores_1_ano_municipio_autonomia/datos.parquet
    sha256: cd9215370dd5ec5f039bdc40c302e940bc8b25c76fbe267e29dda1edc3e9d507
    byte_size: 17435
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/vacuna_antiamarilica_aplicada_poblacion_1_ano_municipio_autonomia/datos.parquet
    sha256: c219cbe720de55e53f9f7bdda84ab8c4b5b18ddd97a12838285631cb3eaf5aa1
    byte_size: 13113
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/cobertura_vacuna_antiamarilica_ninas_ninos_1_ano_municipio_autonomia/datos.parquet
    sha256: 01a9825df02d2e95cddf5ab3430aa13b40b02b3d5845a938afbe96c8c7e35a5f
    byte_size: 14352
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/vacuna_contra_sarampion_aplicada_poblacion_1_ano_municipio_autonomia/datos.parquet
    sha256: 57ec5067f2ff99e244b6365ac9a6f6effa58991ae6a3a1b0c0e9c289be20a4a7
    byte_size: 16870
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/cobertura_vacuna_contra_sarampion_ninas_ninos_1_ano_municipio/datos.parquet
    sha256: 0cd66f7257dc7f1e7c0038771281e5bcc1b0463febb3535cd98b05249f917266
    byte_size: 18753
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/notificacion_resultados_tratamiento_casos_tuberculosis_pulmonar/datos.parquet
    sha256: f2c1cde7b716fc804260c7629714288a7acf7d062cd4ef1d286c6e3c6667fc58
    byte_size: 5426
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/porcentaje_pacientes_curados_tuberculosis_pulmonar_extrapulmonar/datos.parquet
    sha256: 55446d4f0700f793eccbabfa5f4d0217402b9dea0887bf7f90f1f427af758ca0
    byte_size: 3069
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_casos_prevalencia_vih_sida_vih_sida/datos.parquet
    sha256: 4553256b2f6c921d9287def0448689d7a6cd388cc39ed969c701c013fa7427e7
    byte_size: 3091
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/casos_positivos_malaria_e_indice_parasitosis_anual_departamento/datos.parquet
    sha256: 50e94cda51068491626fa57d47c90aff117b7514a93c5ce22a3708496a066821
    byte_size: 3317
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/evaluacion_entomologica_programa_nacional_chagas_departamento/datos.parquet
    sha256: 08a3c5c19a13dd950513a47dd80c503c75d5a531b7add2227eb96a6f48a3912a
    byte_size: 6001
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_casos_leishmaniasis_departamento/datos.parquet
    sha256: 550893cf6a7a409bb82f38a4c12910ec76b868a743f57df09d58d5dc44389a88
    byte_size: 2000
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/tasa_infestacion_chagas_municipio_autonomia_indigena_originario/datos.parquet
    sha256: 2df20482544b9251ea49031904453364a20fa7ecfbd89e3528ab7014824fb88a
    byte_size: 12596
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/indice_parasitosis_anual_municipio_autonomia_indigena_originario/datos.parquet
    sha256: 6aaf5d0c917eb0ce8dccd4e776729a648f6dc83ba0938cb00ad26cc3eb55a773
    byte_size: 14282
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_enfermedades_diarreicas_agudas_ninas_ninos_menores_5_anos/datos.parquet
    sha256: a271ab53dc0ee61075ba37c0a8a1ad811f5be8642a53cfcb10d413ad76afa9c9
    byte_size: 17227
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_infecciones_respiratorias_agudas_menores_5_anos_municipio/datos.parquet
    sha256: f9dd1b661b6ea2c4ff60eadf7f2557dd9d0f65348505e59fc9db9fc5323f6cc9
    byte_size: 20715
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/vacuna_contra_influenza_estacional_aplicada_poblacion_1_ano_municipio/datos.parquet
    sha256: 2fdd12e87972e90a71b507ef53f356774ba2a4625ef42524be20d599573b4647
    byte_size: 13139
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/personas_afectadas_enfermedad_renal_cronica_pacientes_que_reciben/datos.parquet
    sha256: d478164fd952298f9849fa8429b85db5f2120fa14d2530d393c53f4056332589
    byte_size: 3428
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/enfermedades_no_transmisibles_departamento/datos.parquet
    sha256: 260ec77c4c86e0d5d16362346b1bb339f3719683a9995b7b983da1dae2b5610a
    byte_size: 6707
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_casos_nuevos_cancer_departamento/datos.parquet
    sha256: 54c0ebcc4f4876de50ccec169e0591893bb32cdca4981c8e272e9d4a30a75ff2
    byte_size: 1466
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/numero_casos_nuevos_cancer_sexo_tipo_cancer/datos.parquet
    sha256: 9f2623a28b3b6efa5a3657c918d298fe4c02cb79b699487398c238965b16e938
    byte_size: 3315
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/unidades_nutricion_integral_funcionando_departamento/datos.parquet
    sha256: 119b857b8f7a1037597de2a4b35fd04f47e7b033bad98375a2a3fa16db75bb1f
    byte_size: 1759
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/estimaciones_mujeres_edad_fertil_municipio_autonomia_indigena/datos.parquet
    sha256: 8c344b1c599eb3d2562dde6e341d959c25b67779043513c057dc38024d31958c
    byte_size: 26917
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/estimaciones_embarazos_municipio_autonomia_indigena_originario/datos.parquet
    sha256: 9bc3399ac3ef50516b3f7f935a5a3aabd3256b157abc62b03c512ac4e572ee37
    byte_size: 19562
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/estimaciones_partos_municipio_autonomia_indigena_originario_campesina/datos.parquet
    sha256: 1c5d043ba6b9b4a6c6cd05227a20145690f7bcbe9db11ce866751cee689549a5
    byte_size: 19319
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/estimaciones_abortos_municipio_autonomia_indigena_originario_campesina/datos.parquet
    sha256: b1157fb135c9454d2f5ded4190c7180cf74d5cfeb334a30f51b5bec40f1281ce
    byte_size: 14605
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/salud/estimaciones_nacimientos_municipio_autonomia_indigena_originario/datos.parquet
    sha256: 5748ddd5b384d2c600fda2e76fcbebfae3988de132ee206c51ff4c0403552af9
    byte_size: 19755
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
    ref: https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_salud
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '1984-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1Y
---

# Salud (`social/salud`)

Agrupa **54 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **52** cuadros jerárquicos estándar y **2** cuadros con modelo contable, con **171,175 filas** en **54 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [social_salud.datapackage.yaml](social_salud.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Social](../concepts/area_social.md)

## Cuadros incluidos (54)

- `c03040101` — Indicadores de salud (estándar, 494 filas, nacional)
- `c03040102` — Establecimientos de salud por nivel de atención, bancos de sandre y centros de medicina nuclear del sistema nacional de salud, según departamento (estándar, 800 filas, departamento)
- `c03040103` — Recursos humanos del subsector público de salud, según departamento (estándar, 872 filas, departamento)
- `c03040201` — Número de prestaciones o servicios en salud y costos de las mismas, según departamento (estándar, 273 filas, departamento)
- `c03040202` — Número de prestaciones o servicios en salud y costos de las mismas, por nivel de atención, según departamento (estándar, 674 filas, departamento)
- `c03040203` — Programa SAFCI-Mi Salud: número de atenciones realizadas por lugar de atención, según departamento (modelo, 380 filas, departamento)
- `c03040204` — Número de prestaciones del sumi por subsector y nivel de atención (estándar, 486 filas, departamento)
- `c03040205` — Afiliados y presupuesto ejecutado del seguro de salud para el adulto mayor (sspam) (estándar, 120 filas, departamento)
- `c03040206` — Indicadores de demografía, salud y nutrición (modelo, 158 filas, nacional)
- `c03040207` — Número de consultas externas por subsector, según departamento (estándar, 1,663 filas, departamento)
- `c03040208` — Acciones del programa nacional de salud oral, según departamento (estándar, 435 filas, departamento)
- `c03040209` — Número de atenciones y consultas externas realizadas por telesalud, según departamento (estándar, 326 filas, departamento)
- `c03040210` — Número de prestadores de servicios de medicina tradicional ancestral matriculados según su clasificación (estándar, 677 filas, departamento)
- `c03040211` — Número de prestadores de medicina tradicional registrados y acreditados por especialidad, según departamento (estándar, 180 filas, departamento)
- `c03040212` — Razón de mortalidad materna, según departamento (estándar, 20 filas, departamento)
- `c03040213` — Número de casos de rabia canina y rabia humana, según departamento (estándar, 291 filas, departamento)
- `c03040214` — Número de mujeres embarazadas que hicieron el cuarto control prenatal, número de partos atendidos institucionalmente, número de niñas(os) nacidos vivos y nacidos muertos atendidos por personal de servicio de salud, según departamento (estándar, 1,085 filas, departamento)
- `c03040215` — Número de vacunas aplicadas a niñas(os) menores de un año, según departamento (estándar, 1,378 filas, departamento)
- `c03040216` — Mujeres embarazadas que hicieron el cuarto control prenatal, según municipio y autonomía indígena originario campesina (estándar, 6,540 filas, municipio)
- `c03040217` — Cobertura de cuarto control prenatal, según municipio y autonomía indígena originario campesina (estándar, 6,707 filas, municipio)
- `c03040218` — Partos atendidos institucionalmente (en servicios de salud y domicilio), según municipio y autonomía indígena originario campesina (estándar, 6,540 filas, municipio)
- `c03040219` — Cobertura de partos atentidos institucionalmente, según municipio y autonomía indígena originario campesina (estándar, 8,472 filas, municipio)
- `c03040301` — Vacuna pentavalente 3ra. dosis aplicadas a menores de 1 año, según municipio y autonomía indígena originario campesina (estándar, 6,536 filas, municipio)
- `c03040302` — Cobertura de la vacuna pentavalente 3ra. dosis en niñas y niños menores de 1 año, según municipio y autonomía indígena originario campesina (estándar, 8,472 filas, municipio)
- `c03040303` — Vacuna bcg aplicada a menores de 1 año, según municipio y autonomía indígena originario campesina (estándar, 6,533 filas, municipio)
- `c03040304` — Cobertura de la vacuna bcg en niñas y niños menores de 1 año, según municipio y autonomía indígena originario campesina (estándar, 4,942 filas, municipio)
- `c03040305` — Vacuna antipoliomielitis 3ra. dosis aplicadas a menores de 1 año, según municipio y autonomía indígena originario campesina (estándar, 6,534 filas, municipio)
- `c03040306` — Cobertura de vacuna antipoliomielitis 3ra. dosis aplicadas a menores de 1 año, según municipio y autonomía indígena originario campesina (estándar, 4,942 filas, municipio)
- `c03040307` — Cobertura de atención de neumonías en menores de 1 año (%), según municipio y autonomía indígena originario campesina (estándar, 6,707 filas, municipio)
- `c03040308` — Vacuna antiamarílica aplicada a la población de 1 año, según municipio y autonomía indígena originario campesina (estándar, 3,440 filas, municipio)
- `c03040309` — Cobertura de la vacuna antiamarílica en niñas y niños de 1 año, según municipio y autonomía indígena originario campesina (estándar, 3,530 filas, municipio)
- `c03040310` — Vacuna contra el sarampión aplicada a la población de 1 año, según municipio y autonomía indígena originario campesina (estándar, 5,504 filas, municipio)
- `c03040311` — Cobertura de la vacuna contra el sarampión en niñas y niños de 1 año, según municipio y autonomía indígena originario campesina (estándar, 5,648 filas, municipio)
- `c03040312` — Notificación y resultados del tratamiento de casos de tuberculosis pulmonar y extrapulmonar (nuevos y recaidas), según departamento (estándar, 1,517 filas, departamento)
- `c03040313` — Porcentaje de pacientes curados de tuberculosis pulmonar y extrapulmonar, según departamento (estándar, 260 filas, departamento)
- `c03040314` — Número de casos y prevalencia de VIH, SIDA y VIH/SIDA (estándar, 252 filas, nacional)
- `c03040315` — Casos positivos de malaria e índice de parasitosis anual, según departamento (estándar, 324 filas, departamento)
- `c03040316` — Evaluación entomológica del programa nacional de chagas, según departamento (estándar, 1,287 filas, departamento)
- `c03040317` — Número de casos de leishmaniasis, según departamento (estándar, 153 filas, departamento)
- `c03040318` — Tasa de infestación de chagas, según municipio y autonomía indígena originario campesina (estándar, 8,462 filas, municipio)
- `c03040319` — Índice de parasitosis anual, según municipio y autonomía indígena originario campesina (estándar, 8,825 filas, municipio)
- `c03040320` — Número de enfermedades diarreicas agudas en niñas y niños menores de 5 años , según municipio o territorio indígena originario campesino (estándar, 4,816 filas, municipio)
- `c03040321` — Número de infecciones respiratorias agudas en menores de 5 años, según municipio y autonomía indígena originario campesina (estándar, 4,816 filas, municipio)
- `c03040322` — Vacuna contra la influenza estacional aplicada a la población de 1 año, según municipio y autonomía indígena originario campesina (estándar, 3,784 filas, municipio)
- `c03040401` — Personas afectadas con enfermedad renal crónica, pacientes que reciben terapia dialítica y número de trasplantes renales, según departamento (estándar, 252 filas, departamento)
- `c03040402` — Enfermedades no transmisibles, según departamento (estándar, 1,050 filas, departamento)
- `c03040403` — Número de casos nuevos de cáncer, según departamento (estándar, 81 filas, departamento)
- `c03040404` — Número de casos nuevos de cáncer por sexo y tipo de cáncer (estándar, 243 filas, nacional)
- `c03040501` — Unidades de nutrición integral funcionando, según departamento (estándar, 162 filas, departamento)
- `c03040502` — Estimaciones de mujeres en edad fértil, según municipio y autonomía indígena originario campesina (estándar, 6,704 filas, municipio)
- `c03040503` — Estimaciones de embarazos, según municipio autonomía indígena originario campesina (estándar, 6,707 filas, municipio)
- `c03040504` — Estimaciones de partos, según municipio y autonomía indígena originario campesina (estándar, 6,707 filas, municipio)
- `c03040505` — Estimaciones de abortos, según municipio y autonomía indígena originario campesina (estándar, 6,707 filas, municipio)
- `c03040506` — Estimaciones de nacimientos, según municipio y autonomía indígena originario campesina (estándar, 6,707 filas, municipio)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
