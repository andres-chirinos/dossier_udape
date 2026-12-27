---
type: Variable
title: Departamento
description: Nombre del departamento de Bolivia (o etiqueta agregada) presente en 270 recursos Parquet.
status: draft
tags:
- TLP:CLEAR
- variable
- departamento
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
- id: datos_bo_ine_dpa
  resource: https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa
  title: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
resource: /datasets/macroeconomico_fiscal.datapackage.yaml#c01030801/departamento
x-odkn:
  relations:
  - predicate: skos:closeMatch
    path: /classifications/ine_dpa_departamentos.md
  - predicate: skos:relatedMatch
    path: /crosswalks/departamentos_a_ine.md
---

# Departamento

Contiene 24 valores no nulos distintos (9 Title Case, 9 `snake_case` y 6 agregados `1:0`) además de nulos que representan total nacional cuando `es_agregado = true`. Use `crosswalks/departamentos_a_ine.csv` con `LEFT JOIN`[^datos_bo_ine_dpa][^mauforonda_dossier].

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
