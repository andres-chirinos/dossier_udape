---
type: Dataset
title: Recursos Evaporíticos (sectorial)
description: 'Conjunto de 4 cuadros UDAPE de la subárea recursos_evaporiticos (sectorial): 4 estándar y 0 con modelo
  contable, sumando 1,989 filas en 4 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- sectorial
- recursos_evaporiticos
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
  - path: /datasets/sectorial_recursos_evaporiticos.datapackage.yaml
    sha256: 7cc2e9f39c8f870aad5a462cc4a127c3767f335ae18aa615eafa0f600ec31d7a
    byte_size: 4490
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/recursos_evaporiticos/produccion_nacional_recursos_evaporiticos_material_catodico_celdas_e/datos.parquet
    sha256: 0361c2418fd514636cf96712bb3279722244afd8e63ce5226ae9d3105bf2f89d
    byte_size: 4877
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/recursos_evaporiticos/regalia_recursos_evaporiticos/datos.parquet
    sha256: eea44269755e9b9340d275482b8b1f57711965f84c4459f4f388d59e21f9aa48
    byte_size: 1723
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/recursos_evaporiticos/inversiones_recursos_evaporiticos/datos.parquet
    sha256: ed2d47aa2757a6653e7d2896cd6f051e73bd190064ec521cbef11b77873aaa78
    byte_size: 2068
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/recursos_evaporiticos/numero_trabajadores_recursos_evaporiticos/datos.parquet
    sha256: d5b780e38989f2db4a51d1136d508a1cbf81fdcf81e8f943c0c3a88c0326d2d1
    byte_size: 1558
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:wasDerivedFrom
    path: /datasets/dim_cuadros.md
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q750
  - predicate: dct:conformsTo
    path: /concepts/area_sectorial.md
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1M
---

# Recursos Evaporíticos (`sectorial/recursos_evaporiticos`)

Agrupa **4 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **4** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **1,989 filas** en **4 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [sectorial_recursos_evaporiticos.datapackage.yaml](sectorial_recursos_evaporiticos.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Sectorial](../concepts/area_sectorial.md)

## Cuadros incluidos (4)

- `c02090101` — Producción nacional de recursos evaporíticos, material catódico, celdas e hidróxido (estándar, 1,871 filas, nacional)
- `c02090102` — Regalía de recursos evaporíticos (estándar, 18 filas, nacional)
- `c02090103` — Inversiones en recursos evaporíticos (estándar, 64 filas, nacional)
- `c02090104` — Número de trabajadores en recursos evaporíticos (estándar, 36 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
