---
type: Dataset
title: Demografía (social)
description: 'Conjunto de 23 cuadros UDAPE de la subárea demografia (social): 22 estándar y 1 con modelo contable,
  sumando 39,931 filas en 24 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- social
- demografia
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
  - path: /datasets/social_demografia.datapackage.yaml
    sha256: 486a308ecc02653228b42e582b0ee305d9b72a7a1b6425cd84e03c5fb4e1436b
    byte_size: 29016
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/poblacion_total_distribucion_porcentual_departamento/datos.parquet
    sha256: 1ade056b9715a127977e287e99480e0349faebe09a545b868bb2ec08d04556a4
    byte_size: 2301
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/poblacion_total_sexo_area_grupos_quinquenales_edad/datos.parquet
    sha256: 2621b23b4772f3cb0935723495f9bf060d674cb1c1273b66e27732a05a9f036c
    byte_size: 5928
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/poblacion_densidad_tasa_crecimiento/datos.parquet
    sha256: d9c3d56b3e7f4f69ed259c6cfdb5855bf48eb5ce89c59cfaffa010da8df0d550
    byte_size: 3016
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/poblacion_area_departamento_municipio_o_territorio_indigena_originario/datos.parquet
    sha256: e45717b044a38fe1af6872129988fc387731456741c43de75b05918b75753a27
    byte_size: 16128
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/poblacion_sexo_departamento_municipio_o_territorio_indigena_originario/datos.parquet
    sha256: 9ce91d56679ce139f2bba0c2f6e89aee905e02823c1cb8270ebcdf2b784f617f
    byte_size: 18741
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/poblacion_15_anos_o_mas_pertenencia_o_autoidentificacion_alguna_nacion/datos.parquet
    sha256: d63a0f61bd7891afe5764c601c1c91ee52e3c131e6a21d6c327c5000837d8391
    byte_size: 27344
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/poblacion_6_anos_o_mas_idioma_que_habla_municipio_o_autonomia_indigena/datos.parquet
    sha256: 08c95ff2dab16e09b78e285ec8ebbd2c2643932a594d1d9270be8024ae7f889b
    byte_size: 33425
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/poblacion_4_anos_o_mas_idioma_que_aprendio_hablar_ninez_municipio_o/datos.parquet
    sha256: 2df3e3c1b92369f7bfa66e9ee9e2e8397be085fadb37c0e682521b6f285b2d40
    byte_size: 29168
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/indicadores_demograficos_departamento/datos.parquet
    sha256: 1d28bae85fc0bc53d7d62aaa9e13330f21169a57ca9703aecb8da7b57eb86157
    byte_size: 2447
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/indicadores_urbanizacion_distribucion_espacial_poblacion_departamento/datos.parquet
    sha256: e9618776d35395f71f37fabe3b312e41bd1814f320d212292febcd2c5597e8f4
    byte_size: 2587
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/indicadores_proceso_envejecimiento_poblacion_departamento/datos.parquet
    sha256: edb1597e9e7fc16fd19bf142d837952a9a203a4481323bcb4c5fd5fedefa5481
    byte_size: 2743
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/estructura_envejecimiento_poblacion_departamento/datos.parquet
    sha256: 35f001a6b3ec996ac4ec4c69f001a15d984410be3e21f755a7ddaa357fd23284
    byte_size: 2868
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/indicadores_fecundidad_departamento/datos.parquet
    sha256: 9878a510dca60c7cdefe4051e88c90c8adfb1f3ce62b6cf79e5cb13f8011ae8a
    byte_size: 2209
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/indicadores_mortalidad_departamento/datos.parquet
    sha256: ea35c970b13af70068c18cb04c63076bca39b0678ada9bd4ca765dbb37007591
    byte_size: 2681
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/poblacion_extranjera_residiendo_bolivia_sexo_pais_nacimiento_grupos/datos.parquet
    sha256: b22117dee7ea393718fb8f44ba1daaaa6d0e9bd11a10d598ec63497807626944
    byte_size: 5436
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/numero_nacimientos_inscritos_ano_registro_departamento_sexo/datos.parquet
    sha256: 6e73a7142356133d686a8aea2f83ec8055905dacdbd2fa0ceff757cd6d8a075e
    byte_size: 4995
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/nacimientos_inscritos_registro_civil_departamento_grupos_edad/datos.parquet
    sha256: dfa1c53e755ac417fd5c9606449ef47a0ab0b88320225e2a2eb16a07cb693cd6
    byte_size: 8577
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/nacimientos_inscritos_ano_nacimiento_departamento_sexo/datos.parquet
    sha256: 6809f27153248c6fbb8902add35d11482cdb1f689d058035e903e2cbd59e41e6
    byte_size: 4906
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/matrimonios_realizados_ano_edad_sexo/datos.parquet
    sha256: 71cbb9423c1c58981d5fcf65cb375e26757f798229dba171e888efc6bc195dfc
    byte_size: 3192
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/matrimonios_realizados_ano_departamento/datos.parquet
    sha256: b531f66f78f60645c0c4f5ca6e92cf387a1c1232d083c7dd73f8fb050aceabbc
    byte_size: 2042
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/numero_defunciones_ano_departamento/datos.parquet
    sha256: 89f200e0a7e48e6ad32922df316f05c51480ea0ff1efc9bb05af8e0f01073a6c
    byte_size: 2236
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/numero_defunciones_ano_sexo_edad_defuncion/datos.parquet
    sha256: 29657d89b697d46a1b4f7907c3a22c43254e391e9e0888efb6ecba83a72a65d5
    byte_size: 5603
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/distribucion_porcentual_defunciones_sexo_edad/por_sexo.parquet
    sha256: b818d95df631b5f22ccc95168a2f129b58dd6113e43a68248c34d849d3264952
    byte_size: 1919
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/demografia/distribucion_porcentual_defunciones_sexo_edad/por_edad.parquet
    sha256: 08916693ffc530acde0c16b884a3e0a2ff702ab4bc35946b7a0b62ceba370e83
    byte_size: 3597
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
    ref: https://datos.bo/bundles/censo-2024/dataset
  - predicate: skos:relatedMatch
    ref: https://andres-chirinos.github.io/geodatos/odkn/udape_sig/datasets/atlas2025_pg_poblacion_2024
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '1976-01-01'
      end: '2026-12-31'
      accrual_periodicity: P1Y
