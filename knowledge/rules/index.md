# Reglas de calidad

Reglas explícitas de uso, advertencias verificadas y preservación `1:0`.

* [Cuadro c01060802 marcado con revisar=si](c01060802_revisar.md) — Advertencias verificadas en el único cuadro con revisar=si (montos negociados en bolsa - compraventa, 1992-2025).
* [Filtrado obligatorio de es_agregado](es_agregado.md) — Regla para evitar doble conteo en los 499 cuadros jerárquicos estándar que incluyen columna es_agregado.
* [Filas y variables ocultas en fuente (oculta_en_fuente)](oculta_en_fuente.md) — Documenta las filas ocultas en Excel/HTML en 3 cuadros estándar y 42 variables ocultas en cuadros con modelo.
* [Discrepancias en identidades contables (x-identidades)](identidades_contables.md) — Documenta las 152 identidades contables con no_cumple no vacío repartidas en 49 de los 83 cuadros con modelo.
* [Quiebres metodológicos en columna serie](series_metodologicas.md) — Regla de selección única cuando un cuadro contiene múltiples series superpuestas (12 cuadros estándar, p. ej. c03060101).
* [Pares de cuadros con texto duplicado y asimetrías](cuadros_duplicados.md) — Documenta los 3 pares con columna texto idéntica en catalogo.csv: c01030103/c01030105, c03030520/c03030521 y c01010127/c01010131.
* [Preservación explícita 1:0 y llaves compuestas territoriales](territorio_no_mapeable_1a0.md) — Regla de los crosswalks XKOS para preservar agregados, conurbaciones, totales y homónimos sin descarte silencioso ni pesos inventados.
* [Normalización municipal (AIOC/TIOC, erratas y variantes históricas)](normalizacion_municipal.md) — Regla para correspondencias mapeadas en municipios_a_ine.csv que normalizan denominaciones AIOC/TIOC, erratas de origen y nombres históricos.
* [Normalización de nombres de países y bloques comerciales](normalizacion_paises.md) — Regla de correspondencia ISO 3166-1 alpha-3 para la columna pais, incluyendo erratas de origen y 13 agregados 1:0.
