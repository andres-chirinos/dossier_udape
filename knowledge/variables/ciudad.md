---
type: Variable
title: Ciudad
description: Ciudad capital, El Alto o conurbación presente en 49 cuadros (principalmente IPC y finanzas municipales).
status: draft
tags:
- TLP:CLEAR
- variable
- ciudad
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
resource: /datasets/macroeconomico_precios.datapackage.yaml#c01050308/ciudad
x-odkn:
  relations:
  - predicate: skos:closeMatch
    path: /classifications/ine_dpa_municipios.md
  - predicate: skos:relatedMatch
    path: /crosswalks/ciudades_a_ine.md
---

# Ciudad

Mapea 10 ciudades a código INE de 6 dígitos (incluyendo `El Alto` → `020105`) y preserva 3 conurbaciones como `1:0`[^datos_bo_ine_dpa][^mauforonda_dossier].

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
