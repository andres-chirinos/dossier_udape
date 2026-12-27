---
type: Dataset
title: Sector Fiscal (macroeconomico)
description: 'Conjunto de 47 cuadros UDAPE de la subárea fiscal (macroeconomico): 26 estándar y 21 con modelo contable,
  sumando 317,474 filas en 48 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- macroeconomico
- fiscal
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
  - path: /datasets/macroeconomico_fiscal.datapackage.yaml
    sha256: cabe7b2798c0bd7e5ce33a9d9363d3d7bd4f98e16bbfcd50cd717434c4659fea
    byte_size: 62733
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_consolidadas_spnf/operaciones.parquet
    sha256: f5f4ba68382947df3e8b13d70335869dc62c0d9c5a735d3b8c4770e9fc840ab9
    byte_size: 6384
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_consolidadas_gobierno_general/operaciones.parquet
    sha256: a1cd8a8b179b103360dbe7aab545e5d07490458c7d97ad0e1c6e5af6cab06a51
    byte_size: 14227
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_tgn__millones_bs__1990_2025/operaciones.parquet
    sha256: dbabcca13fac682f469d37159fb1e4cc10d0ac0e772839503ae956784868a414
    byte_size: 8188
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_administradora_boliviana_carreteras/operaciones.parquet
    sha256: 0574a5acc5ffd006d721e23c5a0fbfc06a05dd8be838741979deee85195bce95
    byte_size: 5595
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_tgn__copia_de_c01030103/operaciones.parquet
    sha256: dbabcca13fac682f469d37159fb1e4cc10d0ac0e772839503ae956784868a414
    byte_size: 8188
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_gobiernos_autonomos_municipales/operaciones.parquet
    sha256: 9058029894e874338297219345868f42cd3d8d7a7aae5d1b68f7a6da573bee4b
    byte_size: 7036
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_gobiernos_autonomos_departamentales/operaciones.parquet
    sha256: cf4e0cd03417b99a36d55b23706dfb76fe8bf6b4e3e328728ee3ad39b91ec960
    byte_size: 7192
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_seguridad_social/operaciones.parquet
    sha256: 4f800abb9ba8004e7f490c1d24951d2ad53a15dc03fb8edb88a520b3003347ed
    byte_size: 5451
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_consolidadas_empresas_publicas/operaciones.parquet
    sha256: 84ae8eac13d1275b55cc86b6ce8e37f670b798dd999b760c8b5228755efa1ff6
    byte_size: 7018
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_yacimientos_petroliferos_fiscales_bolivianos_ypfb/operaciones.parquet
    sha256: 13a0ac4803081eabf16db15e0ab1d153177e2fa774608418ee28f61a22debbc7
    byte_size: 6169
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_empresa_nacional_ferrocarriles_enfe/operaciones.parquet
    sha256: a6d10c5e36996b6a914ef46e99fee73e4eb3dcc678902c2d0db4252de27467b0
    byte_size: 3528
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_empresa_nacional_electricidad_ende/operaciones.parquet
    sha256: f3df239e415e684e98fba2937bc835e370954fb5c64dd167f33ecc0592b7aab7
    byte_size: 5301
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_vinto_ex_enaf/operaciones.parquet
    sha256: fc77680e98b13f47a0d051c386d31c6fba8101f718eb68dd7dc76cabfb875de1
    byte_size: 4766
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/operaciones_corporacion_minera_bolivia_comibol/operaciones.parquet
    sha256: 8b25265a8957c2762b9ec7c1c0fda89b00ea84152e67898b5d6c270d73481668
    byte_size: 5496
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/flujo_caja_tgn/flujo_caja.parquet
    sha256: 435c5e701fdb2559ae510805f88c2fa107e9015a5926dad2d7f09b1de5bf2ed7
    byte_size: 38312
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/recaudacion_renta_interna_tipo_impuestos/datos.parquet
    sha256: b73fa9e75441aca63bb78accf21bad4e38c5c094842930560d76070abab45c0f
    byte_size: 7782
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/recaudacion_renta_interna_departamento/datos.parquet
    sha256: 6e007dfe7586aafbb0729e01f8078f2edd2746d223f60e9beeff6fbeba1d2bcf
    byte_size: 5145
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/recaudacion_actividad_tipo_impuesto_sector_hidrocarburos/datos.parquet
    sha256: b9baaa485c41083a0e271e9e226361d3fdd0d8735cd5a683875d8f8f8a5df42f
    byte_size: 8305
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/evolucion_historica_numero_identificacion_tributaria/datos.parquet
    sha256: ce49680a4f9fb2fd3e75714052aec95a6fa5e29273ceb267c1a567197f147352
    byte_size: 7478
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/padron_contribuyentes_regimen_departamento/padron.parquet
    sha256: 2e8d7275f78459d3ca3921378becba8e044804f094d71913acc0a298120dfdf8
    byte_size: 11239
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/recaudaciones_tributarias_actividad_economica_tipo_impuesto/recaudaciones.parquet
    sha256: ff79b793790ded8097a0537b849905116f3e394edf0d4bbd619e5275902e3519
    byte_size: 28541
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/recaudacion_gravamen_arancelario/datos.parquet
    sha256: 5a4366d616eba44e31d263dd64df26240595377bb368b524ac3e51603fdbf464
    byte_size: 3701
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/recaudacion_ordinaria_gravamen_arancelario_administracion_aduanera/datos.parquet
    sha256: 01d6ef684ceea75b76c034d88fffdaeca892672a98b94071f3d229adf79d269b
    byte_size: 72152
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/emision_recuperacion_valores_fiscales/datos.parquet
    sha256: 500a7c97dacabf3bdb22fcbfacc53655baf64f878b2b6b81d38868587176c4f1
    byte_size: 6138
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/inversion_publica_sectores/datos.parquet
    sha256: 73e0273c328df465cedf73a379a832dc08872f2d62ff80b1b57922f817a3f962
    byte_size: 13046
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/inversion_publica_fuente_financiamiento/datos.parquet
    sha256: 7ca3498e60a471864f53e2237b693eb1ae57c296827a7ef72ab960d88267812d
    byte_size: 5860
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/inversion_publica_departamento/datos.parquet
    sha256: 76ee1158e854c6ef28957244ac261ab54419a6788b1cb54bd67939c6f3ec488d
    byte_size: 3736
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/inversion_publica_departamento_sector/inversion_publica.parquet
    sha256: b6567a9c831935a2de571567b6d7493f1076e88fbe6a5d986bcc75e3af10a020
    byte_size: 31286
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/coparticipacion_tributaria_gobierno_autonomo_municipal_recursos/datos.parquet
    sha256: 178a23481a208ce7e9cdde2e353a3a331a63253897cdb75d78ba04e86ec484fd
    byte_size: 75129
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/coparticipacion_tributaria_gobiernos_autonomos_municipales/datos.parquet
    sha256: 1154c5614ee3adfd38ecf3e60f125429c1a8b227d6f61095da798115a858223b
    byte_size: 3663
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/universidades_coparticipacion_tributaria/datos.parquet
    sha256: 8d308b064f2797938b85b23d4dad86fa450b8e896d4d8ccf848bfc7007711841
    byte_size: 7395
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/hipc_transferencias_gobiernos_autonomos_municipales_derivadas_ley/transferencias.parquet
    sha256: 74bbea1db7460e60d075797dcc6fa50d30815c514e333259be81251fd9a5ad65
    byte_size: 27455
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/idh_transferencias_gobiernos_autonomos_municipales/transferencias.parquet
    sha256: 30cb832440a743946d28a490296b700d6e00599981c481d609cbad203e300b1c
    byte_size: 119089
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/idh_transferencias_gobiernos_autonomos_municipales/transferencias_anual.parquet
    sha256: c01f236d52ae239e527566f188d07452a187e31bd23785ea09eb8eefb404c39e
    byte_size: 24093
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/idh_transferencias_gobiernos_autonomos_departamentales/datos.parquet
    sha256: db2190afad1523c316932a3b21c6923367a0978799a933f797ff15c75d36e12a
    byte_size: 7155
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/idh_transferencias_universidades/datos.parquet
    sha256: 55689c63bcaabcda0a4ef84688543c0f7a79ffd085e0c30587232de9aead980f
    byte_size: 6949
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/bolivia_resumen_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet
    sha256: 29fd73c38a8f30a9fcef6d756b8ad64ad35b249dfba71a2bd89bd2edcbd86c84
    byte_size: 5287
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/chuquisaca_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet
    sha256: 8e35f8a988d1d5aca5020168bfd372dc5f87f7b7eff46197c44e421af1a8bb9f
    byte_size: 11550
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/paz_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet
    sha256: 716f756e7a5e4acd88fbef23657874cb0f3b5ef5b9491c9bc3e834e9ccfefe42
    byte_size: 21988
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/cochabamba_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet
    sha256: 1f720ca715dbc66f93cddb5ba55b1e1c9fa8551026f4805161d9dcaa4cc96151
    byte_size: 15312
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/oruro_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet
    sha256: 7d5469aa94cf1167435611cc769bfeef77f769252e438380b777ce1fb9e4b7bb
    byte_size: 12393
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/potosi_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet
    sha256: 0feb46fbbef9a31d3b7ebdf587775c266e39e97d1fa3adf2419d3ee8f08f3ff9
    byte_size: 13933
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/tarija_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet
    sha256: c547fa6d8b9c8f2738f68b044b4c6090fe4c6c1fac615f1e7ab067d850d31601
    byte_size: 8825
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/santa_cruz_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet
    sha256: 88f350cca72ae06d2c4266f1048f7b56e4aa976913343cdcf4ac74a70fe77137
    byte_size: 17855
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/beni_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet
    sha256: 56a762114ba4d58a30185a8d0e00e7030b86b5e88fea586962ecb4b40187e06d
    byte_size: 9820
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/pando_ingresos_idh_iehd_regalias_coparticipacion_hipc_ii/datos.parquet
    sha256: dd8f1a0e56ff54f6c03c100a3f9ef5fbb5569a7f7b714c4c3705ac544257abe0
    byte_size: 8412
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/ingresos_gobiernos_autonomos/datos.parquet
    sha256: c58aabb39227d6093f4d18fb94f5c8a74bac6dbe22d17dcdd2fdc6dc4be60eae
    byte_size: 3888
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/macroeconomico/fiscal/stock_deuda_publica_interna_tgn/stock.parquet
    sha256: 3592f0e7eea70bc130777ed621d09d97032f508f130a67ca1140652d25a19491
    byte_size: 3918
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
      start: '1986-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1M
