---
type: Variable
title: País socio / bloque comercial
description: País de origen o destino comercial, o bloque agregado, presente en c01020203, c01020204, c01020205.
status: draft
tags:
- TLP:CLEAR
- variable
- pais
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
resource: /datasets/macroeconomico_externo.datapackage.yaml#c01020205/pais
x-odkn:
  relations:
  - predicate: skos:relatedMatch
    path: /crosswalks/paises_estandar.md
  - predicate: dct:conformsTo
    path: /rules/normalizacion_paises.md
---

# País socio / bloque comercial

Presente en `c01020203`, `c01020204`, `c01020205` (nota: `c01020214`, `c03010115` declaran `territorio=país` en `catalogo.csv` pero omiten columna `pais`). Normalice vía `crosswalks/paises_estandar.csv` hacia ISO 3166-1 alpha-3 respetando la regla [normalizacion_paises](../rules/normalizacion_paises.md)[^mauforonda_dossier].

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
