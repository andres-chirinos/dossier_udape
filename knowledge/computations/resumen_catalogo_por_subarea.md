---
type: Attested Computation
title: Resumen de cuadros y filas por subárea (DuckDB)
description: Consulta DuckDB de referencia sobre dim_cuadros.csv con all_varchar=true para contabilizar cuadros,
  filas y alertas de revisión por subárea.
status: draft
tags:
- TLP:CLEAR
- computacion
- duckdb
- resumen_catalogo_por_subarea
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
runtime: duckdb/1.5.1
parameters:
- name: dim_cuadros_csv
  type: string
executor:
  resource: https://duckdb.org/
  receipt:
  - rows
  - columns
  - elapsed_ms
---

# Resumen de cuadros y filas por subárea (DuckDB)

Ejecutar con DuckDB desde `knowledge/` enlazando `$dim_cuadros_csv = 'datasets/dim_cuadros.csv'` en modo texto (`all_varchar=true`) para preservar códigos y vacíos antes de agregar[^mauforonda_dossier].

# Computation

```sql
SELECT
  area,
  subarea,
  COUNT(*) AS cuadros,
  SUM(CAST(filas AS BIGINT)) AS filas_totales,
  SUM(CASE WHEN revisar = 'si' THEN 1 ELSE 0 END) AS cuadros_revisar
FROM read_csv($dim_cuadros_csv, header=true, all_varchar=true)
GROUP BY area, subarea
ORDER BY area, subarea;
```

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
