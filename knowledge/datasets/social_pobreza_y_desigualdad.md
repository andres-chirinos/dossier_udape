---
type: Dataset
title: Pobreza y Desigualdad (social)
description: 'Conjunto de 41 cuadros UDAPE de la subárea pobreza_y_desigualdad (social): 40 estándar y 1 con modelo
  contable, sumando 67,514 filas en 42 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- social
- pobreza_y_desigualdad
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
  - path: /datasets/social_pobreza_y_desigualdad.datapackage.yaml
    sha256: b8973224c7f22f982bf188b0a7647428107780aaae3b8bc25aa92cd4e2540df0
    byte_size: 74292
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_estimados_metodo_linea_pobreza_area__1996_2025/datos.parquet
    sha256: 45c5edb55180d960ae1b1be9a2a33e29006bc9010487ad9702e4643e4f21e31f
    byte_size: 5591
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_estimados_metodo_linea_pobreza_area__1996_2025_2/datos.parquet
    sha256: 6a0a2cc5a49561fae0ece56403b7a3360e39699347a3fdc9e4170034e28feaee
    byte_size: 7011
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_fgt_foster_greer_thorbecke_estimados/datos.parquet
    sha256: 105876dc6bac8002ddbb2b4b3647dd887d9837a3689f6fa6e3a6c3f8cf6854bc
    byte_size: 6489
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__1996_1996/datos.parquet
    sha256: 46daa39f23b8b0fb72ff2037bf127c664b5016cc4d6ae1345746032fe9c59a4e
    byte_size: 9598
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__1997_1997/datos.parquet
    sha256: 93758bd408beca051856af515e5393ebe4baccc7dce097b19001f6c453ce7615
    byte_size: 9571
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__1999_1999/datos.parquet
    sha256: b909d7da42ea49cb0af413242820beabfaa1b686b9fb9cdebd2998a49f4f5355
    byte_size: 9121
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2000_2000/datos.parquet
    sha256: 33b3d16b6e7e0839dec4b4568b832f906685057eea13b90cca726201719788dc
    byte_size: 9006
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2001_2001/datos.parquet
    sha256: 5b0fa01fd8b5af1cc9761bb073d71210d0c9ba55896b763d98583a7058fa14e2
    byte_size: 8964
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2002_2002/datos.parquet
    sha256: 739362a063efc512c9734af18bac2e1dc23458b0b87ce8842602ccf2e9d0c965
    byte_size: 8956
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2003_2004/datos.parquet
    sha256: 97856a26edb31233d256c3fe319c3701b6fe8eaff134efea0ea501814d8db7ec
    byte_size: 8629
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2005_2005/datos.parquet
    sha256: bc16d55acdf2606d00de76f6588de83bfd973fcc9f45335d3b12cc8b590a7ba8
    byte_size: 8649
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2006_2006/datos.parquet
    sha256: 410d7cf979ebd4123a64d3d66c93c93305f4f55e7402f194a89d2b365bef227d
    byte_size: 8649
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2007_2007/datos.parquet
    sha256: 54de05b5580c122706d07a1b3e3afa484e61429b3ae99a28a868063cc819fc26
    byte_size: 8677
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2008_2008/datos.parquet
    sha256: a428e3f7f1c678dd4ca8ab20e1273ea00ef41be51dafadb1348ffa3e4f8f77f0
    byte_size: 8593
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2009_2009/datos.parquet
    sha256: d650636bce912477360ce451c7ea57474f476cc0b27ca36f3058423596ba482b
    byte_size: 8516
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2011_2011/datos.parquet
    sha256: da50b0a56f2d501e782f4f63d89c305214318c848b629c637045cf1f3decdc3f
    byte_size: 9559
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2012_2012/datos.parquet
    sha256: 9b100b080cb91af2fbad8049a5991b52295067b26af48de5e7ac135bbcbf2990
    byte_size: 9705
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2013_2013/datos.parquet
    sha256: b4a0ea3d3ea83dceb1cfb915e3a7657ed488707ef457b128026f7afae11ad29d
    byte_size: 9390
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2014_2014/datos.parquet
    sha256: d7c07ae396c777f670120aef010e65f7b83eab35978a183bbeaa205e364e860b
    byte_size: 9322
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2015_2015/datos.parquet
    sha256: eee69e0d3fee87e8c49cd359cf2d2fc032c542a816b9707f50f77ae7770c59c7
    byte_size: 9355
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2016_2016/datos.parquet
    sha256: ebf440b9964932bdc68cbbdb86affcbc7af9ee58d2dd29b9a48b8d70c964b6b4
    byte_size: 12481
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2017_2017/datos.parquet
    sha256: 6cf252317cb1f4276ee20aa1109bf86568b09c7267c54157fd3459137a5d5334
    byte_size: 12553
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2018_2018/datos.parquet
    sha256: 0b647e5670f4f0d9b811a7ae29be0c333819d4d523458398f8e844ebfe9db397
    byte_size: 12274
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2019_2019/datos.parquet
    sha256: 0a54f19216c609deb9338b8bc3341f321790cbe51d3f54d5433ff8f864d66a88
    byte_size: 9705
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2020_2020/datos.parquet
    sha256: 7c7c66271449dd315e518bc5f9cab0ffeb77cec63b84267a857262e57051fc34
    byte_size: 9418
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2021_2021/datos.parquet
    sha256: b8141fcdb2052701ac3ecb9d00dedf5a0290b67c34b942a06e2f7d094a60c706
    byte_size: 9153
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2022_2022/datos.parquet
    sha256: 272f099c028a644696cd76832650475843b0dbdd372c0f032a60a0a3a4c7b5b8
    byte_size: 9238
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2023_2023/datos.parquet
    sha256: c322e3498b237004c19af7d46720605514a20b5ed3bc0b2468598afa6804c5dc
    byte_size: 9180
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2024_2024/datos.parquet
    sha256: d86798592ae904ad040dd0c0dac705a5f4bb0e94cdde55b5003f383457ec95b8
    byte_size: 9174
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/perfil_pobreza_estimado_metodo_linea_pobreza_area_geografica__2025_2025/datos.parquet
    sha256: 9a0740aae93f18aba6a3108d1cc50905c6d6080745327008fb7fc1deb53b97b0
    byte_size: 9283
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/indicadores_pobreza_desigualdad_estimados_metodo_linea_pobreza_total/datos.parquet
    sha256: cf523e7ebb60a95b87c98417cfbedd6c19bdfe39c897d70855471fe8ab60a561
    byte_size: 4336
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/lineas_pobreza_pobreza_extrema_departamento_area_ciudad/por_departamento.parquet
    sha256: 0fbd61774de79c0060d22ba5df36a7924b3035e90a87df5f2d4c035a57870b06
    byte_size: 4960
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/lineas_pobreza_pobreza_extrema_departamento_area_ciudad/por_ciudad.parquet
    sha256: c741d31f15d6a2209f95d4690c8abe34c07bf88d135ecf65bfbe5001c743edcb
    byte_size: 3155
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/porcentaje_necesidades_basicas_insatisfechas_censo_departamento_area/datos.parquet
    sha256: cfd3dcb8712ac5cccf87ae78c5b3a3041b09fdb06ae287d55281c883b37e621e
    byte_size: 2960
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/indicadores_desarrollo_humano_componente_departamento/datos.parquet
    sha256: 1265629f04183a3c5036893ab0036013df8003d8f560cf646f711b43feb5886f
    byte_size: 3651
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/indicadores_desarrollo_humano_relativo_genero_departamento/datos.parquet
    sha256: 0623c7705efe4fd8c0cdd2fa27d0ec9d6bad9cb4a7e28b0e2cd374e22ebbe5cd
    byte_size: 3434
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/indice_desarrollo_humano_componentes_municipio_o_territorio_indigena/datos.parquet
    sha256: 016158fea76623d52cfaedbbe75a4810b4d9743ffe8d20991e416b1bf3c62387
    byte_size: 10671
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/distribucion_poblacion_estratos_ingresos/datos.parquet
    sha256: 942c750cc1b95e7b525de293607f263f474c101d7d88b56e1b89fc75e4a841cf
    byte_size: 2290
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/indicadores_pobreza_municipio_o_territorio_indigena_originario/datos.parquet
    sha256: 1bd9c83c6b84b68fb56f8379de722520aae0522c3d372b6e27c7c9cbc90f75fc
    byte_size: 25502
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/necesidades_basicas_insatisfechas_nbi_situacion_pobreza_municipio_o/datos.parquet
    sha256: befd36f0c1dc5f1499afde47e190363082abc8eb0e1f9961f48d72f1a20820ab
    byte_size: 40369
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/necesidades_basicas_insatisfechas_ano_componente_municipio_o/datos.parquet
    sha256: 4129bde32d5cd190b350c3ae5a2c42c7d0b68ff4a358a0955f01390dafff3de4
    byte_size: 18318
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/pobreza_y_desigualdad/pobreza_estimada_metodo_linea_pobreza_grupo_etario_area_geografica/datos.parquet
    sha256: 0f231b3c7e7fd300ef8de97d94a76eeb5a037002c04cc02b095a24b4fad5c60b
    byte_size: 14427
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
    ref: https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_v_nbi_2024
  - predicate: skos:relatedMatch
    ref: https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_v_nbi_2012
  - predicate: skos:relatedMatch
    ref: https://datos.bo/bundles/censo-2024/dataset
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '1976-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1M
---

