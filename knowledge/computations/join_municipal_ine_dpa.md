---
type: Attested Computation
title: Cruce municipal compuesto UDAPE a INE-DPA preservando 1:0
description: Consulta DuckDB de referencia que cruza llaves compuestas <departamento>|<municipio> con ine_dpa_municipios.csv
  mediante LEFT JOIN y all_varchar=true.
status: draft
tags:
- TLP:CLEAR
- computacion
- duckdb
- join_municipal_ine_dpa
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
- name: ine_mun_csv
  type: string
executor:
  resource: https://duckdb.org/
  receipt:
  - rows
  - columns
  - elapsed_ms
---

# Cruce municipal compuesto UDAPE a INE-DPA preservando 1:0

Ejecutar con DuckDB desde `knowledge/` enlazando `$crosswalk_csv = 'crosswalks/municipios_a_ine.csv'` y `$ine_mun_csv = 'classifications/ine_dpa_municipios.csv'`. Usa `all_varchar=true` para preservar códigos de 6 dígitos (`010101`–`090503`), resuelve los 9 homónimos mediante llave compuesta y conserva las 14 filas `1:0` con `LEFT JOIN`[^datos_bo_ine_dpa][^mauforonda_dossier].

# Computation

```sql
WITH cw AS (
  SELECT source_code, target_code, cardinality
  FROM read_csv($crosswalk_csv, header=true, all_varchar=true)
),
dpa AS (
  SELECT codigo_ine, municipio, provincia, departamento
  FROM read_csv($ine_mun_csv, header=true, all_varchar=true)
)
SELECT
  cw.source_code,
  cw.cardinality,
  cw.target_code,
  dpa.departamento AS departamento_ine,
  dpa.municipio AS municipio_ine
FROM cw
LEFT JOIN dpa ON cw.target_code = dpa.codigo_ine
ORDER BY cw.cardinality, cw.target_code, cw.source_code;
```

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
