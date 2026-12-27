---
type: Dataset
title: Protección Social (social)
description: 'Conjunto de 19 cuadros UDAPE de la subárea proteccion_social (social): 19 estándar y 0 con modelo
  contable, sumando 3,287 filas en 19 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- social
- proteccion_social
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
  - path: /datasets/social_proteccion_social.datapackage.yaml
    sha256: 03a28ea8055c29a7a08367c63ff4c9cb1aa0a299b17ee61f2db113e00691153a
    byte_size: 21936
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/beneficiarios_unidades_educativas_montos_bono_juancito_pinto/datos.parquet
    sha256: f25f81aef4771f2cbac5a4e05886943f2cf37dba6e5e517acc3b2caef9185da1
    byte_size: 4081
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/beneficiarios_pagos_renta_dignidad_departamento/datos.parquet
    sha256: 9598b0952b2f820b4553d7e80521eaf22940c9de3bf278960356994f6269d4e0
    byte_size: 3665
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/numero_ninas_ninos_mujeres_inscritas_bono_juana_azurduy_departamento/datos.parquet
    sha256: 60a9fac5f1bbb90560edab3d3978113b07973fe3254915a9c4fa8fc8da3e744a
    byte_size: 2786
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/medicos_contratados_bono_juana_azurduy_departamento/datos.parquet
    sha256: 67c1941b9aadc3344251b45a63f2a3a6194b0cc613b12ac85eca2ca51a2baf2f
    byte_size: 1425
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/montos_pagados_corresponsabilidades_cumplidas_bono_juana_azurduy/datos.parquet
    sha256: 9f203dea41a13e421fa3024c7bdfac403950a05d770e82ab368f44c701c5c7b0
    byte_size: 5311
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/beneficiarias_montos_pagados_paquetes_entregados_subsidio_prenatal/datos.parquet
    sha256: 26ce2efa212079db518849b457a07d4b86f53e9e868416fbded28e9e81138915
    byte_size: 3036
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/beneficiarios_montos_pagados_bono_contra_hambre_area_geografica/datos.parquet
    sha256: a746cf7fd42baf79a75c76468c8e504d82abfa6a5c162b7c5ca223c0b4626acc
    byte_size: 2595
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/beneficiarios_montos_pagados_acumulados_bono_contra_hambre_sexo/datos.parquet
    sha256: 18db2b718e6b0ce1ce6c2f5fe9aab7bb6333044852f7267e014c1178e81a62a7
    byte_size: 2335
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/beneficiarios_bono_contra_hambre_grupos_edad_departamento/datos.parquet
    sha256: 9887e341f8611c0676a3ff41db9e96cd8c0fb97fb48e092a8a2b60422ddc9bc2
    byte_size: 2134
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/porcentaje_mujeres_que_ocupan_escanos_asamblea_legislativa/datos.parquet
    sha256: f3bd9b032ddf5112d28bd805479ae876258321b7af923e78a5041b2f56c7ba60
    byte_size: 2614
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/personas_discapacidad_registradas_sistema_informacion_programa__2014_2025/datos.parquet
    sha256: d12cac3ee29c467d083b638725873b49440e68df6081b5189632b75f3167ee8d
    byte_size: 1588
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/personas_discapacidad_registradas_sistema_informacion_programa__2025_2025/datos.parquet
    sha256: cf0745c27ae49113eb7729aab1a92ad51e106b24721c27f8b70fb5b31a459f15
    byte_size: 2031
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/personas_discapacidad_registradas_sistema_informacion_programa__2024_2026/datos.parquet
    sha256: 7f8f021f60528554adb54b4a45446cce00fe3b457ec8c846769dfadace1c39dc
    byte_size: 2466
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/beneficiarios_montos_pagados_renta_solidaria_bono_mensual_para/datos.parquet
    sha256: b62ff08aaeee0aceb99963f96578e6235d19fd0c927636f1a0db8d60eca150da
    byte_size: 3225
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/numero_personas_discapacidad_beneficiadas_un_paquete_alimentario_tipo/datos.parquet
    sha256: e9f130db0e3585c3c415635536c0571313f1416b9bcb1446083100180ca8edc9
    byte_size: 2171
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/numero_adopciones_sentencia_tipo_adopcion/datos.parquet
    sha256: 6df7b5fb545de73362c5a9b52f5b08d5236d713f2173118dd0d96d76a9c84887
    byte_size: 1708
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/ninas_ninos_adolescentes_centros_acogimiento/datos.parquet
    sha256: cd2dd21f7d8fd1175378716a05b2b2fe426d42216e32fb8aa09a43e7b7564db1
    byte_size: 1282
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/personas_discapacidad_tutores_personas_discapacidad_que_trabajan/datos.parquet
    sha256: 951c69d8aeb51f66b68ac5d82c779def29ba768a5d135defa5778191fe4d26c7
    byte_size: 2477
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/proteccion_social/adultos_mayores_que_residen_centros_acogida_sexo_tipo_administracion/datos.parquet
    sha256: 792baa3ca18316c6a7f5510ceb03b59202786a397821245f46845bfc08d5153c
    byte_size: 2294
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
      start: '2006-01-01'
      end: '2026-12-31'
      accrual_periodicity: P1Y
