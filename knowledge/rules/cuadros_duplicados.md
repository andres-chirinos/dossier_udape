---
type: Rule
title: Pares de cuadros con texto duplicado y asimetrías
description: 'Documenta los 3 pares con columna texto idéntica en catalogo.csv: c01030103/c01030105, c03030520/c03030521
  y c01010127/c01010131.'
status: draft
tags:
- TLP:CLEAR
- regla
- calidad
- cuadros_duplicados
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
---

# Pares de cuadros con texto duplicado y asimetrías

En `datos/catalogo.csv` existen 702 valores únicos de `texto` para 705 cuadros (3 pares duplicados)[^mauforonda_dossier]:

1. `c01030103` vs `c01030105`: `c01030105` (`operaciones_tgn__copia_de_c01030103`) es una copia exacta de `1,667` filas de `c01030103`.
2. `c03030520` vs `c03030521`: ambos declaran `territorio=municipio`, pero `c03030520` (432 filas) omite la columna `municipio`. En `c03030521` (864 filas), existen 4 combinaciones `(departamento=NULL, municipio IN {Cochabamba, Oruro, Potosí, Tarija})` con `es_agregado=true` que representan totales departamentales, no municipios capitales.
3. `c01010127` vs `c01010131`: ambos comparten texto normalizado, pero difieren en cobertura/contenido (VAB vs PIB, 320 vs 144 filas).

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
