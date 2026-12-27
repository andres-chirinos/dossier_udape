---
type: Rule
title: Quiebres metodológicos en columna serie
description: Regla de selección única cuando un cuadro contiene múltiples series superpuestas (12 cuadros estándar,
  p. ej. c03060101).
status: draft
tags:
- TLP:CLEAR
- regla
- calidad
- series_metodologicas
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
---

# Quiebres metodológicos en columna serie

Existen **12** cuadros estándar con columna `serie`: `c01050108, c01050113, c02070102, c02070103, c03020202, c03060101, c03060102, c03060103, c03060218, c03060219, c03060220, c03060301`[^mauforonda_dossier].

Caso emblemático `c03060101` (pobreza y desigualdad por línea de pobreza):
- `serie = '1'`: años `1996–2018` (`323` filas con `anio` no nulo + `17` con `anio IS NULL` = `340` filas, canasta básica anterior).
- `serie = '2'`: años `2016–2025` (`170` filas, `0` nulos, canasta básica 2015–2016).

**Regla**: elija siempre una única `serie` o grafique ambas por separado; nunca concatene ni promedie series superpuestas.

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
