---
type: Crosswalk
title: Crosswalk de ciudades UDAPE a INE-DPA
description: Correspondencia exhaustiva de los 13 valores de la columna ciudad (9 capitales + El Alto en 1:1 y 3
  etiquetas de conurbación en 1:0).
status: draft
tags:
- TLP:CLEAR
- crosswalk
- xkos
- ciudades_a_ine
- bolivia
sources:
- id: udape_dossier
  resource: https://dossier.udape.gob.bo/
  title: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia)
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
- id: datos_bo_ine_dpa
  resource: https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa
  title: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
x-odkn:
  contracts:
  - path: /crosswalks/ciudades_a_ine.datapackage.yaml
    sha256: c41b6cba810443f517016f94e4a7276d948be64ae48d0269b3ea4648889f8734
    byte_size: 476
    standard: tableschema/datapackage
  distributions:
  - path: /crosswalks/ciudades_a_ine.csv
    sha256: 1b5ce52c0c2f4bbf453f3ec62ec3655e3109b5ca46bf265e3441be80f5c18f5f
    byte_size: 622
    media_type: text/csv
  - path: /crosswalks/ciudades_a_ine.parquet
    sha256: 141b3def0c61d112bd0c99551028dd0b2ae9cc63dc97a2fc6ff8e324a86d2972
    byte_size: 2005
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:used
    path: /classifications/ine_dpa_municipios.md
  - relation: prov:used
    path: /datasets/dim_cuadros.md
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '2012-01-01'
      end: null
      accrual_periodicity: P1Y
---

# Crosswalk de ciudades UDAPE a INE-DPA

Correspondencia exhaustiva de los 13 valores de la columna ciudad (9 capitales + El Alto en 1:1 y 3 etiquetas de conurbación en 1:0). [^udape_dossier] [^mauforonda_dossier] [^datos_bo_ine_dpa].

- **Total de correspondencias**: 13 (`1:0`: 3, `1:1`: 10)
- **Códigos destino únicos**: 10
- Contrato Plane 0: [ciudades_a_ine.datapackage.yaml](ciudades_a_ine.datapackage.yaml)
- Tablas XKOS: [ciudades_a_ine.csv](ciudades_a_ine.csv) y [ciudades_a_ine.parquet](ciudades_a_ine.parquet)
- Regla `1:0`: [Preservación de valores no mapeables](../rules/territorio_no_mapeable_1a0.md)

Mapea `El Alto` a `020105` y las 9 capitales departamentales a su municipio INE. Preserva explícitamente `1:0` para `Conurbación La Paz (1)`, `Conurbación La Paz(1)` y `Conurbación Santa Cruz (1)`.

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
