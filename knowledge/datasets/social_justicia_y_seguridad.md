---
type: Dataset
title: Justicia y Seguridad (social)
description: 'Conjunto de 31 cuadros UDAPE de la subárea justicia_y_seguridad (social): 28 estándar y 3 con modelo
  contable, sumando 7,221 filas en 31 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- social
- justicia_y_seguridad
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
  - path: /datasets/social_justicia_y_seguridad.datapackage.yaml
    sha256: e52eea22ac32eb9cf3fedd8d4e53bec836d6ab4052e4fa717e8e42ee42efac9c
    byte_size: 37075
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/movimiento_causas_judiciales_departamento/datos.parquet
    sha256: 1ef588c61946134787568c8006def3e7e3643bcbc3f3ec5c7d055433af80f69a
    byte_size: 3691
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/movimiento_causas_judiciales_materia/causas.parquet
    sha256: 2681bbff24ae69bae5c02363440f2d1d6bd8dc4bafcf9e3e6520078cf43ae064
    byte_size: 3282
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/movimiento_causas_tribunal_supremo_justicia_sala/causas.parquet
    sha256: 91496c7d111f7938a075df342588a3b60578521dc778486389991ac160da1a61
    byte_size: 2553
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/movimiento_causas_tribunal_agroambiental/causas.parquet
    sha256: e735b9e88728f312d62e7e9d7d0b3409cbfff964df621895849c504cd76e2f46
    byte_size: 2299
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/cantidad_tramites_ante_oficinas_derechos_reales_ciudades_capitales/datos.parquet
    sha256: c3ce5dc73333734b1ba7d9218fff125ea78a2202eca16de41777fc7d2b6168b0
    byte_size: 1382
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/casos_patrocinio_legal_gratuito_atendidos_servicio_plurinacional/datos.parquet
    sha256: bcc09e61799b74793477a7919e74aabedde6bcac83769cf9e4deb4353223e181
    byte_size: 1999
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/casos_atendidos_servicio_plurinacional_defensa_publica/datos.parquet
    sha256: 53e6a431fc8ce2bf51b28fa38022eff8b3fb01afeb84973b6d68153020227f3c
    byte_size: 2263
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/casos_atendidos_conciliacion_extrajudicial_servicios_integrales/datos.parquet
    sha256: 13be9a4f19a4af4ae04f8f26f9329d32a66a93e3b36f1e3115f0d174a0311a27
    byte_size: 2103
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/denuncias_policia_boliviana_delitos_alta_connotacion_social/datos.parquet
    sha256: 01e3099e028150739e6dca3809cbb9960483fcd5e2795d970523c5748e7c5426
    byte_size: 3306
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/denuncias_policia_boliviana_delitos_contra_vida_departamento/datos.parquet
    sha256: c10bd0c0a7f54038db9c8f8da716a92842d432b5219f67a9804d17dcdf03c892
    byte_size: 3047
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/denuncias_policia_boliviana_delitos_contra_propiedad_departamento/datos.parquet
    sha256: edc4b6d4c9bfb3dc40fad0cb792b90998a2f565f9db400c31b2fcf40440bba89
    byte_size: 3396
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/denuncias_policia_boliviana_delitos_contra_personas_departamento/datos.parquet
    sha256: 28b0cf812f54e0b6d029fdfa0b288392d67a26db6f045d77308a1dc378281234
    byte_size: 3562
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/denuncias_policia_boliviana_delitos_contra_libertad_sexual/datos.parquet
    sha256: 487186b527248c794de91b2cac298473cc566f19e07704dfb14772e6030745bc
    byte_size: 3381
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/denuncias_policia_boliviana_delitos_trata_trafico_personas_delitos/datos.parquet
    sha256: 8fff4e555f4ec488c343d769343097a857430ba818975e4f970cb29746654279
    byte_size: 3247
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/denuncias_policia_boliviana_delitos_violencia_familiar_departamento/datos.parquet
    sha256: f60d5733def6ce30c4ef603d21cfd554b18c5fe6c116921adf958b6d0a117256
    byte_size: 3375
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/feminicidios_registrados_fiscalia_departamento/datos.parquet
    sha256: 23f79047955c171dda9b8c61e8a5fc85364dad70bada82c11edbd190584e25c5
    byte_size: 1653
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/feminicidios_registrados_fiscalia_etapa_proceso_departamento/datos.parquet
    sha256: d5faf078987716fc83247dbfe668975c6c45e76049ce27eb750117710d9d7612
    byte_size: 1794
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/infanticidios_registrados_fiscalia_departamento/datos.parquet
    sha256: 68bea37cd0f232a43adf47c1f5e5c929c483c202a986a2619ebfeee31c928abf
    byte_size: 1621
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/infanticidios_registrados_fiscalia_etapa_proceso_departamento/datos.parquet
    sha256: f38289e6ec657fd123980fbca8d024bbdda2e8d775e003ff7ed3d85087cd334a
    byte_size: 1767
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/delitos_contra_libertad_sexual_cometidos_contra_ninas_ninos/datos.parquet
    sha256: 0f471691b62d4e13c437ddd64096fa450c0e8285203d9872b460fb7ccd391b5c
    byte_size: 1500
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/casos_ingresados_fiscalia_delitos_cometidos_ninas_ninos_adolescentes/datos.parquet
    sha256: 74b6089876548cb5fe380a9fa7d07a8af471d7314b0029bec2fac0e21ff08758
    byte_size: 2339
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/hechos_accidentes_transito_departamento/datos.parquet
    sha256: de6a13bdac19e974ced06fbb11932f05fc1ff0e24c8048ed6f905b1af3d293aa
    byte_size: 3647
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/numero_disturbios_civiles_registrados_tipo/datos.parquet
    sha256: 8c7ca301636b5bfb4019750aa320dd095a76e64e77e76616f4d867eb8f709993
    byte_size: 3439
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/percepcion_inseguridad_poblacion_15_anos_o_mas_edad_sexo_grupo_edad/datos.parquet
    sha256: c2b6df5ea6a1818d878e2cfc0cc326309b52e6d639f9ab1459fb7ff8ab96c7b2
    byte_size: 4079
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/prevalencia_delictiva_poblacion_15_anos_o_mas_edad_sexo_grupo_edad/datos.parquet
    sha256: 8b2a03d581bbb1adc366fa7d5b982fac78c55a4ace6643c2273424559ab21d27
    byte_size: 3874
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/poblacion_penal_recintos_penitenciarios_departamento_sexo/datos.parquet
    sha256: f913bbc6a556e1e9bc0484874e6712c69516963000801daf151321222c81afcf
    byte_size: 4616
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/poblacion_penitenciaria_delito_predominante_departamento/datos.parquet
    sha256: b0cc146153f5c478beb614466c35a40ec48e48e68836281adcd704e14d20b640
    byte_size: 2484
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/poblacion_penitenciaria_situacion_juridica_departamento/datos.parquet
    sha256: 8f52442e7d641622a6ea01109087b7fa968305bd5872952f62214ab57af5cf59
    byte_size: 3262
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/poblacion_infantil_que_vive_padres_recintos_penitenciarios/datos.parquet
    sha256: e1500226c3ecdd77d8dd8b70f27fb95ca7a3e7733219d181209ea8adb37c67b8
    byte_size: 2862
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/indicadores_lucha_contra_narcotrafico_departamento/datos.parquet
    sha256: f48f3aaea35abc9e47d2a103cb2728287007f44dca2be81c579ae1a32c9fe691
    byte_size: 3755
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/justicia_y_seguridad/personas_atendidas_establecimientos_salud_causas_violencia_fisica_o/datos.parquet
    sha256: d00f6495522386ba48cd9383b19f7dab4400bbc4d65db55a9725c3acb3a2920d
    byte_size: 2549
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
    ref: https://andres-chirinos.github.io/obscd/odkn/datasets/obscd_dossier
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '2001-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1Y
---

