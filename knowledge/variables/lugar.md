---
type: Variable
title: Lugar (cuadros con modelo)
description: Columna heterogénea presente en c03040203, c03060401, c03090105 (4 recursos) que mezcla lugares de
  atención, departamentos y ciudades.
status: draft
tags:
- TLP:CLEAR
- variable
- lugar
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
resource: /datasets/social_ciudadania.datapackage.yaml#c03090105/lugar
x-odkn:
  relations:
  - predicate: skos:relatedMatch
    path: /crosswalks/lugares_a_ine.md
  - predicate: dct:conformsTo
    path: /rules/territorio_no_mapeable_1a0.md
---

# Lugar (cuadros con modelo)

Use llave compuesta `<codigo>/<recurso>|<lugar>` vía `crosswalks/lugares_a_ine.csv` para separar `c03060401/por_departamento` (2 dígitos) de `c03060401/por_ciudad` (6 dígitos) y aislar las categorías no geográficas `1:0`[^mauforonda_dossier].

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
