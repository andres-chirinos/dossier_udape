# Dossier de estadísticas de UDAPE (Bolivia)

## Qué es

Los 705 cuadros del [Dossier de UDAPE](https://dossier.udape.gob.bo/) (Unidad de Análisis de Políticas Sociales y Económicas de Bolivia) convertidos en tablas parquet para análisis. Cubren tres áreas:

| Área | Subáreas |
| --- | --- |
| `macroeconomico` | `real` (PIB), `externo`, `fiscal`, `monetario`, `precios`, `financiero` |
| `sectorial` | `electricidad`, `hidrocarburos`, `industria`, `agropecuario_y_forestal`, `telecomunicaciones`, `turismo`, `transporte`, `minero`, `recursos_evaporiticos` |
| `social` | `demografia`, `empleo_y_salarios`, `educacion`, `salud`, `vivienda`, `pobreza_y_desigualdad`, `proteccion_social`, `justicia_y_seguridad`, `ciudadania`, `gasto_social` |

Cada cuadro es un paquete en `datos/<area>/<subarea>/<paquete>/` con tres tipos de archivo:

- `datapackage.json`: fuente única de metadatos (columnas, notas, reglas de uso, advertencias y consultas de ejemplo).
- `readme.md`: resumen del paquete generado desde `datapackage.json`.
- `datos.parquet`: una fila por valor. Los 83 cuadros con modelo tienen en su lugar una o más tablas `<tabla>.parquet`.

### Cuadros con modelo (83 cuadros)

Los estados contables y otros cuadros complejos (cuentas nacionales, balanza de pagos, deuda, operaciones fiscales, agregados monetarios, estados financieros y transferencias municipales) no forman un árbol simple de sumas: tienen saldos con signo, resultados en cadena y detalles parciales. Cada uno se extrae con un modelo YAML en `codigo/modelos/` y se publica como una o más tablas `<tabla>.parquet`.

En estas tablas, cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey` (por ejemplo, `asiento`, `sector`, `mes` o `trimestre`). Cada recurso documenta en `datapackage.json`:

- `x-variables`: nombre y tipo de cada variable (`basica`, `compuesta`, `parcial`, `indicador`).
- `x-identidades`: relaciones entre variables como fórmulas SQL (por ejemplo, `sup_def_global = ingresos_donaciones - egresos_totales`) y los periodos donde la fuente no cuadra.

## Cómo usarlo

Las consultas usan `duckdb` desde la raíz del repositorio.

### 1. Encontrar el paquete

Hay dos índices de búsqueda. Sus columnas `texto` están en minúsculas y sin tildes.

[`datos/catalogo.csv`](datos/catalogo.csv) tiene una fila por paquete (título, unidad, periodo, territorio y desglose). Busque ahí por tema:

```sql
select paquete, titulo, unidad, anio_inicial, anio_final, territorio, desglose
from 'datos/catalogo.csv'
where texto like '%mortalidad%';
```

`datos/etiquetas.parquet` lista las categorías y variables de cada paquete. Busque ahí un producto, municipio o indicador que no figure en el título:

```sql
select paquete, columna, etiqueta
from 'datos/etiquetas.parquet'
where texto like '%quinua%';
```

Para explorar por tema, empiece en [`datos/README.md`](datos/README.md). Si no encuentra el dato en la primera búsqueda, pruebe sinónimos antes de descartarlo.

### 2. Comprobar que el paquete sirve

Abra el `readme.md` del paquete. Revise la unidad, el periodo, el territorio más detallado, las categorías y las advertencias. Cuando varios paquetes cubren el mismo tema con distinta unidad, base o periodo, el nombre de la carpeta lo indica después de `__` (por ejemplo, `__miles_bs_1990` o `__variacion_pct`).

### 3. Consultar

Copie una consulta de ejemplo del `readme.md` y adáptela. Estas reglas aplican a los paquetes estándar:

| Columna | Regla |
| --- | --- |
| `valor` | En la unidad del paquete, o en la columna `unidad` si el cuadro mezcla unidades. Nulo si la fuente no da un número (`dato_faltante` indica el motivo). |
| dimensiones | Fije o agrupe todas (`medida`, `concepto`, `sexo`, etc.). Omitir una mezcla valores distintos. |
| `*_ruta`, `nivel` | Jerarquía de categorías separada por ` > `. Use la ruta para filtrar sin ambigüedad. |
| `es_agregado` | `true` en totales, subtotales, resultados y desgloses parciales («del cual»). Filtre `false` para sumar. |
| `departamento` nulo | Total nacional si `es_agregado` es `true`; partida sin departamento si es `false`. Cuando no hay filas de total, súmelas a partir de los departamentos. |
| `oculta_en_fuente` | `true` si la fila existe en el archivo pero la web no la muestra. Compruebe qué es antes de sumarla. |
| `serie` | Series con cifras distintas para los mismos periodos. Elija una. |
| `preliminar` | La fuente puede revisar la cifra. |
| `notas` | Identificadores de las notas al pie de esa fila; el texto figura en el `readme.md`. |

En los cuadros con modelo (`x-modelo`) no hay columna `es_agregado`. Use las relaciones declaradas en el `readme.md` o en `x-identidades` sobre la tabla pivotada por `variable`:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/fiscal/operaciones_tgn__millones_bs__1990_2025/operaciones.parquet')
  on variable using first(valor)
)
select anio, sup_def_global, ingresos_donaciones - egresos_totales as calculado
from t order by anio;
```

Para inspeccionar las variables de un paquete con modelo desde SQL:

```sql
select unnest(r."x-variables", recursive := true)
from (select unnest(resources) r
      from read_json('datos/macroeconomico/fiscal/operaciones_tgn__millones_bs__1990_2025/datapackage.json'));
```

### Calidad

Los datos se extraen de hojas HTML exportadas desde Excel con formatos muy variados. La columna `revisar` de `datos/catalogo.csv` marca con `si` los paquetes con filas indistinguibles o números sin encabezado (actualmente 1 de 705). Para cifras críticas, compare con el HTML original enlazado en `sources`.

## Estructura del repositorio

| Carpeta | Contenido |
| --- | --- |
| [`datos/`](datos/README.md) | 705 paquetes publicados e índices de búsqueda. |
| `descarga/` | Respuestas de la API, HTML original de cada cuadro, `manifiesto.csv` y `cuadros.csv`. |
| [`codigo/`](codigo/README.md) | Pipeline de descarga, extracción, modelos YAML y verificación. |

## Licencia

El código y los paquetes se publican bajo [licencia MIT](LICENSE). Las cifras pertenecen a UDAPE y a las fuentes citadas en cada cuadro.

## Paquete de conocimiento ODKN (`knowledge/`)

Este fork incorpora un paquete de conocimiento **ODKN v0.4 / OKF v0.3** en [`knowledge/`](knowledge/index.md) generado de forma determinista y *fail-fast* por [`scripts/odkn/`](scripts/odkn/build.py), manteniendo `datos/`, `codigo/` y `requirements.txt` intactos.

- **URI canónica (`base_uri`)**: `https://www.andreschirinos.com/dossier_udape/knowledge/`
- **Alcance**: `1` catálogo maestro (`dim_cuadros`) + `25` datasets por subárea (`705` cuadros, `768` recursos Parquet referenciados por URL + SHA-256 sin duplicarlos), `7` clasificaciones, `6` crosswalks XKOS hacia `datos-bo/ine-dpa` (con preservación explícita `1:0` y llaves compuestas para homónimos y multi-tabla), `14` variables *Contract-First*, `6` conceptos, `9` reglas de calidad (`c01060802`, `es_agregado`, `oculta_en_fuente`, `x-identidades`, `serie`, duplicados, `1:0`, normalización municipal, países) y `3` cómputos DuckDB (`all_varchar=true`, `LEFT JOIN`, parámetros nombrados `$param`).
- **Estado de confianza Plane 2 (`.odkn/`)**: `status: draft`, `tlp_ceiling: TLP:CLEAR`, `trust_policy: gradual`, **cero `verified[]` firmados por agente**; sidecars `access` (`0.4`), `policy` (`0.3`, `authoritative: false`), `drift` y `manifest.json` (`0.3`).
- **Atribución y licencia**: metadatos y generador bajo licencia **MIT**; cifras oficiales atribuidas a **UDAPE** (`https://dossier.udape.gob.bo/`) y extracción base atribuida a **`mauforonda/dossier_udape`** (`https://github.com/mauforonda/dossier_udape`). Referencias territoriales `datos-bo/ine-dpa` fijadas al commit `8830db25da58e3a85af8944520c7d6cb309581a2` (normalizadas de CRLF a LF UTF-8 sin BOM).

### Reproducir y validar

```bash
uv sync
.venv/bin/python -m scripts.odkn.build
.venv/bin/python scripts/vendor/validate.py --strict knowledge
.venv/bin/odkn validate --check-crosswalk --strict --json knowledge
.venv/bin/odkn schema-index --check knowledge
.venv/bin/odkn profile --now 2026-12-27T05:30:00Z knowledge --json
.venv/bin/odkn verify --all --min-trust discovery knowledge
.venv/bin/pytest -q
```

### Entrada lista para `datos-bo/bundles.yaml`

Pegue el bloque bajo `external:` y reemplace `<COMMIT_SHA>` por el SHA de 40 caracteres en `main` tras fusionar el PR:

```yaml
external:
  - id: dossier-udape
    title: Dossier de Estadísticas de UDAPE (Bolivia)
    repo: https://github.com/andres-chirinos/dossier_udape.git
    sha: "<COMMIT_SHA>"
    subpath: knowledge
    status: active
    max_size_mb: 50
    attributions:
      - name: UDAPE
        role: publisher
        uri: https://dossier.udape.gob.bo/
      - name: Mauricio Foronda (mauforonda/dossier_udape)
        role: contributor
        uri: https://github.com/mauforonda/dossier_udape
      - name: Andres Chirinos
        role: curator
        uri: https://github.com/andres-chirinos/dossier_udape
    notes: "ODKN v0.4 / OKF v0.3 sobre los 705 cuadros (1,543,766 filas) en datos/, sin duplicar Parquet; CSV UTF-8 sin BOM ni CRLF, status draft, TLP:CLEAR."
```

## Explorador editorial (`dashboard/`)

El directorio [`dashboard/`](dashboard/) incluye un explorador web estático (**Astro 5 + Observable JS**, 100 % sin conexión) organizado en seis vistas (`Resumen`, `Economía`, `Sectores`, `Sociedad`, `Territorio` y `Datos`), más un buscador global con `<dialog>` nativo (`Buscar`, atajo `⌘K` / `Ctrl+K` / `/`).

- **Sincronización de solo lectura**: `dashboard/scripts/sync_data.py` lee `datos/` y `knowledge/crosswalks/` sin modificarlos y genera archivos locales (excluidos de Git en `dashboard/public/data/`) con los 768 fragmentos **CSV limpio (UTF-8)**, las 768 copias originales en **Parquet**, el catálogo, el índice de búsqueda saneado y las vistas precalculadas.
- **Visor interactivo dual**: cualquiera de los 705 cuadros se abre bajo demanda en `/datos/?cuadro=<slug>` con gráficos Observable, tabla paginada (`100` filas/página) para cuadros masivos, estado contable pivotado en los 83 cuadros con modelo y descarga directa en CSV y Parquet.
- **Territorio sin conexión**: mapa coroplético local de los 9 departamentos (`dashboard/src/data/bolivia-deptos.json`, procedente de `andres-chirinos/ine-data`) y comparativas departamentales, municipales y por ciudad capital con aviso explícito de que el Dossier no publica PIB departamental.
- **Despliegue**: `.github/workflows/deploy-pages.yml` sincroniza los datos con `uv`, compila el sitio con `SITE_URL` y `BASE_PATH`, y publica `knowledge/` junto al explorador en `dashboard/dist/knowledge/`.

### Previsualización local y pruebas

```bash
.venv/bin/python dashboard/scripts/sync_data.py
cd dashboard && npm ci
BASE_PATH=/ npm run build
node scripts/preview.mjs   # http://127.0.0.1:4329/
PLAYWRIGHT_SKIP_BUILD=1 npx playwright test
```
