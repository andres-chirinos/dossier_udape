---
type: Reference
title: Instantáneas de referencia datos-bo/ine-dpa
description: Seis archivos CSV de la División Político-Administrativa (INE) fijados al commit 8830db2 de datos-bo
  y normalizados a UTF-8 sin BOM con saltos de línea LF.
status: draft
tags:
- TLP:CLEAR
- referencia
- ine-dpa
- territorio
- bolivia
sources:
- id: datos_bo_ine_dpa
  resource: https://github.com/andres-chirinos/datos-bo/tree/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa
  title: datos-bo/ine-dpa — División Político-Administrativa INE (commit 8830db2)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
x-odkn:
  distributions:
  - path: /references/ine-dpa/departamentos.csv
    ref: https://raw.githubusercontent.com/andres-chirinos/datos-bo/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa/departamentos.csv
    sha256: 8016640f22b7396859141910e6c6bf628e71185b6300d22644b6c6445d4f7eb6
    byte_size: 582
    media_type: text/csv
  - path: /references/ine-dpa/provincias.csv
    ref: https://raw.githubusercontent.com/andres-chirinos/datos-bo/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa/provincias.csv
    sha256: bca720f88afd598e4d7c691926adaf310dee8beb3e999eaad8823c286753214b
    byte_size: 3210
    media_type: text/csv
  - path: /references/ine-dpa/municipios.csv
    ref: https://raw.githubusercontent.com/andres-chirinos/datos-bo/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa/municipios.csv
    sha256: 3c3ed0ee6466ec8b2110f1ea8359330a65b929ee8f9be756c90c4944579d3c7a
    byte_size: 16522
    media_type: text/csv
  - path: /references/ine-dpa/nombres_a_ine.csv
    ref: https://raw.githubusercontent.com/andres-chirinos/datos-bo/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa/crosswalks/nombres_a_ine.csv
    sha256: bf37d8b89704681472c8a39988a708e1920d45e065f22fb4f462208bd4f1280d
    byte_size: 643
    media_type: text/csv
  - path: /references/ine-dpa/provincias_a_ine.csv
    ref: https://raw.githubusercontent.com/andres-chirinos/datos-bo/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa/crosswalks/provincias_a_ine.csv
    sha256: b62f9d6ddd15b37802ad55257f5609419cfe6a810b92ccfe11035c807b6ccfc5
    byte_size: 5717
    media_type: text/csv
  - path: /references/ine-dpa/municipios_a_ine.csv
    ref: https://raw.githubusercontent.com/andres-chirinos/datos-bo/8830db25da58e3a85af8944520c7d6cb309581a2/knowledge/bundles/ine-dpa/crosswalks/municipios_a_ine.csv
    sha256: d7d633543f3ddc50fc0205296ccf7b10c73383e14b54bf0a093ed3a918e641f8
    byte_size: 17873
    media_type: text/csv
  relations:
  - predicate: dct:conformsTo
    ref: https://datos.bo/bundles/ine-dpa/departamentos
---

# Instantáneas de referencia `datos-bo/ine-dpa`

Se almacenan localmente bajo `references/ine-dpa/` seis instantáneas fijadas al commit `8830db25da58e3a85af8944520c7d6cb309581a2` de `andres-chirinos/datos-bo`[^datos_bo_ine_dpa] para garantizar reproducibilidad y validación 100 % offline.

Cinco de los seis archivos originales contienen terminaciones `CRLF` (`\r\n`). Antes de guardarlos se normalizaron explícitamente a `LF` (`\n`) en UTF-8 sin BOM para mantener compatibilidad estricta con `odkn==0.5.0`, `ODKN-E014` y `.gitattributes`. Los hashes de origen y locales se registran en `scripts/odkn/ref_hashes.json`.

| Archivo local | Filas | Normalización | SHA-256 origen (snippet) | SHA-256 local LF (snippet) |
| --- | ---: | --- | --- | --- |
| `departamentos.csv` | 9 | LF original | `8016640f22b7…` | `8016640f22b7…` |
| `provincias.csv` | 113 | CRLF→LF normalizado | `94b871922352…` | `bca720f88afd…` |
| `municipios.csv` | 343 | CRLF→LF normalizado | `5b6af0532043…` | `3c3ed0ee6466…` |
| `nombres_a_ine.csv` | 22 | CRLF→LF normalizado | `e1d9b599d757…` | `bf37d8b89704…` |
| `provincias_a_ine.csv` | 163 | CRLF→LF normalizado | `d987bb8837b1…` | `b62f9d6ddd15…` |
| `municipios_a_ine.csv` | 475 | CRLF→LF normalizado | `ce47107c7351…` | `d7d633543f3d…` |

[^datos_bo_ine_dpa]: Repositorio `andres-chirinos/datos-bo`, bundle `ine-dpa`, commit `8830db25da58e3a85af8944520c7d6cb309581a2`.