# Justicia y Seguridad (`social/justicia_y_seguridad`)

Agrupa **31 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **28** cuadros jerárquicos estándar y **3** cuadros con modelo contable, con **7,221 filas** en **31 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [social_justicia_y_seguridad.datapackage.yaml](social_justicia_y_seguridad.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Social](../concepts/area_social.md)

## Cuadros incluidos (31)

- `c03080101` — Movimiento de causas judiciales, según departamento (estándar, 360 filas, departamento)
- `c03080102` — Movimiento de causas judiciales, según materia (modelo, 288 filas, nacional)
- `c03080103` — Movimiento de causas en el tribunal supremo de justicia, según sala (modelo, 198 filas, nacional)
- `c03080104` — Movimiento de causas en el tribunal agroambiental (modelo, 99 filas, nacional)
- `c03080105` — Cantidad de trámites ante las oficinas de derechos reales en ciudades capitales y provincias (estándar, 36 filas, departamento)
- `c03080106` — Casos de patrocinio legal gratuito atendidos por el servicio plurinacional de asistencia a la víctima (estándar, 110 filas, departamento)
- `c03080107` — Casos atendidos por el servicio plurinacional de defensa pública (estándar, 160 filas, departamento)
- `c03080108` — Casos atendidos en conciliación extrajudicial por los servicios integrales de justicia plurinacional (estándar, 130 filas, departamento)
- `c03080201` — Denuncias a la policía boliviana de delitos de alta connotación social, según departamento (estándar, 220 filas, departamento)
- `c03080202` — Denuncias a la policía boliviana de delitos contra la vida, según departamento (estándar, 220 filas, departamento)
- `c03080203` — Denuncias a la policía boliviana de delitos contra la propiedad, según departamento (estándar, 220 filas, departamento)
- `c03080204` — Denuncias a la policía boliviana de delitos contra las personas, según departamento (estándar, 280 filas, departamento)
- `c03080205` — Denuncias a la policía boliviana de delitos contra la libertad sexual, según departamento (estándar, 220 filas, departamento)
- `c03080206` — Denuncias a la policía boliviana de delitos de trata y tráfico de personas y delitos conexos, según departamento (estándar, 220 filas, departamento)
- `c03080207` — Denuncias a la policía boliviana de delitos de violencia familiar, según departamento (estándar, 220 filas, departamento)
- `c03080208` — Feminicidios registrados en la fiscalía, según departamento (estándar, 117 filas, departamento)
- `c03080209` — Feminicidios registrados en la fiscalía por etapa de proceso, según departamento (estándar, 54 filas, departamento)
- `c03080210` — Infanticidios registrados en la fiscalía, según departamento (estándar, 117 filas, departamento)
- `c03080211` — Infanticidios registrados en la fiscalía por etapa de proceso, según departamento (estándar, 45 filas, departamento)
- `c03080212` — Delitos contra la libertad sexual cometidos contra niñas, niños y adolescentes menores de 18 años, según departamento (estándar, 27 filas, departamento)
- `c03080213` — Casos ingresados a la fiscalía por delitos cometidos por niñas, niños y adolescentes, según tipo de delito (estándar, 96 filas, nacional)
- `c03080214` — Hechos y accidentes de tránsito, según departamento (estándar, 280 filas, departamento)
- `c03080215` — Número de disturbios civiles registrados, según tipo (estándar, 224 filas, departamento)
- `c03080216` — Percepción de inseguridad de la población de 15 años o más de edad, según sexo, grupo de edad, área geográfica, piso ecológico y departamento (estándar, 198 filas, departamento)
- `c03080217` — Prevalencia delictiva en la población de 15 años o más de edad, según sexo, grupo de edad, área geográfica, piso ecológico y departamento (estándar, 198 filas, departamento)
- `c03080218` — Población penal en recintos penitenciarios, según departamento y sexo (estándar, 1,000 filas, departamento)
- `c03080219` — Población penitenciaria por delito predominante, según departamento (estándar, 142 filas, nacional)
- `c03080220` — Población penitenciaria por situación jurídica, según departamento (estándar, 330 filas, departamento)
- `c03080221` — Población infantil que vive con sus padres en recintos penitenciarios, según departamento y sexo (estándar, 674 filas, departamento)
- `c03080222` — Indicadores de lucha contra el narcotráfico, según departamento (estándar, 468 filas, departamento)
- `c03080223` — Personas atendidas en establecimientos de salud por causas de violencia fisica o sexual, por sexo según departamento (estándar, 270 filas, departamento)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
