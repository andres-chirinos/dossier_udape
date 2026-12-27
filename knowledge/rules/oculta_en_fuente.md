---
type: Rule
title: Filas y variables ocultas en fuente (oculta_en_fuente)
description: Documenta las filas ocultas en Excel/HTML en 3 cuadros estándar y 42 variables ocultas en cuadros con
  modelo.
status: draft
tags:
- TLP:CLEAR
- regla
- calidad
- oculta_en_fuente
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
---

# Filas y variables ocultas en fuente (oculta_en_fuente)

La bandera `oculta_en_fuente` señala información presente en el archivo HTML pero ocultada visualmente en la web[^mauforonda_dossier]:

- **3 cuadros estándar** con columna `oculta_en_fuente`: `c01020215` (286 filas `true` / 5386 `false`), `c01030502` (182 filas `true` / 17368 `false`), `c01060807` (384 filas `true` / 1394 `false`).
- **Modelos contables**: `42` variables marcadas con `oculta_en_fuente: true` en `x-variables`.

**Regla**: inspeccione explícitamente el significado contable de estas filas o variables antes de incluirlas en agregaciones o visualizaciones.

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
