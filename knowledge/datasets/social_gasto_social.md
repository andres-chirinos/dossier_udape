---
type: Dataset
title: Gasto Social (social)
description: 'Conjunto de 4 cuadros UDAPE de la subárea gasto_social (social): 3 estándar y 1 con modelo contable,
  sumando 2,278 filas en 4 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- social
- gasto_social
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
  - path: /datasets/social_gasto_social.datapackage.yaml
    sha256: 43fdd152fea8c3c27a78a9fe5739ef733dc1fcf7b443aa703fa82913c3eb3032
    byte_size: 5406
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/gasto_social/gasto_publico_social/datos.parquet
    sha256: 79e5436cb592ab15b60ecae0b72f1ee8fe84512d444d2217348ec6fcc960140f
    byte_size: 6187
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/gasto_social/gasto_publico_social_infancia_ninez_adolescencia_ina/datos.parquet
    sha256: 554c224c04430562c66d688c37542811b748ed4cf5077cbc2b41a0837c28c166
    byte_size: 5824
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/gasto_social/indicadores_seguimiento_objetivos_desarrollo_sostenible/indicadores.parquet
    sha256: a68ed8ee7d0a0cd424f7d306da43b779670a766f7739354c21eb8a67dac1f036
    byte_size: 3666
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/social/gasto_social/indicadores_tablero_macroeconomico/datos.parquet
    sha256: 7e67e801ddfa49d9b8e8286e812480589032a01fe15086a53ec6347b8118ad74
    byte_size: 5604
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
      start: '2000-01-01'
      end: '2030-12-31'
      accrual_periodicity: P1Y
---

# Gasto Social (`social/gasto_social`)

Agrupa **4 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **3** cuadros jerárquicos estándar y **1** cuadros con modelo contable, con **2,278 filas** en **4 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [social_gasto_social.datapackage.yaml](social_gasto_social.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Social](../concepts/area_social.md)

## Cuadros incluidos (4)

- `c03100101` — Gasto público social (estándar, 768 filas, nacional)
- `c03100102` — Gasto público social en la infancia, niñez y adolescencia - ina (estándar, 768 filas, nacional)
- `c03100201` — Indicadores de seguimiento de los objetivos de desarrollo sostenible (modelo, 284 filas, nacional)
- `c03100202` — Indicadores del tablero macroeconómico (estándar, 458 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
