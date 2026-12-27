---
type: Rule
title: Preservación explícita 1:0 y llaves compuestas territoriales
description: Regla de los crosswalks XKOS para preservar agregados, conurbaciones, totales y homónimos sin descarte
  silencioso ni pesos inventados.
status: draft
tags:
- TLP:CLEAR
- regla
- calidad
- territorio_no_mapeable_1a0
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
---

# Preservación explícita 1:0 y llaves compuestas territoriales

Los crosswalks hacia `ine-dpa`[^datos_bo_ine_dpa] aplican principios estrictos de preservación y desambiguación[^mauforonda_dossier]:

1. **Preservación `1:0`**: todo agregado, total, conurbación o residual (`nacional`, `bidepartamental`, `multidepartamental`, `Nacional sin departamento`, `Otros`, `total`, `Conurbación La Paz (1)`, `Conurbación La Paz(1)`, `Conurbación Santa Cruz (1)`, `consultorio`, `domicilio`, `resto_urbano`, `rural`, `urbana`, `bolivia`, `exterior`, los `total` autorizados de `c01030804`/`c01030805` y las 4 filas `|Cochabamba`, `|Oruro`, `|Potosí`, `|Tarija` exclusivamente en `c03030521` con `es_agregado=true`) mantiene `target_code=""` y `cardinality="1:0"`. Use siempre `LEFT JOIN` para conservar estas filas.
2. **Llaves compuestas contra homonimia y colisión de tablas**: `municipios_a_ine.csv` y `provincias_a_ine.csv` usan `<departamento>|<nombre>` para resolver sin ambigüedad los 9 municipios homónimos y provincias homónimas (`Cercado`). `lugares_a_ine.csv` usa `<codigo>/<recurso>|<lugar>` para separar `c03060401/por_departamento` (departamentos de 2 dígitos) de `c03060401/por_ciudad` (ciudades capitales y El Alto de 6 dígitos).
3. **Política *fail-fast***: ningún código desconocido, espacio en blanco externo o fila `|Cochabamba` fuera de `c03030521` con `es_agregado=true` se auto-cuarentena; el generador aborta con error estructurado. Las variantes municipales mapeadas (AIOC/TIOC, erratas y nombres históricos) se documentan aparte en [normalizacion_municipal](normalizacion_municipal.md).

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
