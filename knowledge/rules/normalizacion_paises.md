---
type: Rule
title: Normalización de nombres de países y bloques comerciales
description: Regla de correspondencia ISO 3166-1 alpha-3 para la columna pais, incluyendo erratas de origen y 13
  agregados 1:0.
status: draft
tags:
- TLP:CLEAR
- regla
- calidad
- normalizacion_paises
sources:
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
---

# Normalización de nombres de países y bloques comerciales

El crosswalk `paises_estandar.csv` cubre los 44 valores distintos presentes en `c01020203`, `c01020204`, `c01020205`[^mauforonda_dossier] (nota: `c01020214`, `c03010115` declaran `territorio=país` en `catalogo.csv` pero omiten columna `pais`):

- Errata de origen: `Paíaes Bajos (Holanda)` se mapea a `NLD` (`N:1`) junto con `Holanda`, `Países Bajos` y `Países Bajos (Holanda)`.
- Entidades subnacionales/compuestas: `Inglaterra` y `Reino Unido` → `GBR` (`N:1`); `Corea (Sur), República de` y `Corea del Sur` → `KOR` (`N:1`); `Bolivia (Reimportaciones)` → `BOL` (`1:1`, único origen que apunta a `BOL` en esta tabla).
- Bloques comerciales, restos y totales (`COMUNIDAD ANDINA`, `MERCOSUR`, `NAFTA`, `UNIÓN EUROPEA`, `RESTO DEL MUNDO`, `Resto`, `Resto de Países`, `Resto de los países`, `EFECTOS PERSONALES`, `REEXPORTACIONES`, `SUB-TOTAL`, `TOTAL VALOR OFICIAL`, `Total`) se preservan explícitamente como `1:0`.

[^mauforonda_dossier]: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT) (https://github.com/mauforonda/dossier_udape).
