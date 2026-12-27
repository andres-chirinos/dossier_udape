---
type: Crosswalk
title: Crosswalk de provincias UDAPE a INE-DPA
description: Correspondencia exhaustiva de los 151 pares (departamento, provincia) —148 nombres brutos únicos— hacia
  las 113 provincias oficiales INE de 4 dígitos.
status: draft
tags:
- TLP:CLEAR
- crosswalk
- xkos
- provincias_a_ine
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
  - path: /crosswalks/provincias_a_ine.datapackage.yaml
    sha256: b3c6137a81938c6d6ce55a9a1a11e1863bbf0439b9c6c1d762ecf8cf913111b2
    byte_size: 484
    standard: tableschema/datapackage
  distributions:
  - path: /crosswalks/provincias_a_ine.csv
    sha256: 34e5774c408768bb5b0d9a0c37df911494b09e9a28965bd02e838318c1e8d4a7
    byte_size: 6493
    media_type: text/csv
  - path: /crosswalks/provincias_a_ine.parquet
    sha256: 3e81d1061038a4fda3ed3b955eadf729036b8191c38c3b3156d8cc8c72c167ee
    byte_size: 4497
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:used
    path: /classifications/ine_dpa_provincias.md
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

# Crosswalk de provincias UDAPE a INE-DPA

Correspondencia exhaustiva de los 151 pares (departamento, provincia) —148 nombres brutos únicos— hacia las 113 provincias oficiales INE de 4 dígitos. [^udape_dossier] [^mauforonda_dossier] [^datos_bo_ine_dpa].

- **Total de correspondencias**: 151 (`1:1`: 75, `N:1`: 76)
- **Códigos destino únicos**: 113
- Contrato Plane 0: [provincias_a_ine.datapackage.yaml](provincias_a_ine.datapackage.yaml)
- Tablas XKOS: [provincias_a_ine.csv](provincias_a_ine.csv) y [provincias_a_ine.parquet](provincias_a_ine.parquet)
- Regla `1:0`: [Preservación de valores no mapeables](../rules/territorio_no_mapeable_1a0.md)

Usa llave compuesta `<departamento>|<provincia>` para desambiguar provincias homónimas como `Cercado` (Cochabamba, Oruro, Tarija y Beni) y abreviaciones de fuente (`B. Boeto`, `J.A. de Padilla` → `0102` Azurduy, `TIM`, `Burnet O´Connor`).

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
