# Cómputos

Consultas DuckDB de referencia con parámetros nombrados (`$param`, `all_varchar=true` y `LEFT JOIN` preservando `1:0`). Rutas relativas al directorio `knowledge/`. Sin `attester` hasta revisión humana.

* [Resumen de cuadros y filas por subárea (DuckDB)](resumen_catalogo_por_subarea.md) — Consulta DuckDB de referencia sobre dim_cuadros.csv con all_varchar=true para contabilizar cuadros, filas y alertas de revisión por subárea.
* [Cruce departamental UDAPE a INE-DPA preservando 1:0](join_departamental_ine_dpa.md) — Consulta DuckDB de referencia que cruza valores brutos de departamento con ine_dpa_departamentos.csv mediante LEFT JOIN y all_varchar=true.
* [Cruce municipal compuesto UDAPE a INE-DPA preservando 1:0](join_municipal_ine_dpa.md) — Consulta DuckDB de referencia que cruza llaves compuestas <departamento>|<municipio> con ine_dpa_municipios.csv mediante LEFT JOIN y all_varchar=true.
