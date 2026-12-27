---
type: Rule
title: Discrepancias en identidades contables (x-identidades)
description: Documenta las 152 identidades contables con no_cumple no vacío repartidas en 49 de los 83 cuadros con
  modelo.
status: draft
tags:
- TLP:CLEAR
- regla
- calidad
- identidades_contables
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
---

# Discrepancias en identidades contables (x-identidades)

De los 83 cuadros con modelo contable, se declaran **843** identidades en `x-identidades`. **152** de ellas presentan listas `no_cumple` no vacías en **49** paquetes[^mauforonda_dossier].

Ejemplos verificados:
- `c01040502` (`reservas_1990_2012`): `netos = brutos - obligaciones` con `240` periodos discrepantes (ej. `1996-01`, `publicado=462.1`, `calculado=-304.5`).
- `c01020402` (`deuda`): saldo final vs variación contable con `35` periodos discrepantes.
- `c01040101` (`base_monetaria`): `24` meses discrepantes (ej. `2013-01`, `diferencia=-127915947.0`).
- `c01030103` (`operaciones_tgn`): recaudación tributaria 2024–2025.

**Regla**: no recalcule ni sobrescriba las cifras publicadas; reporte las diferencias observadas junto con el campo `no_cumple` de `datapackage.json`.

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