---

# Protección Social (`social/proteccion_social`)

Agrupa **19 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **19** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **3,287 filas** en **19 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [social_proteccion_social.datapackage.yaml](social_proteccion_social.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Social](../concepts/area_social.md)

## Cuadros incluidos (19)

- `c03070101` — Beneficiarios, unidades educativas y montos del bono Juancito Pinto, según departamento (estándar, 540 filas, departamento)
- `c03070102` — Beneficiarios y pagos de la Renta Dignidad, según departamento (estándar, 324 filas, departamento)
- `c03070103` — Número de niñas, niños y mujeres inscritas al bono Juana Azurduy, según departamento (estándar, 306 filas, departamento)
- `c03070104` — Médicos contratados por el bono Juana Azurduy, según departamento (estándar, 144 filas, departamento)
- `c03070105` — Montos pagados por corresponsabilidades cumplidas del bono Juana Azurduy (*) y transferencias de recursos provenientes de los rendimientos de las reservas internacionales netas del banco central de Bolivia para el bono Juana Azurduy, según departamento (estándar, 493 filas, departamento)
- `c03070106` — Beneficiarias, montos pagados y paquetes entregados del subsidio prenatal universal por la vida, según departamento (estándar, 300 filas, departamento)
- `c03070107` — Beneficiarios y montos pagados del bono contra el hambre por área geográfica, según departamento (estándar, 60 filas, departamento)
- `c03070108` — Beneficiarios y montos pagados acumulados del bono contra el hambre por sexo, según departamento (estándar, 54 filas, departamento)
- `c03070109` — Beneficiarios del bono contra el hambre por grupos de edad, según departamento (estándar, 90 filas, departamento)
- `c03070110` — Porcentaje de mujeres que ocupan escaños en la asamblea legislativa plurinacional según cámara y porcentaje de mujeres concejalas, según departamento (estándar, 57 filas, departamento)
- `c03070111` — Personas con discapacidad registradas en el sistema de información del programa de registro único nacional de personas con discapacidad (siprunpcd), según departamento (estándar, 108 filas, departamento)
- `c03070112` — Personas con discapacidad registradas en el sistema de información del programa de registro único nacional de personas con discapacidad (siprunpcd) por tipo de discapacidad, según departamento (estándar, 63 filas, departamento)
- `c03070113` — Personas con discapacidad registradas en el sistema de información del programa de registro único nacional de personas con discapacidad (siprunpcd) y afiliados al instituto boliviano de ceguera (ibc) por grado de discapacidad, según departamento (estándar, 45 filas, departamento)
- `c03070114` — Beneficiarios y montos pagados de la renta solidaria y bono mensual para personas con discapacidad grave y muy grave, según departamento (estándar, 234 filas, departamento)
- `c03070115` — Número de personas con discapacidad beneficiadas con un paquete alimentario por tipo de discapacidad, según departamento (estándar, 144 filas, departamento)
- `c03070116` — Número de adopciones con sentencia por tipo de adopción (estándar, 18 filas, nacional)
- `c03070117` — Niñas, niños y adolescentes en centros de acogimiento (estándar, 27 filas, departamento)
- `c03070118` — Personas con discapacidad y tutores de personas con discapacidad que trabajan en entidades públicas (estándar, 160 filas, departamento)
- `c03070119` — Adultos mayores que residen en centros de acogida, por sexo y tipo de administración del centro, según departamento (estándar, 120 filas, departamento)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
