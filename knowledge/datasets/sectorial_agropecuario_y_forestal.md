---
type: Dataset
title: Agropecuario y Forestal (sectorial)
description: 'Conjunto de 16 cuadros UDAPE de la subárea agropecuario_y_forestal (sectorial): 16 estándar y 0 con
  modelo contable, sumando 22,685 filas en 16 archivos Parquet.'
status: draft
tags:
- TLP:CLEAR
- udape
- sectorial
- agropecuario_y_forestal
- bolivia
sources:
- id: udape_dossier
  resource: https://dossier.udape.gob.bo/
  title: UDAPE — Dossier de Estadísticas Sociales y Económicas (Bolivia)
- id: mauforonda_dossier
  resource: https://github.com/mauforonda/dossier_udape
  title: Mauricio Foronda — mauforonda/dossier_udape (extracción base, licencia MIT)
generated:
  by: dossier-udape-odkn/0.1.0
  at: '2026-12-27T05:30:00Z'
x-odkn:
  contracts:
  - path: /datasets/sectorial_agropecuario_y_forestal.datapackage.yaml
    sha256: 2094641d74ac6ef98c33c7a40853f2f691681ebf14211459d748bce43b3ab9b4
    byte_size: 22868
    standard: tableschema/datapackage
  distributions:
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/superficie_cosechada_productos_agricolas__hectareas/datos.parquet
    sha256: 9575c7c79bd6ab308f2f18898cf2c26c8703972400991b884606c8bd948f491b
    byte_size: 13564
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/superficie_cosechada_productos_agricolas__estructura_pct/datos.parquet
    sha256: bcd6b383b7f91cf1a328a026c7d971a969b4cdf80d649faf8cd8fab51a4b52d3
    byte_size: 9389
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/superficie_cosechada_productos_agricolas__variacion_pct/datos.parquet
    sha256: 09591b7772951b8c9204052dd5b487d51ce30bd8fcbaed43ec93a1e52846f792
    byte_size: 12008
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/superficie_cosechada_productos_agricolas__incidencias/datos.parquet
    sha256: 9c8045ad6d70b1e52045add3bbdd8f99af92670bfde0faeb154c690bd0c8bfa7
    byte_size: 8307
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/produccion_agricola__toneladas_metricas/datos.parquet
    sha256: 6a9c9a1bbd72129c4d221e8d490ba6dae901395bf089355bb2f5b58456816780
    byte_size: 11746
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/produccion_agricola__variacion_porcentual/datos.parquet
    sha256: 359c78da059e98812941508277cd6b05ead9fdd2cb8b5a29c6db57909058f606
    byte_size: 10908
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/rendimientos_agricolas__toneladas_metricas_hectarea/datos.parquet
    sha256: b9a315b303534705da11f6ffaec6406b21cd8f0d1b209d1f5e61fb6be203321a
    byte_size: 8585
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/rendimientos_agricolas__variacion_porcentual/datos.parquet
    sha256: 2fdaf7e0c0d3ba0d92f521f51e5af45b023185595cc486228cd02d07716973f5
    byte_size: 10097
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/produccion_pecuaria_especies/datos.parquet
    sha256: 80858ecb17e997abb64bb003148e4a6c2b2c5d7fdd79d083917f1143316a9393
    byte_size: 7996
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/produccion_pecuaria_especies__variacion_porcentual/datos.parquet
    sha256: 3b1451d0103359ce116e5dfc4eb2dc6f830b377b2cedba537a4d27466646c9be
    byte_size: 6673
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_departamento__metros_cubicos_rola/datos.parquet
    sha256: 3b37df36a822800e147d23f5bc378081e5582d96a8361aba477b225f5f7eb9c0
    byte_size: 3213
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_departamento__estructura_pct/datos.parquet
    sha256: b9834e83322cfbf689b0a5a1a7bcedeebd200c277763de2ecf4bbf3b2a28483b
    byte_size: 2882
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_departamento__variacion_pct/datos.parquet
    sha256: 2af7763f53fe603d6705dc962e359777f6073830118b99a6bc229488a10669e8
    byte_size: 3256
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_especie__metros_cubicos_rola/datos.parquet
    sha256: 8c8854f4a604aa0c0c3f89f4227792dd8fcbf0671cfc1239459abdf7fde3db8b
    byte_size: 7154
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_especie__estructura_pct/datos.parquet
    sha256: 347edd7266c3994445b6130f040ef26031ea85902b809ce7fc0bc6bc7a12c0b1
    byte_size: 5444
    media_type: application/vnd.apache.parquet
  - ref: https://raw.githubusercontent.com/andres-chirinos/dossier_udape/main/datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_especie__variacion_pct/datos.parquet
    sha256: 887a20934d72bc48df2da0dba2ea568066121c5e5b587728965987b46390387c
    byte_size: 8232
    media_type: application/vnd.apache.parquet
  lineage:
  - relation: prov:wasDerivedFrom
    path: /datasets/dim_cuadros.md
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q750
  - predicate: dct:conformsTo
    path: /concepts/area_sectorial.md
  coverage:
    spatial_bbox:
    - -69.64
    - -22.9
    - -57.45
    - -9.67
    temporal:
      start: '1980-01-01'
      end: '2025-12-31'
      accrual_periodicity: P1Y