# Pobreza y Desigualdad (`social/pobreza_y_desigualdad`)

Agrupa **41 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **40** cuadros jerárquicos estándar y **1** cuadro con modelo contable, con **67,514 filas** en **42 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [social_pobreza_y_desigualdad.datapackage.yaml](social_pobreza_y_desigualdad.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Social](../concepts/area_social.md)

## Cuadros incluidos (41)

- `c03060101` — Indicadores de pobreza y desigualdad estimados por el método de línea de pobreza según área geográfica (estándar, 510 filas, nacional)
- `c03060102` — Indicadores de pobreza y desigualdad estimados por el método de línea de pobreza según área geográfica y condición étnico lingüística (estándar, 990 filas, nacional)
- `c03060103` — Indicadores de pobreza y desigualdad fgt (foster greer y thorbecke) estimados por el método de línea de pobreza según área geográfica (estándar, 720 filas, nacional)
- `c03060201` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [1996_1996] (estándar, 1,134 filas, departamento)
- `c03060202` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [1997_1997] (estándar, 1,134 filas, departamento)
- `c03060203` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [1999_1999] (estándar, 1,008 filas, nacional)
- `c03060204` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2000_2000] (estándar, 1,008 filas, nacional)
- `c03060205` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2001_2001] (estándar, 1,008 filas, nacional)
- `c03060206` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2002_2002] (estándar, 1,008 filas, nacional)
- `c03060207` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2003_2004] (estándar, 924 filas, nacional)
- `c03060208` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2005_2005] (estándar, 924 filas, nacional)
- `c03060209` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2006_2006] (estándar, 924 filas, nacional)
- `c03060210` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2007_2007] (estándar, 924 filas, nacional)
- `c03060211` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2008_2008] (estándar, 924 filas, nacional)
- `c03060212` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2009_2009] (estándar, 924 filas, nacional)
- `c03060213` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2011_2011] (estándar, 1,127 filas, departamento)
- `c03060214` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2012_2012] (estándar, 1,134 filas, departamento)
- `c03060215` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2013_2013] (estándar, 1,134 filas, departamento)
- `c03060216` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2014_2014] (estándar, 1,134 filas, departamento)
- `c03060217` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2015_2015] (estándar, 1,134 filas, departamento)
- `c03060218` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2016_2016] (estándar, 2,226 filas, departamento)
- `c03060219` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2017_2017] (estándar, 2,212 filas, departamento)
- `c03060220` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2018_2018] (estándar, 2,184 filas, departamento)
- `c03060221` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2019_2019] (estándar, 1,127 filas, departamento)
- `c03060222` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2020_2020] (estándar, 1,106 filas, departamento)
- `c03060223` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2021_2021] (estándar, 1,092 filas, departamento)
- `c03060224` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2022_2022] (estándar, 1,092 filas, departamento)
- `c03060225` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2023_2023] (estándar, 1,092 filas, departamento)
- `c03060226` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2024_2024] (estándar, 1,092 filas, departamento)
- `c03060227` — Perfil de pobreza estimado por el método de línea de pobreza según área geográfica [2025_2025] (estándar, 1,092 filas, departamento)
- `c03060301` — Indicadores de pobreza y desigualdad estimados por el método de línea de pobreza - total ciudades capitales (estándar, 185 filas, ciudad)
- `c03060401` — Líneas de pobreza y pobreza extrema según departamento y área y ciudad (modelo, 942 filas, nacional)
- `c03060501` — Porcentaje de necesidades básicas insatisfechas por censo, según departamento, área y municipio principal (estándar, 200 filas, municipio)
- `c03060502` — Índicadores de desarrollo humano por componente, según departamento (estándar, 560 filas, departamento)
- `c03060503` — Índicadores de desarrollo humano relativo al género, según departamento (estándar, 420 filas, departamento)
- `c03060504` — Índice de desarrollo humano y sus componentes, según municipio o territorio indígena originario campesino (estándar, 4,236 filas, municipio)
- `c03060601` — Distribución de la población según estratos de ingresos (estándar, 108 filas, nacional)
- `c03060701` — Indicadores de pobreza, según municipio o territorio indígena originario campesino (estándar, 6,706 filas, municipio)
- `c03060801` — Necesidades básicas insatisfechas (NBI) por situación de pobreza, según municipio o territorio indígena originario campesino (estándar, 9,531 filas, municipio)
- `c03060802` — Necesidades básicas insatisfechas, por año y componente, según municipio o territorio indígena originario campesino (estándar, 6,354 filas, municipio)
- `c03060901` — Pobreza estimada por el método de línea de pobreza según grupo etario y área geográfica (estándar, 4,230 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
