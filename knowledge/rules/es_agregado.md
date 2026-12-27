---
type: Rule
title: Filtrado obligatorio de es_agregado
description: Regla para evitar doble conteo en los 499 cuadros jerárquicos estándar que incluyen columna es_agregado.
status: draft
tags:
- TLP:CLEAR
- regla
- calidad
- es_agregado
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
---

# Filtrado obligatorio de es_agregado

En **499** de los 622 cuadros estándar existe la columna booleana `es_agregado`[^mauforonda_dossier].

- `es_agregado = true`: totales, subtotales, resultados intermedios o desgloses parciales («del cual»).
- `es_agregado = false`: hojas sumables al nivel jerárquico correspondiente.

**Regla**: filtre `es_agregado = false` antes de ejecutar sumas (`SUM(valor)`). Nunca mezcle ambos niveles.

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