---

# Agropecuario y Forestal (`sectorial/agropecuario_y_forestal`)

Agrupa **16 cuadros** del Dossier UDAPE[^udape_dossier] normalizados en `mauforonda/dossier_udape`[^mauforonda_dossier]: **16** cuadros jerárquicos estándar y **0** cuadros con modelo contable, con **22,685 filas** en **16 archivos Parquet** referenciados por URL y hash SHA-256 sin duplicarlos dentro de `knowledge/`.

- Contrato Plane 0 (esquemas de todos los recursos): [sectorial_agropecuario_y_forestal.datapackage.yaml](sectorial_agropecuario_y_forestal.datapackage.yaml)
- Catálogo maestro: [dim_cuadros](dim_cuadros.md)
- Concepto de área: [Área Sectorial](../concepts/area_sectorial.md)

## Cuadros incluidos (16)

- `c02040101` — Superficie cosechada de productos agrícolas [hectareas] (estándar, 2,208 filas, nacional)
- `c02040102` — Superficie cosechada de productos agrícolas [estructura_pct] (estándar, 2,208 filas, nacional)
- `c02040103` — Superficie cosechada de productos agrícolas [variacion_pct] (estándar, 2,160 filas, nacional)
- `c02040104` — Superficie cosechada de productos agrícolas [incidencias] (estándar, 2,160 filas, nacional)
- `c02040105` — Producción agrícola [toneladas_metricas] (estándar, 1,840 filas, nacional)
- `c02040106` — Producción agrícola [variacion_porcentual] (estándar, 1,800 filas, nacional)
- `c02040107` — Rendimientos agrícolas [toneladas_metricas_hectarea] (estándar, 1,840 filas, nacional)
- `c02040108` — Rendimientos agrícolas [variacion_porcentual] (estándar, 1,800 filas, nacional)
- `c02040109` — Producción pecuaria por especies [1980-2025] (estándar, 1,034 filas, nacional)
- `c02040110` — Producción pecuaria por especies [variacion_porcentual] (estándar, 1,015 filas, nacional)
- `c02040111` — Volumen de madera extraída, según departamento [metros_cubicos_rola] (estándar, 280 filas, departamento)
- `c02040112` — Volumen de madera extraída, según departamento [estructura_pct] (estándar, 252 filas, departamento)
- `c02040113` — Volumen de madera extraída, según departamento [variacion_pct] (estándar, 270 filas, departamento)
- `c02040114` — Volumen de madera extraída, según especie [metros_cubicos_rola] (estándar, 1,288 filas, nacional)
- `c02040115` — Volumen de madera extraída, según especie [estructura_pct] (estándar, 1,288 filas, nacional)
- `c02040116` — Volumen de madera extraída, según especie [variacion_pct] (estándar, 1,242 filas, nacional)

[^udape_dossier]: Unidad de Análisis de Políticas Sociales y Económicas (UDAPE), Dossier de Estadísticas Sociales y Económicas.
[^mauforonda_dossier]: Repositorio base `mauforonda/dossier_udape` (licencia MIT).
