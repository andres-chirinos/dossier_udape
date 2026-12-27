---
type: Crosswalk
title: Crosswalk de municipios UDAPE a INE-DPA
description: Correspondencia exhaustiva de los 914 pares (departamento, municipio) —881 etiquetas brutas únicas—
  hacia los 343 códigos INE de 6 dígitos mediante llave compuesta sin ambigüedad homónima.
status: draft
tags:
- TLP:CLEAR
- crosswalk
- xkos
- municipios_a_ine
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
  - path: /crosswalks/municipios_a_ine.datapackage.yaml
    sha256: 2e6e8bae398740f9dc44c9b1a3d88f80e505f95d2ba336cc66acd16bf9277c84
    byte_size: 484
    standard: tableschema/datapackage
  distributions:
  - path: /crosswalks/municipios_a_ine.csv
    sha256: 072500ec007b1261447aca30842aa80028ff60bc879aa426564a972db62ee61e
    byte_size: 45343
    media_type: text/csv
  - path: /crosswalks/municipios_a_ine.parquet
    sha256: 472e54c15ceec240adac6a7a4c4adcf3cff92e34fc154e2263eebc74198832bf
    byte_size: 15505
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

# Crosswalk de municipios UDAPE a INE-DPA

Correspondencia exhaustiva de los 914 pares (departamento, municipio) —881 etiquetas brutas únicas— hacia los 343 códigos INE de 6 dígitos mediante llave compuesta sin ambigüedad homónima. [^udape_dossier] [^mauforonda_dossier] [^datos_bo_ine_dpa].

- **Total de correspondencias**: 914 (`1:0`: 14, `N:1`: 900)
- **Códigos destino únicos**: 343
- Contrato Plane 0: [municipios_a_ine.datapackage.yaml](municipios_a_ine.datapackage.yaml)
- Tablas XKOS: [municipios_a_ine.csv](municipios_a_ine.csv) y [municipios_a_ine.parquet](municipios_a_ine.parquet)
- Regla `1:0`: [Preservación de valores no mapeables](../rules/territorio_no_mapeable_1a0.md)

Usa llave compuesta `<departamento>|<municipio>` para resolver los 9 municipios homónimos de Bolivia (`El Puente`, `Entre Ríos`, `San Ignacio`, `San Javier`, `San Lorenzo`, `San Pedro`, `San Ramón`, `Santa Rosa`, `Totora`) con precisión exacta. Los mapeos normalizados (AIOC/TIOC, erratas y variantes históricas) referencian [normalizacion_municipal](../rules/normalizacion_municipal.md). Preserva `1:0` para los totales `total` autorizados y las 4 filas de `c03030521` con `departamento` nulo y `es_agregado=true` (`|Cochabamba`, `|Oruro`, `|Potosí`, `|Tarija`).

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
