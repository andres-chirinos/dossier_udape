---
type: Crosswalk
title: Crosswalk de columna lugar (modelos) a INE-DPA
description: Correspondencia exhaustiva de los 40 pares (<codigo>/<recurso>|<lugar>) en 4 recursos de los cuadros
  c03040203, c03060401, c03090105 hacia departamentos (2 dígitos), ciudades capitales/El Alto (6 dígitos) o 1:0
  (11 filas).
status: draft
tags:
- TLP:CLEAR
- crosswalk
- xkos
- lugares_a_ine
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
  - path: /crosswalks/lugares_a_ine.datapackage.yaml
    sha256: 3dac06aa3d1726396243febd4b98b27c77e8b3df720af0acab7cdd2a40d6a9ec
    byte_size: 482
    standard: tableschema/datapackage
  distributions:
  - path: /crosswalks/lugares_a_ine.csv
    sha256: fc778441b5b91548e27232c0708ac3adc542e19bab75996fc62e080434433141
    byte_size: 2502
    media_type: text/csv
  - path: /crosswalks/lugares_a_ine.parquet
    sha256: b0ef5dcf8b39d407ca4453b470a8fbeceaf8b1487d18d80907475b3ccbeafe71
    byte_size: 2476
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:used
    path: /classifications/ine_dpa_departamentos.md
  - relation: prov:used
    path: /classifications/ine_dpa_municipios.md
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

# Crosswalk de columna lugar (modelos) a INE-DPA

Correspondencia exhaustiva de los 40 pares (<codigo>/<recurso>|<lugar>) en 4 recursos de los cuadros c03040203, c03060401, c03090105 hacia departamentos (2 dígitos), ciudades capitales/El Alto (6 dígitos) o 1:0 (11 filas). [^udape_dossier] [^mauforonda_dossier] [^datos_bo_ine_dpa].

- **Total de correspondencias**: 40 (`1:0`: 11, `1:1`: 9, `N:1`: 20)
- **Códigos destino únicos**: 19
- Contrato Plane 0: [lugares_a_ine.datapackage.yaml](lugares_a_ine.datapackage.yaml)
- Tablas XKOS: [lugares_a_ine.csv](lugares_a_ine.csv) y [lugares_a_ine.parquet](lugares_a_ine.parquet)
- Regla `1:0`: [Preservación de valores no mapeables](../rules/territorio_no_mapeable_1a0.md)

Usa llave compuesta `<codigo>/<recurso>|<lugar>` para evitar colisiones entre `c03060401/por_departamento` (departamentos de 2 dígitos + `el_alto` → `020105`) y `c03060401/por_ciudad` (10 ciudades de 6 dígitos: `cobija` `090101`, `cochabamba` `030101`, `el_alto` `020105`, `la_paz` `020101`, `oruro` `040101`, `potosi` `050101`, `santa_cruz` `070101`, `sucre` `010101`, `tarija` `060101`, `trinidad` `080101`). Preserva `1:0` para `consultorio`, `domicilio`, `total`, `resto_urbano`, `rural`, `urbana`, `bolivia` y `exterior`.

[^udape_dossier]: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia) (https://dossier.udape.gob.bo/).
[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
