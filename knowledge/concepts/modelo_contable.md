---
type: Concept
title: Cuadro con modelo contable (x-variables / x-identidades)
description: Estructura de 83 cuadros complejos (146 tablas Parquet) cuyas relaciones aritméticas y saldos se documentan
  mediante x-variables y x-identidades.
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

# Cuadro con modelo contable (x-variables / x-identidades)

Los 83 cuadros con modelo contable (146 tablas Parquet) no usan `es_agregado` sino tablas largas por `variable` con `843` identidades declaradas[^mauforonda_dossier]. Consulte la regla [identidades contables](../rules/identidades_contables.md).

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
