---
type: Concept
title: Cuadro jerárquico estándar
description: Estructura de 622 cuadros con archivo único datos.parquet, columna valor y jerarquía expresada mediante
  *_ruta, nivel y es_agregado.
status: draft
tags:
- TLP:CLEAR
- concepto
- udape
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
---

# Cuadro jerárquico estándar

Los 622 cuadros estándar usan un único archivo `datos.parquet`. Cuando existe `es_agregado` (499 cuadros), debe filtrarse `es_agregado = false` antes de sumar[^mauforonda_dossier].

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
