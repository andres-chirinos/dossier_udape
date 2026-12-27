# Bitácora del paquete de conocimiento

## 2026-12-27

- Generación inicial del paquete ODKN v0.4 / OKF v0.3 (`status: draft`, cero `verified[]`) mediante `scripts/odkn/build.py`.
- 705 cuadros (622 estándar, 83 con modelo), 25 subáreas, 768 recursos Parquet y 1,543,766 filas verificadas contra `datos/catalogo.csv`.
- Instantáneas `datos-bo/ine-dpa` fijadas al commit `8830db25da58e3a85af8944520c7d6cb309581a2` con normalización explícita CRLF→LF.
- Crosswalks XKOS 100 % verificados: `departamentos_a_ine` (24), `municipios_a_ine` (914), `provincias_a_ine` (151), `ciudades_a_ine` (13), `paises_estandar` (44), `lugares_a_ine` (31).
- Reglas explícitas generadas para `c01060802` (`revisar=si`), `es_agregado` (499 cuadros), `oculta_en_fuente` (3 cuadros estándar y 42 variables de modelo), `152` discrepancias en `x-identidades` y `1:0`.
