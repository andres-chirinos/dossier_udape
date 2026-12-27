---
type: Attested Computation
title: Cruce departamental UDAPE a INE-DPA preservando 1:0
description: Consulta DuckDB de referencia que cruza valores brutos de departamento con ine_dpa_departamentos.csv
  mediante LEFT JOIN y all_varchar=true.
status: draft
tags:
- TLP:CLEAR
- computacion
- duckdb
- join_departamental_ine_dpa
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
- id: datos_bo_ine_dpa
  resource: https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa
  title: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
runtime: duckdb/1.5.1
parameters:
- name: crosswalk_csv
  type: string
- name: ine_dept_csv
  type: string
executor:
  resource: https://duckdb.org/
  receipt:
  - rows
  - columns
  - elapsed_ms
---

# Cruce departamental UDAPE a INE-DPA preservando 1:0

Ejecutar con DuckDB desde `knowledge/` enlazando `$crosswalk_csv = 'crosswalks/departamentos_a_ine.csv'` y `$ine_dept_csv = 'classifications/ine_dpa_departamentos.csv'`. Emplea `all_varchar=true` para conservar ceros iniciales (`01`–`09`) y `LEFT JOIN` para no descartar las 6 filas `1:0`[^datos_bo_ine_dpa][^mauforonda_dossier].

# Computation

```sql
WITH cw AS (
  SELECT source_code, target_code, cardinality
  FROM read_csv($crosswalk_csv, header=true, all_varchar=true)
),
dpa AS (
  SELECT codigo_ine, departamento, sigla, poblacion_2024
  FROM read_csv($ine_dept_csv, header=true, all_varchar=true)
)
SELECT
  cw.source_code,
  cw.cardinality,
  cw.target_code,
  dpa.departamento AS departamento_ine,
  dpa.sigla
FROM cw
LEFT JOIN dpa ON cw.target_code = dpa.codigo_ine
ORDER BY cw.cardinality, cw.target_code, cw.source_code;
```

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
