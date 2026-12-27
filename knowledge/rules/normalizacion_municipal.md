---
type: Rule
title: Normalización municipal (AIOC/TIOC, erratas y variantes históricas)
description: Regla para correspondencias mapeadas en municipios_a_ine.csv que normalizan denominaciones AIOC/TIOC,
  erratas de origen y nombres históricos.
status: draft
tags:
- TLP:CLEAR
- regla
- calidad
- normalizacion_municipal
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

# Normalización municipal (AIOC/TIOC, erratas y variantes históricas)

Todas las entradas auditadas en `MUNICIPIO_OVERRIDES` dentro de `scripts/odkn/crosswalks.py` referencian esta regla[^mauforonda_dossier][^datos_bo_ine_dpa]:

- **Denominaciones AIOC/TIOC**: `AIOC Territorio Indígena Multiétnico` y `TIOC Territorio Indígena Multiétnico` → `080901`; `AIOC Huacaya`, `Guaraní Chaqueño de Huacaya`, `TIOC Huacaya (Villa de Huacaya)` y `Villa Huacaya` → `011002`; `AIOC Raqaypampa` y `TIOC Raqaypampa` → `031304`; `AIOC Salinas` y `TIOC Salinas` → `040801`; `AIOC Uru Chipaya` y `TIOC Uru Chipaya` → `040903`; `AIOC Jatun Ayllu Yura` y `TIOC Jatun Ayllu Yura` → `051204`; `AIOC Charagua Iyambae` y `Charagua - TIOC Iyambae` → `070702`; `AIOC Kereimba Iyaambae`, `AIOC Kereimba Iyaambae)` (paréntesis sobrante) y `Gutierrez - TIOC Kereimba Iyaambae` → `070705`.
- **Erratas y variantes ortográficas**: `Tiawanacu` → `020803`, `Huaracaje` → `080803`, `Acacio` → `051302`, `Ascención de Guarayos` / `ascencion_guarayos` / `ascension_guarayos` → `071501`, `San Perdro de Macha` → `050405`, `Santibáñez` → `030702`, `Villamojocoya` → `010303`.
- **Nombres históricos compuestos y abreviaturas**: variantes `Villa ...`, `C.` y nombres abreviados (ej. `Alto Paz` → `020105`, `Camataqui (C. Villa Abecia)` → `010901`, `Colcha "K" (Villa Martín)` → `050901`).

**Regla**: esta regla cubre únicamente correspondencias válidas hacia códigos INE de 6 dígitos (`1:1` o `N:1`). Los valores no mapeables (`1:0`) se rigen por [territorio_no_mapeable_1a0](territorio_no_mapeable_1a0.md).

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
[^datos_bo_ine_dpa]: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2) (https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa).
