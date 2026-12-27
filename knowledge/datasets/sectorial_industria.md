---
type: Dataset
title: Industria Manufacturera (sectorial)
description: 'Conjunto de 3 cuadros UDAPE de la subárea industria (sectorial): 3 estándar y 0 con modelo contable,
  sumando 3,017 filas en 3 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- sectorial
- industria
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
  - path: /datasets/sectorial_industria.datapackage.yaml
    sha256: 31f44aebec4e942bcf5432a7365ab328212a9531d6b628cf78f63eea5f3a81b4
    byte_size: 3863
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/industria/indice_volumen_fisico_industria_manufacturera_invofim__base_1988_base_1990_100/datos.parquet
    sha256: 0581159cc2a59cfa6e1a67f0d2d234335379b2e5caee46726f413a184e74db33
    byte_size: 11864
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/industria/indice_volumen_fisico_industria_manufacturera_invofim__variacion_pct/datos.parquet
    sha256: 4b67bfeb7812a64a9adea2ba671b25bb487b45fda99b94755b7d3438b2f47399
    byte_size: 11055
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/industria/bolivia_base_empresarial_vigente_departamento/datos.parquet
    sha256: 350504fdd6c5a78560353c6d6e05921a95c07828e9610ece0a7af86bc814326b
    byte_size: 2044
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
      start: '1978-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1Y
---

# Industria Manufacturera (`sectorial/industria`)

Agrupa **3 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **3** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **3,017 filas** en **3 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [sectorial_industria.datapackage.yaml](sectorial_industria.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Sectorial](../concepts/area_sectorial.md)

## Cuadros incluidos (3)

- `c02030101` — Índice del volumen físico de la industria manufacturera (INVOFIM) [base_1988_base_1990_100] (estándar, 1,456 filas, nacional)
- `c02030102` — Índice del volumen físico de la industria manufacturera (INVOFIM) [variacion_pct] (estándar, 1,381 filas, nacional)
- `c02030103` — Bolivia: base empresarial vigente según departamento (estándar, 180 filas, departamento)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
