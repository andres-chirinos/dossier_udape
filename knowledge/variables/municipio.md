---
type: Variable
title: Municipio / AIOC
description: 'Nombre del municipio o autonomía indígena originario campesina presente en 56 paquetes (54 estándar
  y 2 con modelo contable: c01030804, c01030805; 57 recursos Parquet).'
status: draft
tags:
- TLP:CLEAR
- variable
- municipio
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
resource: /datasets/macroeconomico_fiscal.datapackage.yaml#c01030801/municipio
x-odkn:
  relations:
  - predicate: skos:closeMatch
    path: /classifications/ine_dpa_municipios.md
  - predicate: skos:relatedMatch
    path: /crosswalks/municipios_a_ine.md
---

# Municipio / AIOC

Presente en **56 paquetes** (**54** estándar y **2** con modelo contable: `c01030804`, `c01030805`), sumando **57 recursos Parquet** (`catalogo.csv` registra 57 filas con `territorio=municipio`; `c03030520` omite la columna `municipio` pese a declarar `territorio=municipio`). Requiere llave compuesta `<departamento>|<municipio>` vía `crosswalks/municipios_a_ine.csv` para evitar colisiones homónimas y preservar las 4 filas departamentales de `c03030521` (`es_agregado=true`) como `1:0`[^datos_bo_ine_dpa][^mauforonda_dossier].

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