---

# Demografía (`social/demografia`)

Agrupa **23 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **22** cuadros jerárquicos estándar y **1** cuadros con modelo contable, con **39,931 filas** en **24 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [social_demografia.datapackage.yaml](social_demografia.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Social](../concepts/area_social.md)

## Cuadros incluidos (23)

- `c03010101` — Población total y distribución porcentual, según departamento (estándar, 90 filas, departamento)
- `c03010102` — Población total por sexo, según área y grupos quinquenales de edad (estándar, 720 filas, nacional)
- `c03010103` — Población, densidad y tasa de crecimiento (estándar, 150 filas, departamento)
- `c03010104` — Población por área, según departamento y municipio o territorio indígena originario campesino (estándar, 3,096 filas, municipio)
- `c03010105` — Población por sexo, según departamento y municipio o territorio indígena originario campesino (estándar, 3,096 filas, municipio)
- `c03010106` — Población de 15 años o más por pertenencia o autoidentificación a alguna nación o pueblo indígena originario campesino o afroboliviano según municipio o autonomía indígena originario campesina (estándar, 6,001 filas, municipio)
- `c03010107` — Población de 6 años o más por idioma que habla según municipio o autonomía indígena originario campesina (estándar, 9,621 filas, municipio)
- `c03010108` — Población de 4 años o más por idioma que aprendió a hablar en su niñez según municipio o autonomía indígena originario campesina (estándar, 7,413 filas, municipio)
- `c03010109` — Indicadores demográficos, según departamento (estándar, 150 filas, departamento)
- `c03010110` — Indicadores de urbanización y distribución espacial de la población, según departamento (estándar, 160 filas, departamento)
- `c03010111` — Indicadores del proceso de envejecimiento de la población, según departamento (estándar, 150 filas, departamento)
- `c03010112` — Estructura del envejecimiento de la poblacion, según departamento (estándar, 180 filas, departamento)
- `c03010113` — Indicadores de fecundidad, según departamento (estándar, 90 filas, departamento)
- `c03010114` — Indicadores de mortalidad, según departamento (estándar, 150 filas, departamento)
- `c03010115` — Población extranjera residiendo en Bolivia, por sexo y país de nacimiento, según grupos quinquenales de edad (estándar, 1,196 filas, país)
- `c03010201` — Número de nacimientos inscritos por año de registro, según departamento y sexo (estándar, 935 filas, departamento)
- `c03010202` — Nacimientos inscritos en el registro civil, según departamento y grupos de edad (estándar, 2,340 filas, departamento)
- `c03010203` — Nacimientos inscritos por año de nacimiento, según departamento y sexo (estándar, 935 filas, departamento)
- `c03010204` — Matrimonios realizados por año, según edad y sexo (estándar, 364 filas, nacional)
- `c03010205` — Matrimonios realizados por año, según departamento (estándar, 234 filas, departamento)
- `c03010206` — Número de defunciones por año, según departamento (estándar, 234 filas, departamento)
- `c03010207` — Número de defunciones por año, según sexo y edad a la defunción (estándar, 1,456 filas, nacional)
- `c03010208` — Distribución porcentual de defunciones según sexo y edad (modelo, 1,170 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
