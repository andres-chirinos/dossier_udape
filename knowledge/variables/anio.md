---
type: Variable
title: Año
description: Año calendario o de referencia de la observación.
status: draft
tags:
- TLP:CLEAR
- variable
- anio
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
resource: /datasets/dim_cuadros.datapackage.yaml#dim_cuadros/anio_inicial
x-odkn:
  relations:
  - predicate: dct:conformsTo
    path: /classifications/frecuencias.md
---

# Año

En `dim_cuadros`, `anio_inicial` y `anio_final` se almacenan como texto para preservar los 5 cuadros sin periodo declarado (`c01040301`, `c03060207`, `c03070107`, `c03070108`, `c03070109`). En las tablas de hechos, `anio` es `SMALLINT`[^mauforonda_dossier].

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
