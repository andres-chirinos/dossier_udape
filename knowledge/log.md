# Bitácora del paquete de conocimiento

## 2026-12-27

- Generación determinista del paquete ODKN v0.4 / OKF v0.3 (`status: draft`, cero `verified[]`) mediante `scripts/odkn/build.py`.
- 705 cuadros (622 estándar, 83 con modelo), 25 subáreas, 768 recursos Parquet y 1,543,766 filas verificadas contra `datos/catalogo.csv`.
- Instantáneas `datos-bo/ine-dpa` fijadas al commit `8830db25da58e3a85af8944520c7d6cb309581a2` con normalización explícita CRLF→LF y enlazadas en `references/ine_dpa.md` (`x-odkn.distributions`).
- Crosswalks XKOS 100 % verificados: `departamentos_a_ine` (24), `municipios_a_ine` (914), `provincias_a_ine` (151), `ciudades_a_ine` (13), `paises_estandar` (44), `lugares_a_ine` (40, llave `<codigo>/<recurso>|<lugar>`).
- Remediación M1 Iteración 2: `Chuquisaca|J.A. de Padilla` → `0102` (`Azurduy`), desambiguación `<codigo>/<recurso>|<lugar>` en `lugares_a_ine.csv`, `Bolivia (Reimportaciones)` → `1:1`, regla `normalizacion_municipal.md` para overrides mapeados, parámetros DuckDB nombrados (`$param`) y endurecimiento *fail-fast* (`PATH_TRAVERSAL`, tipos Parquet, `x-filas`, `x-cuadro.codigo`, `oculta_en_fuente`, espacios en blanco, IPI y LF).
- 9 reglas explícitas generadas para `c01060802` (`revisar=si`), `es_agregado` (499 cuadros), `oculta_en_fuente` (3 cuadros estándar y 42 variables de modelo), `152` discrepancias en `x-identidades`, `serie`, duplicados, `1:0`, normalización municipal y países.