---

# Sector Fiscal (`macroeconomico/fiscal`)

Agrupa **47 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **26** cuadros jerárquicos estándar y **21** cuadros con modelo contable, con **317,474 filas** en **48 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [macroeconomico_fiscal.datapackage.yaml](macroeconomico_fiscal.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Macroeconómica](../concepts/area_macroeconomico.md)

## Cuadros incluidos (47)

- `c01030101` — Operaciones consolidadas del sector público no financiero (modelo, 900 filas, nacional)
- `c01030102` — Operaciones consolidadas del gobierno general (modelo, 2,928 filas, nacional)
- `c01030103` — Operaciones del tesoro general de la nación [millones_bs__1990_2025] (modelo, 1,667 filas, nacional)
- `c01030104` — Operaciones de la administradora boliviana de carreteras (modelo, 1,565 filas, nacional)
- `c01030105` — Operaciones del tesoro general de la nación [copia_de_c01030103] (modelo, 1,667 filas, nacional)
- `c01030106` — Operaciones de gobiernos autónomos municipales (modelo, 1,732 filas, nacional)
- `c01030107` — Operaciones de gobiernos autónomos departamentales (modelo, 1,662 filas, nacional)
- `c01030108` — Operaciones de seguridad social (modelo, 1,599 filas, nacional)
- `c01030201` — Operaciones consolidadas de empresas públicas (modelo, 1,566 filas, nacional)
- `c01030202` — Operaciones de yacimientos petrolíferos fiscales bolivianos (YPFB) (modelo, 1,650 filas, nacional)
- `c01030203` — Operaciones de la empresa nacional de ferrocarriles (enfe) (modelo, 1,571 filas, nacional)
- `c01030204` — Operaciones de la empresa nacional de electricidad (ENDE) (modelo, 1,649 filas, nacional)
- `c01030205` — Operaciones de vinto (ex - enaf) (modelo, 1,676 filas, nacional)
- `c01030206` — Operaciones de la corporación minera de Bolivia (COMIBOL) (modelo, 1,681 filas, nacional)
- `c01030301` — Flujo de caja del tesoro general de la nación (modelo, 10,242 filas, nacional)
- `c01030401` — Recaudación renta interna por tipo de impuestos (estándar, 1,053 filas, nacional)
- `c01030402` — Recaudación renta interna por departamento (estándar, 503 filas, departamento)
- `c01030403` — Recaudación por actividad y tipo de impuesto del sector hidrocarburos (estándar, 2,530 filas, nacional)
- `c01030404` — Evolución histórica del número de identificación tributaria (estándar, 1,150 filas, departamento)
- `c01030405` — Padrón de contribuyentes por régimen y departamento (modelo, 2,495 filas, departamento)
- `c01030406` — Recaudaciones tributarias por actividad económica y tipo de impuesto (modelo, 8,185 filas, nacional)
- `c01030501` — Recaudación del gravamen arancelario (estándar, 520 filas, nacional)
- `c01030502` — Recaudación ordinaria del gravamen arancelario según administración aduanera (estándar, 17,550 filas, departamento)
- `c01030601` — Emisión y recuperación de valores fiscales (estándar, 747 filas, nacional)
- `c01030701` — Inversión pública por sectores (estándar, 1,612 filas, nacional)
- `c01030702` — Inversión pública por fuente de financiamiento (estándar, 684 filas, nacional)
- `c01030703` — Inversión pública por departamento (estándar, 360 filas, departamento)
- `c01030704` — Inversión pública por departamento y sector (modelo, 7,769 filas, departamento)
- `c01030801` — Coparticipación tributaria por gobierno autónomo municipal - recursos participación popular (estándar, 67,776 filas, municipio)
- `c01030802` — Coparticipación tributaria de los gobiernos autónomos municipales por departamento - recursos participación popular (estándar, 380 filas, departamento)
- `c01030803` — Universidades - coparticipación tributaria (estándar, 2,304 filas, nacional)
- `c01030804` — HIPC - transferencias a gobiernos autónomos municipales derivadas de la ley del diálogo 2000 (modelo, 27,936 filas, municipio)
- `c01030805` — IDH - transferencias a gobiernos autónomos municipales (modelo, 91,125 filas, municipio)
- `c01030806` — IDH - transferencias a gobiernos autónomos departamentales (estándar, 2,680 filas, nacional)
- `c01030807` — IDH - transferencias a universidades (estándar, 3,168 filas, nacional)
- `c01030808` — Bolivia resumen: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii (estándar, 575 filas, nacional)
- `c01030809` — Chuquisaca: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii (estándar, 3,675 filas, nacional)
- `c01030810` — La Paz: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii (estándar, 9,650 filas, ciudad)
- `c01030811` — Cochabamba: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii (estándar, 5,625 filas, ciudad)
- `c01030812` — Oruro: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii (estándar, 4,500 filas, ciudad)
- `c01030813` — Potosí: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii (estándar, 5,025 filas, ciudad)
- `c01030814` — Tarija: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii (estándar, 1,750 filas, ciudad)
- `c01030815` — Santa Cruz: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii (estándar, 6,575 filas, ciudad)
- `c01030816` — Beni: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii (estándar, 2,625 filas, nacional)
- `c01030817` — Pando: ingresos por IDH, IEHD, regalías, coparticipación y HIPC ii (estándar, 2,075 filas, nacional)
- `c01030818` — Ingresos de gobiernos autónomos (estándar, 270 filas, nacional)
- `c01030901` — Stock de la deuda pública interna del tesoro general de la nación (modelo, 847 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
