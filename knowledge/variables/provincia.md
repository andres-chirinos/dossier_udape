---
type: Variable
title: Provincia
description: Nombre de la provincia presente en 51 cuadros municipales.
status: draft
tags:
- TLP:CLEAR
- variable
- provincia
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
resource: /datasets/social_educacion.datapackage.yaml#c03030203/provincia
x-odkn:
  relations:
  - predicate: skos:closeMatch
    path: /classifications/ine_dpa_provincias.md
  - predicate: skos:relatedMatch
    path: /crosswalks/provincias_a_ine.md
---

# Provincia

Use llave compuesta `<departamento>|<provincia>` vía `crosswalks/provincias_a_ine.csv` para desambiguar nombres repetidos como `Cercado`[^datos_bo_ine_dpa][^mauforonda_dossier].

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
