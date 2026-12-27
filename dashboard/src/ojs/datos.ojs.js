import {
  PALETTE,
  PLOT_STYLE,
  Plot,
  createOjsModule,
  d3,
  defineChart,
  defineResponsiveWidth,
  esCollator,
  fetchJson,
  fmtDec,
  fmtInt,
  fmtYearMonthEs,
  getBaseUrl,
  initTabs,
  normalizeText,
  renderEditorialTable,
  resolveDataUrl,
  toNum,
} from './runtime.js';

const CATALOG_PAGE_SIZE = 50;
const TABLE_PAGE_SIZE = 100;
const EMPTY_SENTINEL = '__EMPTY__';

const PERIOD_KEYS = new Set([
  'anio',
  'gestion',
  'periodo',
  'mes',
  'trimestre',
  'semestre',
  'inicio',
  'fin',
  'fecha',
]);

const PREF_DEFAULTS = ['total', 'todos', 'nacional', 'bolivia', 'dato_actual', 'saldo'];

const MONTH_MAP = {
  ene: 1,
  feb: 2,
  mar: 3,
  abr: 4,
  may: 5,
  mayo: 5,
  jun: 6,
  jul: 7,
  ago: 8,
  sep: 9,
  sept: 9,
  oct: 10,
  nov: 11,
  dic: 12,
};

const QUARTER_MAP = { t1: 1, t2: 2, t3: 3, t4: 4 };

const FREQ_LABELS = {
  anual: 'Anual',
  mensual: 'Mensual',
  trimestral: 'Trimestral',
  otro: 'Otro',
};

const FRIENDLY_SLUGS = {
  beni: 'Beni',
  chuquisaca: 'Chuquisaca',
  cochabamba: 'Cochabamba',
  la_paz: 'La Paz',
  oruro: 'Oruro',
  pando: 'Pando',
  potosi: 'Potosí',
  santa_cruz: 'Santa Cruz',
  tarija: 'Tarija',
  el_alto: 'El Alto',
  alto_paz: 'El Alto',
  santa_cruz_sierra: 'Santa Cruz de la Sierra',
  puerto_guayaramerin: 'Guayaramerín',
  sucre: 'Sucre',
  trinidad: 'Trinidad',
  cobija: 'Cobija',
  resto_urbano: 'Resto urbano',
  rural: 'Rural',
  urbana: 'Urbana',
  // Aggregates & generic
  total: 'Total',
  todos: 'Todos',
  nacional: 'Nacional',
  bolivia: 'Bolivia',
  bidepartamental: 'Bidepartamental',
  multidepartamental: 'Multidepartamental',
  sin_especificar: 'Sin especificar',
  dato_actual: 'Dato actual',
  linea_base: 'Línea base',
  meta_2030: 'Meta 2030',
  anual: 'Anual',
  saldo: 'Saldo',
  promedio: 'Promedio',
  // Acronyms & codes
  cmv: 'CMV',
  me: 'ME',
  mn: 'MN',
  ufv: 'UFV',
  hipc1: 'HIPC I',
  hipc2: 'HIPC II',
  mdri: 'MDRI',
  mas_alla: 'Más allá del HIPC',
  graco: 'GRACO',
  ice: 'ICE',
  idh: 'IDH',
  iehd: 'IEHD',
  ij_ipj: 'IJ–IPJ',
  it: 'IT',
  itf: 'ITF',
  iue: 'IUE',
  iva: 'IVA',
  ivme: 'IVME',
  rc_iva: 'RC-IVA',
  bcb: 'BCB',
  eif: 'EIF',
  eif_bancaria: 'EIF bancaria',
  eif_no_bancaria: 'EIF no bancaria',
  firp: 'FIRP',
  fpa: 'FPA',
  fpas: 'FPAS',
  fpieeh: 'FPIEEH',
  fondos_proteccion_me: 'Fondos de protección (ME)',
  ifd: 'IFD',
  // Accents / wording
  educacion: 'Educación',
  interes: 'Interés',
  titulos: 'Títulos',
  maiz: 'Maíz',
  indigena: 'Indígena',
  no_indigena: 'No indígena',
  rural_urbano: 'Rural / urbano',
  mujer_hombre: 'Mujer / hombre',
  administracion_general: 'Administración general',
  educacion_cultura: 'Educación y cultura',
  comercio_finanzas: 'Comercio y finanzas',
  industria_turismo: 'Industria y turismo',
  justicia_policia: 'Justicia y policía',
  mineria: 'Minería',
  recursos_hidricos: 'Recursos hídricos',
  saneamiento_basico: 'Saneamiento básico',
  defensa_nacional: 'Defensa nacional',
  urbanismo_vivienda: 'Urbanismo y vivienda',
  recursos_naturales_medio_ambiente: 'Recursos naturales y medio ambiente',
  salud_seguridad_social: 'Salud y seguridad social',
  plazo_economico: 'Plazo económico',
  regimen: 'Régimen',
  tramite: 'Trámite',
  ejecucion_penal: 'Ejecución penal',
  instruccion_anticorrupcion: 'Instrucción anticorrupción',
  instruccion_violencia_contra_mujer: 'Instrucción violencia contra la mujer',
  publico_ninez_adolescencia: 'Público niñez y adolescencia',
  sentencia_violencia_contra_mujer: 'Sentencia violencia contra la mujer',
  tribunal_sentencia_violencia_contra: 'Tribunal sentencia violencia',
  sectorial_hidrocarburos: 'Sectorial hidrocarburos',
  // Age brackets (c03010208/por_edad)
  e0: '0 años',
  e1: '1 año',
  e2: '2 años',
  e3: '3 años',
  e4: '4 años',
  e5_9: '5–9 años',
  e10_19: '10–19 años',
  e20_29: '20–29 años',
  e30_39: '30–39 años',
  e40_49: '40–49 años',
  e50_59: '50–59 años',
  e60_mas: '60 o más años',
};

const ESTANDAR_SLICE_CANDIDATES = [
  'serie',
  'area_geografica',
  'sexo',
  'medida',
  'concepto',
  'departamento',
  'municipio',
];

const CHART_SPLIT_PRIORITY = [
  'serie',
  'area_geografica',
  'sexo',
  'medida',
  'variable',
  'departamento',
  'sector',
  'moneda',
  'programa',
  'componente',
  'dato',
  'referencia',
  'regimen',
  'tramite',
  'instrumento',
  'concepto',
];

function humanizeSlug(val) {
  const low = String(val || '').toLowerCase();
  if (FRIENDLY_SLUGS[low]) return FRIENDLY_SLUGS[low];
  return String(val || '')
    .replace(/_/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .split(' ')
    .map((w, idx) => {
      const wl = w.toLowerCase();
      if (FRIENDLY_SLUGS[wl]) return FRIENDLY_SLUGS[wl];
      if (['de', 'del', 'la', 'las', 'los', 'y', 'en', 'e', 'a'].includes(wl) && idx > 0) {
        return wl;
      }
      return w.charAt(0).toUpperCase() + w.slice(1);
    })
    .join(' ');
}

function cleanCellValue(colKey, rawVal, varMap, row = null, muniMap = null, conceptoRutaAmbiguous = false) {
  if (colKey === 'concepto' && conceptoRutaAmbiguous && row?.concepto_ruta) {
    return String(row.concepto_ruta).replace(/\s*>\s*/g, ' — ').trim();
  }
  if (rawVal === null || rawVal === undefined || rawVal === '') return '';
  const str = String(rawVal).trim();
  if (colKey === 'variable' && varMap && varMap.has(str)) {
    return varMap.get(str);
  }
  if (colKey === 'municipio' && muniMap && row?.departamento) {
    const depRaw = String(row.departamento).trim();
    const mapped = muniMap[`${depRaw}|${str}`];
    if (mapped) return mapped;
  }
  const low = str.toLowerCase();
  if (str === 'true') return 'Sí';
  if (str === 'false') return 'No';
  if ((str === low || str.toUpperCase() === str) && FRIENDLY_SLUGS[low]) {
    return FRIENDLY_SLUGS[low];
  }
  if (/^[a-z0-9]+_[a-z0-9_]+$/.test(str)) {
    return humanizeSlug(str);
  }
  return rawVal;
}

function parseBool(v) {
  return String(v).trim().toLowerCase() === 'true';
}

function pickPeriodKey(cols) {
  const keys = cols.map((c) => c.key);
  if (keys.includes('inicio')) return 'inicio';
  if (keys.includes('fecha')) return 'fecha';
  if (keys.includes('anio')) return 'anio';
  if (keys.includes('gestion')) return 'gestion';
  if (keys.includes('periodo')) return 'periodo';
  return null;
}

function pickCategoryKey(cols, periodKey) {
  const skip = new Set([
    'valor',
    'unidad',
    'preliminar',
    'serie',
    periodKey,
    'mes',
    'trimestre',
    'semestre',
    'inicio',
    'fin',
  ]);
  const preferred = [
    'departamento',
    'ciudad',
    'lugar',
    'municipio',
    'variable',
    'concepto',
    'indicador',
    'rama_actividad',
    'actividad',
    'producto',
    'medida',
    'sector',
    'banco',
    'pais',
    'area_geografica',
    'sexo',
    'categoria',
  ];
  for (const p of preferred) {
    if (cols.some((c) => c.key === p && !c.interna)) return p;
  }
  const fallback = cols.find((c) => !c.interna && !skip.has(c.key) && c.tipo === 'string');
  return fallback ? fallback.key : null;
}

function formatNumberFriendly(v) {
  const n = toNum(v);
  if (n === null) return '—';
  if (Number.isInteger(n)) return fmtInt(n);
  const rawStr = typeof v === 'string' ? v.trim() : String(n);
  let srcDecimals = 0;
  if (!/e/i.test(rawStr)) {
    const dotMatch = /\.(\d+)/.exec(rawStr);
    srcDecimals = dotMatch ? dotMatch[1].replace(/0+$/, '').length : 0;
  }
  const maxDigits = Math.abs(n) < 1 ? 3 : 2;
  const digits = srcDecimals > 0 ? Math.min(srcDecimals, maxDigits) : maxDigits;
  return fmtDec(n, digits);
}

function classifyPeriodoVal(p) {
  const pl = String(p || '').trim().toLowerCase();
  if (!pl) return '';
  if (pl === 'anual') return 'anual';
  if (MONTH_MAP[pl]) return 'mensual';
  if (QUARTER_MAP[pl]) return 'trimestral';
  return 'otro';
}

function buildPeriodLabel(row, colsSet, activeFreq = null) {
  const anio = String(row.anio || row.gestion || '').trim();
  if (colsSet.has('inicio') && String(row.inicio || '').trim()) {
    return String(row.inicio).trim();
  }
  if (colsSet.has('fecha') && String(row.fecha || '').trim()) {
    return String(row.fecha).trim();
  }
  if (colsSet.has('mes') && String(row.mes || '').trim()) {
    return `${anio}-${String(row.mes).trim().padStart(2, '0')}`;
  }
  if (colsSet.has('trimestre') && String(row.trimestre || '').trim()) {
    return `${anio} T${String(row.trimestre).trim()}`;
  }
  if (colsSet.has('semestre') && String(row.semestre || '').trim()) {
    return `${anio} S${String(row.semestre).trim()}`;
  }
  if (colsSet.has('periodo') && String(row.periodo || '').trim()) {
    const p = String(row.periodo).trim();
    const pl = p.toLowerCase();
    if (activeFreq === 'anual' || p === anio) return anio || p;
    if (MONTH_MAP[pl]) return `${anio}-${String(MONTH_MAP[pl]).padStart(2, '0')}`;
    if (QUARTER_MAP[pl]) return `${anio} T${QUARTER_MAP[pl]}`;
    return anio ? `${anio} (${p})` : p;
  }
  return anio;
}

function periodSortKey(lbl) {
  const m = /^(\d{4})\s*\((.+)\)$/.exec(lbl);
  if (m) {
    const yr = Number(m[1]);
    const inner = m[2].toLowerCase();
    const mm = /(ene|feb|mar|abr|mayo?|jun|jul|ago|sept?|oct|nov|dic)[^0-9]*(\d{2,4})?/.exec(inner);
    if (mm) {
      const mon = MONTH_MAP[mm[1]];
      let subYr = yr;
      if (mm[2]) {
        const sy = Number(mm[2]);
        subYr = sy > 100 ? sy : sy < 50 ? 2000 + sy : 1900 + sy;
      }
      return [yr, subYr, mon, lbl];
    }
    return [yr, yr, 0, lbl];
  }
  const iso = /^(\d{4})-(\d{2})-(\d{2})$/.exec(lbl);
  if (iso) {
    return [Number(iso[1]), Number(iso[2]), Number(iso[3]), lbl];
  }
  const ym = /^(\d{4})-(\d{2})$/.exec(lbl);
  if (ym) {
    return [Number(ym[1]), Number(ym[2]), 0, lbl];
  }
  const yq = /^(\d{4})\s+T(\d)$/.exec(lbl);
  if (yq) {
    return [Number(yq[1]), Number(yq[2]), 0, lbl];
  }
  const ys = /^(\d{4})\s+S(\d)$/.exec(lbl);
  if (ys) {
    return [Number(ys[1]), Number(ys[2]), 0, lbl];
  }
  const y = /^(\d{4})/.exec(lbl);
  return [y ? Number(y[1]) : 0, 0, 0, lbl];
}

function comparePeriodLabels(a, b) {
  const ka = periodSortKey(a);
  const kb = periodSortKey(b);
  for (let i = 0; i < 3; i += 1) {
    if (ka[i] !== kb[i]) return ka[i] - kb[i];
  }
  return ka[3].localeCompare(kb[3], 'es');
}

function renderStateMessage(host, className, text) {
  if (!host) return;
  host.textContent = '';
  const div = document.createElement('div');
  div.className = className;
  div.textContent = text;
  host.appendChild(div);
}

export async function mountDatos() {
  let catalog;
  try {
    catalog = await fetchJson('data/catalog.json');
  } catch (err) {
    console.error(err);
    renderStateMessage(
      document.getElementById('datos-catalog-table'),
      'empty-state',
      'No se pudo cargar el catálogo de cuadros. Intente recargar la página.',
    );
    throw err;
  }
  const bySlug = new Map(catalog.map((c) => [c.slug, c]));

  const catalogView = document.getElementById('datos-catalog-view');
  const viewerView = document.getElementById('datos-viewer-view');

  // Filter elements
  const fArea = document.getElementById('filter-area');
  const fSubarea = document.getElementById('filter-subarea');
  const fTerritorio = document.getElementById('filter-territorio');
  const fFrecuencia = document.getElementById('filter-frecuencia');
  const fTipo = document.getElementById('filter-tipo');
  const fQuery = document.getElementById('filter-query');
  const fReset = document.getElementById('filter-reset');

  let catalogPage = 1;
  let catalogSortKey = 'titulo';
  let catalogSortDir = 'ascending';

  // Populate filter selects dynamically
  function fillSelect(el, values, placeholder = 'Todos') {
    if (!el) return;
    el.innerHTML = '';
    const allOpt = document.createElement('option');
    allOpt.value = '';
    allOpt.textContent = placeholder;
    el.appendChild(allOpt);
    for (const [val, label] of values) {
      const opt = document.createElement('option');
      opt.value = val;
      opt.textContent = label;
      el.appendChild(opt);
    }
  }

  fillSelect(
    fArea,
    [...new Map(catalog.map((c) => [c.areaClave, c.area])).entries()].sort((a, b) =>
      a[1].localeCompare(b[1], 'es'),
    ),
    'Todas',
  );
  fillSelect(
    fTerritorio,
    [...new Set(catalog.map((c) => c.territorio))].sort((a, b) => esCollator.compare(a, b)).map((v) => [v, v]),
    'Todos',
  );
  fillSelect(
    fFrecuencia,
    [...new Set(catalog.map((c) => c.frecuencia))].sort((a, b) => esCollator.compare(a, b)).map((v) => [v, v]),
    'Todas',
  );
  fillSelect(
    fTipo,
    [
      ['Estándar', 'Estándar'],
      ['Contable', 'Contable'],
    ],
    'Todos',
  );

  function updateSubareaOptions() {
    const areaVal = fArea?.value || '';
    const pool = areaVal ? catalog.filter((c) => c.areaClave === areaVal) : catalog;
    const prev = fSubarea?.value || '';
    const opts = [...new Map(pool.map((c) => [c.subareaClave, c.subarea])).entries()].sort(
      (a, b) => a[1].localeCompare(b[1], 'es'),
    );
    fillSelect(fSubarea, opts, 'Todas');
    if (opts.some(([k]) => k === prev) && fSubarea) fSubarea.value = prev;
  }

  function applyCatalogParamsFromUrl() {
    const params = new URLSearchParams(window.location.search);
    if (fArea && params.get('area')) fArea.value = params.get('area');
    updateSubareaOptions();
    if (fSubarea && params.get('subarea')) fSubarea.value = params.get('subarea');
    if (fTerritorio && params.get('territorio')) fTerritorio.value = params.get('territorio');
    if (fFrecuencia && params.get('frecuencia')) fFrecuencia.value = params.get('frecuencia');
    if (fTipo && params.get('tipo')) fTipo.value = params.get('tipo');
    if (fQuery && params.get('q')) fQuery.value = params.get('q');
  }

  function compareCatalogItems(a, b, key, dir) {
    const factor = dir === 'ascending' ? 1 : -1;
    if (key === 'filas') {
      const diff = a.filas - b.filas;
      if (diff !== 0) return factor * diff;
    } else {
      const diff = esCollator.compare(String(a[key] || ''), String(b[key] || ''));
      if (diff !== 0) return factor * diff;
    }
    return (
      esCollator.compare(a.titulo, b.titulo) ||
      esCollator.compare(a.subtitulo || '', b.subtitulo || '') ||
      esCollator.compare(a.periodo, b.periodo) ||
      esCollator.compare(a.unidad, b.unidad) ||
      a.filas - b.filas ||
      a.slug.localeCompare(b.slug)
    );
  }

  function renderCatalog() {
    const areaVal = fArea?.value || '';
    const subVal = fSubarea?.value || '';
    const terVal = fTerritorio?.value || '';
    const freqVal = fFrecuencia?.value || '';
    const tipoVal = fTipo?.value || '';
    const q = normalizeText(fQuery?.value || '');

    const filtered = catalog.filter((item) => {
      if (areaVal && item.areaClave !== areaVal) return false;
      if (subVal && item.subareaClave !== subVal) return false;
      if (terVal && item.territorio !== terVal) return false;
      if (freqVal && item.frecuencia !== freqVal) return false;
      if (tipoVal && item.tipo !== tipoVal) return false;
      if (q) {
        const hay = normalizeText(
          `${item.titulo} ${item.subtitulo || ''} ${item.area} ${item.subarea} ${item.territorio} ${item.unidad}`,
        );
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    const sorted = [...filtered].sort((a, b) => compareCatalogItems(a, b, catalogSortKey, catalogSortDir));

    const totalPages = Math.max(1, Math.ceil(sorted.length / CATALOG_PAGE_SIZE));
    if (catalogPage > totalPages) catalogPage = totalPages;
    const start = (catalogPage - 1) * CATALOG_PAGE_SIZE;
    const pageRows = sorted.slice(start, start + CATALOG_PAGE_SIZE);

    const kpiCount = document.getElementById('kpi-dat-filtrados');
    if (kpiCount) kpiCount.textContent = fmtInt(sorted.length);
    const kpiRows = document.getElementById('kpi-dat-filas');
    if (kpiRows) kpiRows.textContent = fmtInt(sorted.reduce((acc, r) => acc + r.filas, 0));
    const kpiStd = document.getElementById('kpi-dat-std');
    if (kpiStd) kpiStd.textContent = fmtInt(sorted.filter((r) => r.tipo === 'Estándar').length);
    const kpiMod = document.getElementById('kpi-dat-mod');
    if (kpiMod) kpiMod.textContent = fmtInt(sorted.filter((r) => r.tipo === 'Contable').length);

    renderEditorialTable('#datos-catalog-table', {
      caption: sorted.length
        ? `Mostrando ${fmtInt(start + 1)}–${fmtInt(start + pageRows.length)} de ${fmtInt(sorted.length)} cuadros disponibles`
        : 'Mostrando 0 cuadros disponibles',
      sortKey: catalogSortKey,
      sortDir: catalogSortDir,
      onSortChange: (key, dir) => {
        catalogSortKey = key;
        catalogSortDir = dir;
        catalogPage = 1;
        renderCatalog();
        document.querySelector('#datos-catalog-table th[aria-sort] .sort-btn')?.focus();
      },
      onRowClick: (row) => openCuadro(row.slug, true),
      columns: [
        {
          key: 'titulo',
          label: 'Título',
          render: (val, row) => {
            const wrap = document.createElement('div');
            const a = document.createElement('a');
            a.href = `${getBaseUrl()}datos/?cuadro=${encodeURIComponent(row.slug)}`;
            a.textContent = val;
            a.addEventListener('click', (e) => {
              e.preventDefault();
              openCuadro(row.slug, true);
            });
            wrap.appendChild(a);
            if (row.subtitulo) {
              const sub = document.createElement('span');
              sub.className = 'cell-sub';
              sub.textContent = row.subtitulo;
              wrap.appendChild(sub);
            }
            return wrap;
          },
        },
        { key: 'area', label: 'Área' },
        { key: 'subarea', label: 'Subárea' },
        { key: 'territorio', label: 'Territorio' },
        { key: 'periodo', label: 'Periodo', nowrap: true },
        { key: 'tipo', label: 'Tipo' },
        { key: 'filas', label: 'Filas', numeric: true, format: fmtInt },
      ],
      rows: pageRows,
    });

    const pagEl = document.getElementById('datos-catalog-pagination');
    if (pagEl) {
      pagEl.innerHTML = '';
      const info = document.createElement('span');
      info.textContent = `Página ${catalogPage} de ${totalPages} (${fmtInt(sorted.length)} cuadros)`;
      const acts = document.createElement('div');
      acts.className = 'pagination-actions';
      const prev = document.createElement('button');
      prev.type = 'button';
      prev.className = 'btn';
      prev.textContent = 'Anterior';
      prev.disabled = catalogPage <= 1;
      prev.addEventListener('click', () => {
        if (catalogPage > 1) {
          catalogPage -= 1;
          renderCatalog();
        }
      });
      const next = document.createElement('button');
      next.type = 'button';
      next.className = 'btn';
      next.textContent = 'Siguiente';
      next.disabled = catalogPage >= totalPages;
      next.addEventListener('click', () => {
        if (catalogPage < totalPages) {
          catalogPage += 1;
          renderCatalog();
        }
      });
      acts.append(prev, next);
      pagEl.append(info, acts);
    }
  }

  // Interactive Cuadro Viewer state
  let viewerOjs = null;
  let activeAbort = null;
  let renderSeq = 0;
  let muniMapPromise = null;
  const csvCache = new Map();

  function loadMunicipiosMap() {
    if (!muniMapPromise) {
      muniMapPromise = fetchJson('data/municipios-map.json').catch((err) => {
        muniMapPromise = null;
        throw err;
      });
    }
    return muniMapPromise;
  }

  async function loadTableRows(tabla, signal) {
    if (csvCache.has(tabla.archivoCsv)) return csvCache.get(tabla.archivoCsv);
    const res = await fetch(resolveDataUrl(tabla.archivoCsv), { signal });
    if (!res.ok) throw new Error(`Error al cargar datos (${res.status})`);
    const text = await res.text();
    const parsed = d3.csvParse(text);
    csvCache.set(tabla.archivoCsv, parsed);
    return parsed;
  }

  function showCatalog(pushUrl = false) {
    renderSeq += 1;
    if (activeAbort) {
      activeAbort.abort();
      activeAbort = null;
    }
    if (catalogView) catalogView.hidden = false;
    if (viewerView) viewerView.hidden = true;
    if (pushUrl) {
      const next = `${window.location.pathname}`;
      window.history.pushState({}, '', next);
    }
    renderCatalog();
  }

  async function openCuadro(slug, pushUrl = false) {
    const cuadro = bySlug.get(slug);
    if (!cuadro) {
      showCatalog(false);
      return;
    }

    if (pushUrl) {
      const nextUrl = `${window.location.pathname}?cuadro=${encodeURIComponent(slug)}`;
      window.history.pushState({ cuadro: slug }, '', nextUrl);
    }

    if (catalogView) catalogView.hidden = true;
    if (viewerView) viewerView.hidden = false;
    window.scrollTo({ top: 0 });

    const titleEl = document.getElementById('viewer-title');
    if (titleEl) {
      titleEl.textContent = cuadro.subtitulo ? `${cuadro.titulo} (${cuadro.subtitulo})` : cuadro.titulo;
    }

    const metaRow = document.getElementById('viewer-meta-row');
    if (metaRow) {
      metaRow.innerHTML = '';
      for (const txt of [
        cuadro.area,
        cuadro.subarea,
        cuadro.territorio,
        cuadro.frecuencia,
        cuadro.periodo,
        `${fmtInt(cuadro.filas)} filas`,
        cuadro.tipo,
      ]) {
        const pill = document.createElement('span');
        pill.className = 'pill';
        pill.textContent = txt;
        metaRow.appendChild(pill);
      }
    }

    const revCallout = document.getElementById('viewer-revision-callout');
    if (revCallout) {
      if (cuadro.enRevision && cuadro.notaRevision) {
        revCallout.textContent = cuadro.notaRevision;
        revCallout.hidden = false;
      } else {
        revCallout.hidden = true;
      }
    }

    const resumenText = document.getElementById('viewer-resumen-text');
    if (resumenText) resumenText.textContent = cuadro.resumen;
    const unidadText = document.getElementById('viewer-unidad-text');
    if (unidadText) unidadText.textContent = `Unidad: ${cuadro.unidad}`;

    const tblSelectWrap = document.getElementById('viewer-table-select-wrap');
    const tblSelect = document.getElementById('viewer-table-select');
    if (tblSelectWrap && tblSelect) {
      if (cuadro.tablas.length > 1) {
        tblSelect.innerHTML = '';
        cuadro.tablas.forEach((t, idx) => {
          const opt = document.createElement('option');
          opt.value = String(idx);
          opt.textContent = `${t.nombre} (${fmtInt(t.filas)} filas)`;
          tblSelect.appendChild(opt);
        });
        tblSelectWrap.hidden = false;
      } else {
        tblSelectWrap.hidden = true;
      }
    }

    const balanceTabBtn = document.getElementById('tab-balance');
    const balancePanel = document.getElementById('panel-balance');
    const isContable = cuadro.tipo === 'Contable';
    if (balanceTabBtn) {
      balanceTabBtn.hidden = !isContable;
    }

    const dlCsv = document.getElementById('viewer-dl-csv');
    const dlPq = document.getElementById('viewer-dl-parquet');

    let activeTableIdx = 0;

    function resetTabToDefault() {
      const targetBtn = isContable
        ? document.getElementById('tab-balance')
        : document.getElementById('tab-grafico');
      if (targetBtn) targetBtn.click();
    }

    async function renderActiveTable(tableIdx) {
      const tabla = cuadro.tablas[tableIdx];
      if (!tabla) return;

      const mySeq = ++renderSeq;
      if (activeAbort) activeAbort.abort();
      activeAbort = new AbortController();
      const { signal } = activeAbort;

      if (dlCsv) {
        dlCsv.href = resolveDataUrl(tabla.archivoCsv);
        dlCsv.setAttribute('download', `${tabla.id}.csv`);
      }
      if (dlPq) {
        dlPq.href = resolveDataUrl(tabla.archivoParquet);
        dlPq.setAttribute('download', `${tabla.id}.parquet`);
      }

      const diffNote = document.getElementById('viewer-diff-callout');
      if (diffNote) {
        if (tabla.tieneDiferencias) {
          diffNote.textContent =
            'Se identificaron diferencias en algunos periodos respecto a las sumas declaradas en la fuente original.';
          diffNote.hidden = false;
        } else {
          diffNote.hidden = true;
        }
      }

      const chartHost = document.getElementById('viewer-chart-host');
      const tableHost = document.getElementById('viewer-table-host');
      const balanceHost = document.getElementById('viewer-balance-host');
      renderStateMessage(chartHost, 'loading-state', 'Cargando cifras...');
      renderStateMessage(tableHost, 'loading-state', 'Cargando tabla...');
      renderStateMessage(balanceHost, 'loading-state', 'Cargando balance...');

      const needsMuniMap = tabla.columnas.some((c) => c.key === 'municipio');
      let rawRows;
      let muniMap = null;
      try {
        [rawRows, muniMap] = await Promise.all([
          loadTableRows(tabla, signal),
          needsMuniMap ? loadMunicipiosMap() : Promise.resolve(null),
        ]);
      } catch (err) {
        if (err?.name === 'AbortError') return;
        if (mySeq !== renderSeq) return;
        const msg = 'No se pudieron cargar los datos de esta tabla. Intente nuevamente.';
        renderStateMessage(chartHost, 'empty-state', msg);
        renderStateMessage(tableHost, 'empty-state', msg);
        renderStateMessage(balanceHost, 'empty-state', msg);
        return;
      }
      if (mySeq !== renderSeq) return;

      const varMap = new Map(tabla.variables.map((v) => [v.key, v.rotulo]));
      const visibleCols = tabla.columnas.filter((c) => !c.interna);
      const colsSet = new Set(tabla.columnas.map((c) => c.key));
      const hasAgregado = colsSet.has('es_agregado');
      const hasOculta = colsSet.has('oculta_en_fuente');
      const hasMes = colsSet.has('mes');
      const hasTrimestre = colsSet.has('trimestre');
      const periodKey = pickPeriodKey(tabla.columnas);
      const categoryKey = pickCategoryKey(tabla.columnas, periodKey);

      // Detect duplicate leaf concepto under distinct concepto_ruta (77 Estándar tables incl. c03060101)
      let conceptoRutaAmbiguous = false;
      if (colsSet.has('concepto') && colsSet.has('concepto_ruta')) {
        const seenRutas = new Map();
        for (const r of rawRows) {
          const leaf = String(r.concepto || '').trim();
          const ruta = String(r.concepto_ruta || '').trim();
          if (!leaf || !ruta) continue;
          if (!seenRutas.has(leaf)) seenRutas.set(leaf, ruta);
          else if (seenRutas.get(leaf) !== ruta) {
            conceptoRutaAmbiguous = true;
            break;
          }
        }
      }

      const cellClean = (colKey, rawVal, row = null) =>
        cleanCellValue(colKey, rawVal, varMap, row, muniMap, conceptoRutaAmbiguous);

      // Determine frequency selector mode:
      // Case A: periodo column mixes 'anual' with monthly/quarterly/other (e.g. c01020301/mensual, c01030301/flujo_caja)
      // Case B: Estándar with es_agregado + mes/trimestre having both blank-subperiod annual totals and subperiod rows (52 tables incl. c02060101)
      let freqMode = null; // null | 'periodo' | 'subperiod_agregado'
      let freqOptions = [];
      let activeFreq = null;
      if (colsSet.has('periodo')) {
        const classes = new Set(rawRows.map((r) => classifyPeriodoVal(r.periodo)).filter(Boolean));
        if (classes.size > 1 && classes.has('anual')) {
          freqMode = 'periodo';
          freqOptions = ['anual', 'mensual', 'trimestral', 'otro'].filter((k) => classes.has(k));
          activeFreq = 'anual';
        }
      } else if (!isContable && hasAgregado && (hasMes || hasTrimestre)) {
        const subKey = hasMes ? 'mes' : 'trimestre';
        const hasAnnualTotals = rawRows.some((r) => !String(r[subKey] || '').trim() && parseBool(r.es_agregado));
        const hasSubRows = rawRows.some((r) => Boolean(String(r[subKey] || '').trim()));
        if (hasAnnualTotals && hasSubRows) {
          freqMode = 'subperiod_agregado';
          freqOptions = ['anual', hasMes ? 'mensual' : 'trimestral'];
          activeFreq = 'anual';
        }
      }

      // Controls inside viewer
      const totalesWrap = document.getElementById('viewer-totales-wrap');
      const totalesCheck = document.getElementById('viewer-show-totals');
      if (totalesWrap) totalesWrap.hidden = !hasAgregado;
      if (totalesCheck) totalesCheck.checked = true;

      const ocultasWrap = document.getElementById('viewer-ocultas-wrap');
      const ocultasCheck = document.getElementById('viewer-show-hidden');
      if (ocultasWrap) ocultasWrap.hidden = !hasOculta;
      if (ocultasCheck) ocultasCheck.checked = false;

      const rowFilterInput = document.getElementById('viewer-row-search');
      if (rowFilterInput) rowFilterInput.value = '';

      const freqWrap = document.getElementById('viewer-freq-wrap');
      const freqSelect = document.getElementById('viewer-freq-select');
      if (freqWrap && freqSelect) {
        if (freqMode && freqOptions.length > 1) {
          freqSelect.innerHTML = '';
          for (const fk of freqOptions) {
            const opt = document.createElement('option');
            opt.value = fk;
            opt.textContent = FREQ_LABELS[fk] || fk;
            freqSelect.appendChild(opt);
          }
          freqSelect.value = activeFreq;
          freqWrap.hidden = false;
        } else {
          freqWrap.hidden = true;
        }
      }

      const extraDimsHost = document.getElementById('viewer-extra-dims');
      const selectedDims = new Map();
      let activeDimKeys = [];
      let currentPage = 1;

      function getFreqFilteredRows() {
        if (!freqMode || !activeFreq) return rawRows;
        if (freqMode === 'periodo') {
          return rawRows.filter((r) => classifyPeriodoVal(r.periodo) === activeFreq);
        }
        const subKey = hasMes ? 'mes' : 'trimestre';
        if (activeFreq === 'anual') {
          return rawRows.filter((r) => !String(r[subKey] || '').trim() && parseBool(r.es_agregado));
        }
        return rawRows.filter((r) => Boolean(String(r[subKey] || '').trim()));
      }

      function sortDimOptions(entries, isContableMode) {
        const rank = (lbl) => {
          const l = lbl.toLowerCase();
          if (l === 'total' || l === 'todos' || l === 'nacional / total' || l === 'total nacional') return 0;
          if (l === 'nacional' || l === 'bolivia') return 1;
          return 2;
        };
        return entries.sort((a, b) => {
          if (isContableMode || a.raw === EMPTY_SENTINEL || b.raw === EMPTY_SENTINEL) {
            const ra = rank(a.label);
            const rb = rank(b.label);
            if (ra !== rb) return ra - rb;
          }
          return esCollator.compare(a.label, b.label);
        });
      }

      function syncDimSelects() {
        if (!extraDimsHost) return;
        extraDimsHost.innerHTML = '';
        activeDimKeys = [];

        const freqRows = getFreqFilteredRows();
        if (isContable) {
          const extraDims = visibleCols.filter(
            (c) =>
              !PERIOD_KEYS.has(c.key) &&
              !['variable', 'valor', 'preliminar'].includes(c.key) &&
              c.tipo === 'string',
          );
          let working = freqRows;
          let renderIdx = 0;

          for (const col of extraDims) {
            const dimKey = col.key;
            const rawMap = new Map();
            for (const r of working) {
              const rawVal = r[dimKey] ?? '';
              if (!rawMap.has(rawVal)) {
                const lbl = rawVal === '' ? 'Total' : cellClean(dimKey, rawVal, r);
                rawMap.set(rawVal, lbl || 'Total');
              }
            }
            const distinctEntries = [...rawMap.entries()].map(([raw, label]) => ({
              raw: raw === '' ? EMPTY_SENTINEL : raw,
              matchRaw: raw,
              label,
            }));

            if (distinctEntries.length <= 1) {
              selectedDims.delete(dimKey);
              continue;
            }

            sortDimOptions(distinctEntries, true);

            let chosen = selectedDims.get(dimKey);
            if (!distinctEntries.some((e) => e.raw === chosen)) {
              const pref = PREF_DEFAULTS.find((p) =>
                distinctEntries.some((e) => e.matchRaw.toLowerCase() === p),
              );
              chosen = pref
                ? distinctEntries.find((e) => e.matchRaw.toLowerCase() === pref).raw
                : distinctEntries[0].raw;
              selectedDims.set(dimKey, chosen);
            }

            const wrap = document.createElement('div');
            wrap.className = 'field';
            const selId = renderIdx === 0 ? 'viewer-dim-select' : `viewer-dim-select-${dimKey}`;
            const lblEl = document.createElement('label');
            lblEl.htmlFor = selId;
            if (renderIdx === 0) lblEl.id = 'viewer-dim-label';
            lblEl.textContent = col.label;

            const sel = document.createElement('select');
            sel.id = selId;
            sel.dataset.dimKey = dimKey;
            for (const entry of distinctEntries) {
              const opt = document.createElement('option');
              opt.value = entry.raw;
              opt.textContent = entry.label;
              sel.appendChild(opt);
            }
            sel.value = chosen;
            sel.addEventListener('change', () => {
              selectedDims.set(dimKey, sel.value);
              syncDimSelects();
              refreshAll();
            });

            wrap.append(lblEl, sel);
            extraDimsHost.appendChild(wrap);
            activeDimKeys.push(dimKey);
            renderIdx += 1;

            const targetRaw = chosen === EMPTY_SENTINEL ? '' : chosen;
            working = working.filter((r) => (r[dimKey] ?? '') === targetRaw);
          }
        } else {
          // Estándar mode: serie (if >1, default max), primary categoryKey, and key slice dims
          const orderedKeys = [];
          if (colsSet.has('serie')) orderedKeys.push('serie');
          if (categoryKey && !orderedKeys.includes(categoryKey)) orderedKeys.push(categoryKey);
          for (const ck of ESTANDAR_SLICE_CANDIDATES) {
            if (colsSet.has(ck) && !orderedKeys.includes(ck)) {
              // Avoid giant municipio dropdowns in Estándar unless it's categoryKey or reasonable size
              if (ck === 'departamento' && rawRows.length <= 20000 && !rawRows.some((r) => !String(r.departamento || '').trim())) {
                continue;
              }
              orderedKeys.push(ck);
            }
          }

          let renderIdx = 0;
          for (const dimKey of orderedKeys) {
            const colMeta = tabla.columnas.find((c) => c.key === dimKey);
            if (!colMeta) continue;
            const rawMap = new Map();
            let hasEmpty = false;
            for (const r of freqRows) {
              const rawVal = dimKey === 'concepto' && conceptoRutaAmbiguous
                ? String(r.concepto_ruta || '').trim()
                : String(r[dimKey] ?? '');
              if (rawVal === '') {
                hasEmpty = true;
                continue;
              }
              if (!rawMap.has(rawVal)) {
                const lbl = dimKey === 'concepto' && conceptoRutaAmbiguous
                  ? rawVal.replace(/\s*>\s*/g, ' — ')
                  : cellClean(dimKey, rawVal, r);
                rawMap.set(rawVal, lbl || rawVal);
              }
            }
            const distinctCount = rawMap.size + (hasEmpty ? 1 : 0);
            if (distinctCount <= 1 || distinctCount > 450) {
              selectedDims.delete(dimKey);
              continue;
            }

            const entries = [...rawMap.entries()].map(([raw, label]) => ({ raw, label }));
            if (hasEmpty && (dimKey === 'area_geografica' || dimKey === 'departamento' || dimKey === 'sexo' || dimKey === 'medida')) {
              const emptyLbl = dimKey === 'departamento' ? 'Total nacional' : 'Nacional / Total';
              entries.unshift({ raw: EMPTY_SENTINEL, label: emptyLbl });
            }
            if (dimKey === 'serie') {
              entries.sort((a, b) => esCollator.compare(b.raw, a.raw));
            } else {
              sortDimOptions(entries, false);
            }

            let chosen = selectedDims.get(dimKey);
            const validChoices = new Set(['', ...entries.map((e) => e.raw)]);
            if (chosen === undefined || !validChoices.has(chosen)) {
              if (dimKey === 'serie') {
                chosen = entries[0].raw; // latest series by default (e.g. '2')
              } else if (dimKey === 'area_geografica' && hasEmpty) {
                chosen = EMPTY_SENTINEL; // Nacional / Total default avoids mixing National + Urban + Rural
              } else {
                chosen = ''; // Todos / Todas
              }
              selectedDims.set(dimKey, chosen);
            }

            const wrap = document.createElement('div');
            wrap.className = 'field';
            const selId = renderIdx === 0 ? 'viewer-dim-select' : `viewer-dim-select-${dimKey}`;
            const lblEl = document.createElement('label');
            lblEl.htmlFor = selId;
            if (renderIdx === 0) lblEl.id = 'viewer-dim-label';
            lblEl.textContent = colMeta.label;

            const sel = document.createElement('select');
            sel.id = selId;
            sel.dataset.dimKey = dimKey;

            const allOpt = document.createElement('option');
            allOpt.value = '';
            allOpt.textContent = dimKey === 'area_geografica' || dimKey === 'serie' ? 'Todas' : 'Todos';
            sel.appendChild(allOpt);

            for (const entry of entries) {
              const opt = document.createElement('option');
              opt.value = entry.raw;
              opt.textContent = entry.label;
              sel.appendChild(opt);
            }
            sel.value = chosen;
            sel.addEventListener('change', () => {
              selectedDims.set(dimKey, sel.value);
              refreshAll();
            });

            wrap.append(lblEl, sel);
            extraDimsHost.appendChild(wrap);
            activeDimKeys.push(dimKey);
            renderIdx += 1;
          }
        }

        extraDimsHost.hidden = activeDimKeys.length === 0;
      }

      function getFilteredRows() {
        const showTotals = !hasAgregado || (totalesCheck ? totalesCheck.checked : true);
        const showHidden = !hasOculta || (ocultasCheck ? ocultasCheck.checked : false);
        const q = normalizeText(rowFilterInput ? rowFilterInput.value : '');
        const baseRows = getFreqFilteredRows();

        return baseRows.filter((r) => {
          if (!showTotals && parseBool(r.es_agregado)) return false;
          if (!showHidden && parseBool(r.oculta_en_fuente)) return false;
          for (const dimKey of activeDimKeys) {
            const selVal = selectedDims.get(dimKey);
            if (!selVal) continue;
            const rowVal = dimKey === 'concepto' && conceptoRutaAmbiguous
              ? String(r.concepto_ruta || '').trim()
              : String(r[dimKey] ?? '');
            const expected = selVal === EMPTY_SENTINEL ? '' : selVal;
            if (rowVal !== expected) return false;
          }
          if (q) {
            let matched = false;
            for (const c of visibleCols) {
              if (normalizeText(cellClean(c.key, r[c.key], r)).includes(q)) {
                matched = true;
                break;
              }
            }
            if (!matched) return false;
          }
          return true;
        });
      }

      function renderChartView(filtered) {
        if (!chartHost) return;
        const chartNote = document.getElementById('viewer-chart-note');
        const hasValor = colsSet.has('valor');
        if (!hasValor || !filtered.length) {
          renderStateMessage(chartHost, 'empty-state', 'No hay valores numéricos suficientes para graficar.');
          if (chartNote) chartNote.textContent = '';
          return;
        }

        // Full linear scan (NO 20k truncation!)
        let rowsForChart = filtered;
        let autoDeptNote = '';
        if (
          !isContable &&
          categoryKey === 'departamento' &&
          colsSet.has('municipio') &&
          !selectedDims.get('departamento') &&
          !selectedDims.get('municipio')
        ) {
          const deptSummary = filtered.filter(
            (r) =>
              !String(r.municipio || '').trim() &&
              (!String(r.concepto_ruta || '').trim() ||
                String(r.concepto_ruta || '').trim() === 'TOTAL GOBIERNOS MUNICIPALES'),
          );
          const nonEmptyDept = deptSummary.filter((r) => String(r.departamento || '').trim());
          if (nonEmptyDept.length > 0) {
            rowsForChart = nonEmptyDept;
            const nDeps = new Set(nonEmptyDept.map((r) => r.departamento)).size;
            autoDeptNote = `Mostrando totales departamentales (${fmtInt(nDeps)} departamentos). Filtre un departamento o municipio para ver detalle. `;
          }
        }

        const numericRows = [];
        for (const r of rowsForChart) {
          const val = toNum(r.valor);
          if (val === null) continue;
          numericRows.push({ r, val });
        }
        if (!numericRows.length) {
          renderStateMessage(chartHost, 'empty-state', 'Todos los registros filtrados carecen de cifra numérica.');
          if (chartNote) chartNote.textContent = '';
          return;
        }

        if (viewerOjs) viewerOjs.runtime.dispose();
        viewerOjs = createOjsModule();
        defineResponsiveWidth(viewerOjs.main, chartHost, 280, 1080);

        if (periodKey && (periodKey === 'anio' || periodKey === 'gestion' || periodKey === 'inicio' || periodKey === 'fecha')) {
          const useDateAxis = periodKey === 'inicio' || periodKey === 'fecha';
          const useMonthly =
            !useDateAxis &&
            hasMes &&
            activeFreq !== 'anual' &&
            numericRows.some(({ r }) => String(r.mes || '').trim() !== '');
          const useQuarterly =
            !useDateAxis &&
            !useMonthly &&
            hasTrimestre &&
            activeFreq !== 'anual' &&
            numericRows.some(({ r }) => String(r.trimestre || '').trim() !== '');
          const usePeriodoSub =
            !useDateAxis &&
            !useMonthly &&
            !useQuarterly &&
            colsSet.has('periodo') &&
            (activeFreq === 'mensual' || activeFreq === 'trimestral');

          function getTimeCoord(r) {
            if (useDateAxis) {
              const s = String(r[periodKey] || '').trim();
              const d = new Date(`${s}T00:00:00Z`);
              return Number.isNaN(d.getTime()) ? null : { x: d.getTime(), xObj: d, xLabel: s };
            }
            const yr = toNum(r.anio ?? r.gestion ?? r[periodKey]);
            if (yr === null) return null;
            if (useMonthly && r.mes) {
              const mo = toNum(r.mes);
              if (mo) return { x: yr + (mo - 1) / 12, xObj: yr + (mo - 1) / 12, xLabel: fmtYearMonthEs(yr, mo) };
            }
            if (useQuarterly && r.trimestre) {
              const q = toNum(r.trimestre);
              if (q) return { x: yr + (q - 1) * 0.25, xObj: yr + (q - 1) * 0.25, xLabel: `${yr} T${q}` };
            }
            if (usePeriodoSub && r.periodo) {
              const pl = String(r.periodo).trim().toLowerCase();
              if (activeFreq === 'mensual' && MONTH_MAP[pl]) {
                const mo = MONTH_MAP[pl];
                return { x: yr + (mo - 1) / 12, xObj: yr + (mo - 1) / 12, xLabel: fmtYearMonthEs(yr, mo) };
              }
              if (activeFreq === 'trimestral' && QUARTER_MAP[pl]) {
                const q = QUARTER_MAP[pl];
                return { x: yr + (q - 1) * 0.25, xObj: yr + (q - 1) * 0.25, xLabel: `${yr} T${q}` };
              }
            }
            return { x: yr, xObj: yr, xLabel: String(yr) };
          }

          function buildBuckets(catFn) {
            const buckets = new Map();
            const counts = new Map();
            const topLevel = new Map();
            for (const { r, val } of numericRows) {
              const tc = getTimeCoord(r);
              if (!tc) continue;
              const cat = catFn(r) || 'Serie';
              const key = `${tc.x}||${cat}`;
              counts.set(cat, (counts.get(cat) || 0) + 1);
              if (!topLevel.has(cat)) topLevel.set(cat, !cat.includes(' — '));
              let b = buckets.get(key);
              if (!b) {
                b = { x: tc.x, xObj: tc.xObj, xLabel: tc.xLabel, cat, vals: [] };
                buckets.set(key, b);
              }
              b.vals.push(val);
            }
            let maxDup = 1;
            for (const b of buckets.values()) {
              if (b.vals.length > maxDup) maxDup = b.vals.length;
            }
            return { buckets, counts, topLevel, maxDup };
          }

          const baseCatFn = (r) =>
            categoryKey ? cellClean(categoryKey, r[categoryKey], r) : 'Serie';
          let res = buildBuckets(baseCatFn);

          // Zero-silent-averaging: attempt splitting by a varying secondary dimension first
          let splitLabel = '';
          if (res.maxDup > 1) {
            for (const sd of CHART_SPLIT_PRIORITY) {
              if (sd === categoryKey || !colsSet.has(sd)) continue;
              const distinctSd = new Set(numericRows.map(({ r }) => String(r[sd] ?? '')));
              if (distinctSd.size <= 1 || distinctSd.size > 12) continue;
              const tryFn = (r) => {
                const base = baseCatFn(r);
                const rawSv = r[sd];
                const sv = rawSv === '' || rawSv === null || rawSv === undefined
                  ? (sd === 'area_geografica' || sd === 'departamento' ? 'Nacional' : 'Total')
                  : cellClean(sd, rawSv, r);
                return distinctSd.size > 1 && base !== 'Serie' && countsSingleBase()
                  ? sv
                  : `${base} · ${sv}`;
              };
              function countsSingleBase() {
                return res.counts.size === 1;
              }
              const attempt = buildBuckets(tryFn);
              if (attempt.maxDup === 1 && attempt.counts.size <= 12) {
                res = attempt;
                const sdMeta = tabla.columnas.find((c) => c.key === sd);
                splitLabel = sdMeta ? sdMeta.label : sd;
                break;
              }
            }
          }

          const isAveraged = res.maxDup > 1;
          if (isAveraged && cuadro.unidad === 'Unidad según serie') {
            const variesConcept =
              (colsSet.has('concepto') && new Set(numericRows.map(({ r }) => r.concepto)).size > 1) ||
              (colsSet.has('medida') && new Set(numericRows.map(({ r }) => r.medida)).size > 1);
            if (variesConcept) {
              renderStateMessage(
                chartHost,
                'empty-state',
                'Esta tabla reúne series con unidades distintas. Seleccione un concepto o medida en los filtros superiores para graficar cifras exactas.',
              );
              if (chartNote) chartNote.textContent = '';
              return;
            }
          }

          // Prioritize top-level (non-prefixed) series stably so e.g. Incidencia de pobreza (%) is always visible
          const sortedCats = [...res.counts.entries()].sort((a, b) => {
            const ta = res.topLevel.get(a[0]) ? 0 : 1;
            const tb = res.topLevel.get(b[0]) ? 0 : 1;
            if (ta !== tb) return ta - tb;
            return b[1] - a[1];
          });
          const maxSeries = splitLabel ? 12 : 6;
          const topCats = sortedCats.slice(0, maxSeries).map(([k]) => k);
          const topSet = new Set(topCats);

          const plotRows = [];
          for (const b of res.buckets.values()) {
            if (!topSet.has(b.cat)) continue;
            const v = b.vals.reduce((acc, n) => acc + n, 0) / b.vals.length;
            plotRows.push({ x: b.xObj, xOrder: b.x, xLabel: b.xLabel, cat: b.cat, valor: v });
          }
          plotRows.sort((a, b) => a.xOrder - b.xOrder || esCollator.compare(a.cat, b.cat));

          if (chartNote) {
            if (isAveraged) {
              chartNote.textContent = `${autoDeptNote}Promedio simple de múltiples cortes (${fmtInt(res.maxDup)} filas por periodo). Seleccione filtros arriba para ver cifras exactas.`;
            } else {
              const splitInfo = splitLabel ? ` Separado por ${splitLabel.toLowerCase()}.` : '';
              const capInfo =
                res.counts.size > maxSeries
                  ? ` Mostrando ${topCats.length} de ${fmtInt(res.counts.size)} series.`
                  : '';
              chartNote.textContent = `${autoDeptNote}${fmtInt(numericRows.length)} cifras exactas graficadas.${splitInfo}${capInfo}`;
            }
          }

          const isSubAnnual = useMonthly || useQuarterly || usePeriodoSub;
          const yLabel = isAveraged ? `Promedio · ${cuadro.unidad}` : cuadro.unidad;

          defineChart(
            viewerOjs.main,
            'viewerPlot',
            chartHost,
            (width) =>
              Plot.plot({
                width,
                height: 310,
                marginLeft: 64,
                marginBottom: 38,
                style: PLOT_STYLE,
                x: {
                  label: useDateAxis ? 'Fecha' : isSubAnnual ? 'Periodo' : 'Año',
                  tickFormat: useDateAxis ? undefined : isSubAnnual ? (d) => String(Math.floor(d)) : 'd',
                },
                y: { grid: true, label: yLabel },
                color: {
                  legend: topCats.length > 1,
                  range: [
                    PALETTE.accent,
                    PALETTE.danger,
                    PALETTE.warn,
                    PALETTE.green,
                    PALETTE.purple,
                    PALETTE.inkMuted,
                    PALETTE.cyan,
                    '#8C5A4B',
                  ],
                },
                marks: [
                  Plot.ruleY([0], { stroke: PALETTE.borderStrong }),
                  Plot.lineY(plotRows, {
                    x: 'x',
                    y: 'valor',
                    stroke: topCats.length > 1 ? 'cat' : PALETTE.accent,
                    strokeWidth: 2,
                  }),
                  Plot.dot(plotRows, {
                    x: 'x',
                    y: 'valor',
                    fill: topCats.length > 1 ? 'cat' : PALETTE.accent,
                    r: plotRows.length > 150 ? 1.5 : 2.8,
                    channels: {
                      Periodo: 'xLabel',
                      Serie: 'cat',
                    },
                    tip: {
                      format: {
                        x: false,
                        Periodo: true,
                        Serie: topCats.length > 1,
                        y: (d) => formatNumberFriendly(d),
                      },
                    },
                  }),
                ],
              }),
            ['width'],
          );
        } else {
          // Cross-section bar chart with explicit duplicate disclosure
          const agg = new Map();
          for (const { r, val } of numericRows) {
            const label = categoryKey ? cellClean(categoryKey, r[categoryKey], r) : 'Valor';
            const k = label || 'Total';
            const cur = agg.get(k) || { label: k, sum: 0, n: 0 };
            cur.sum += val;
            cur.n += 1;
            agg.set(k, cur);
          }
          const maxDup = Math.max(...[...agg.values()].map((x) => x.n));
          const barRows = [...agg.values()]
            .map((x) => ({ label: x.label, valor: x.sum / x.n }))
            .sort((a, b) => b.valor - a.valor)
            .slice(0, 15);
          if (chartNote) {
            chartNote.textContent =
              maxDup > 1
                ? `Promedio simple de múltiples cortes (${fmtInt(maxDup)} filas por categoría) en las ${barRows.length} categorías principales.`
                : `Cifras exactas de las ${barRows.length} categorías principales.`;
          }
          defineChart(
            viewerOjs.main,
            'viewerPlot',
            chartHost,
            (width) =>
              Plot.plot({
                width,
                height: Math.max(240, barRows.length * 24 + 50),
                marginLeft: Math.min(200, Math.round(width * 0.42)),
                style: PLOT_STYLE,
                x: { grid: true, label: maxDup > 1 ? `Promedio · ${cuadro.unidad}` : cuadro.unidad },
                y: { label: null },
                marks: [
                  Plot.barX(barRows, {
                    y: 'label',
                    x: 'valor',
                    sort: { y: '-x' },
                    fill: PALETTE.accent,
                    tip: { format: { x: (d) => formatNumberFriendly(d) } },
                  }),
                ],
              }),
            ['width'],
          );
        }
      }

      function renderBalanceView(filtered) {
        if (!balanceHost || !isContable) return;
        const hasVar = colsSet.has('variable');
        const hasVal = colsSet.has('valor');
        if (!hasVar || !hasVal) {
          renderStateMessage(balanceHost, 'empty-state', 'Este recurso no tiene estructura pivotable por concepto.');
          return;
        }

        const periodLabels = [
          ...new Set(filtered.map((r) => buildPeriodLabel(r, colsSet, activeFreq)).filter(Boolean)),
        ].sort(comparePeriodLabels);
        const shownPeriods = periodLabels.slice(-12);
        const periodSet = new Set(shownPeriods);

        const pivotMap = new Map();
        const varOrder = [];
        for (const v of tabla.variables) {
          if (!pivotMap.has(v.key)) {
            pivotMap.set(v.key, { label: v.rotulo, tipo: v.tipo, vals: {}, multi: {} });
            varOrder.push(v.key);
          }
        }

        let collisionCount = 0;
        for (const r of filtered) {
          const p = buildPeriodLabel(r, colsSet, activeFreq);
          if (!periodSet.has(p)) continue;
          const vk = r.variable || '';
          if (!pivotMap.has(vk)) {
            pivotMap.set(vk, {
              label: cellClean('variable', vk, r),
              tipo: 'Partida',
              vals: {},
              multi: {},
            });
            varOrder.push(vk);
          }
          const rec = pivotMap.get(vk);
          if (Object.prototype.hasOwnProperty.call(rec.vals, p)) {
            collisionCount += 1;
            rec.vals[p] = null;
            rec.multi[p] = true;
          } else {
            rec.vals[p] = r.valor;
          }
        }

        const rows = varOrder
          .map((vk) => {
            const rec = pivotMap.get(vk);
            const rowObj = { concepto: rec.label, _tipo: rec.tipo, _multi: rec.multi };
            let anyVal = false;
            for (const p of shownPeriods) {
              rowObj[`p_${p}`] = rec.multi[p] ? 'Múltiple' : (rec.vals[p] ?? null);
              if (rec.multi[p] || (rec.vals[p] !== undefined && rec.vals[p] !== '')) anyVal = true;
            }
            return anyVal ? rowObj : null;
          })
          .filter(Boolean);

        const cols = [
          { key: 'concepto', label: 'Concepto', sortable: false },
          ...shownPeriods.map((p) => ({
            key: `p_${p}`,
            label: p,
            numeric: true,
            sortable: false,
            nowrap: true,
            format: (v, row) => (row._multi?.[p] ? 'Múltiple' : formatNumberFriendly(v)),
          })),
        ];

        const periodCountLabel = shownPeriods.length === 1 ? '1 periodo' : `${shownPeriods.length} periodos`;
        const biweeklyNote =
          colsSet.has('inicio') && colsSet.has('fin') ? ' · Fechas de inicio de quincena' : '';
        const capText =
          periodLabels.length > shownPeriods.length
            ? `Estado contable (${shownPeriods[0]}–${shownPeriods[shownPeriods.length - 1]}, últimos ${shownPeriods.length} de ${periodLabels.length} periodos)${biweeklyNote}. Descargue el archivo completo para ver todo el histórico.`
            : `Estado contable (${periodCountLabel}) · ${cuadro.unidad}${biweeklyNote}`;

        const tableWrap = document.createElement('div');
        balanceHost.innerHTML = '';
        if (collisionCount > 0) {
          const warn = document.createElement('div');
          warn.className = 'callout callout-warn';
          warn.style.marginBottom = '12px';
          warn.textContent = `Se detectaron ${fmtInt(collisionCount)} registros duplicados para la misma partida y periodo. Ajuste los filtros o consulte la pestaña Tabla para ver cada registro por separado.`;
          balanceHost.appendChild(warn);
        }
        balanceHost.appendChild(tableWrap);

        renderEditorialTable(tableWrap, {
          caption: capText,
          columns: cols,
          rows,
          stickyFirstCol: true,
          rowClassName: (r) => (r._tipo === 'Compuesta' ? 'is-total' : null),
        });
      }

      function renderFlatTable(filtered) {
        if (!tableHost) return;
        const totalPages = Math.max(1, Math.ceil(filtered.length / TABLE_PAGE_SIZE));
        if (currentPage > totalPages) currentPage = totalPages;
        const start = (currentPage - 1) * TABLE_PAGE_SIZE;
        const slice = filtered.slice(start, start + TABLE_PAGE_SIZE).map((r) => {
          const out = {};
          for (const c of visibleCols) {
            out[c.key] = cellClean(c.key, r[c.key], r);
          }
          out._isTotal = hasAgregado && parseBool(r.es_agregado);
          return out;
        });

        const captionText =
          filtered.length < rawRows.length
            ? `Mostrando ${fmtInt(slice.length)} de ${fmtInt(filtered.length)} registros del corte seleccionado (${fmtInt(rawRows.length)} en el archivo completo · página ${currentPage} de ${totalPages})`
            : `Mostrando ${fmtInt(slice.length)} de ${fmtInt(filtered.length)} registros (página ${currentPage} de ${totalPages})`;

        renderEditorialTable(tableHost, {
          caption: captionText,
          columns: visibleCols.map((c) => ({
            key: c.key,
            label: c.label,
            numeric: c.tipo === 'number' && !['anio', 'mes', 'trimestre', 'gestion'].includes(c.key),
            nowrap: PERIOD_KEYS.has(c.key),
            format:
              c.key === 'valor'
                ? (v) => formatNumberFriendly(v)
                : (v) => (v === '' || v === null || v === undefined ? '—' : String(v)),
          })),
          rows: slice,
          rowClassName: (r) => (r._isTotal ? 'is-total' : null),
        });

        const pagEl = document.getElementById('viewer-table-pagination');
        if (pagEl) {
          pagEl.innerHTML = '';
          const info = document.createElement('span');
          info.textContent = `Página ${currentPage} de ${totalPages} · ${fmtInt(filtered.length)} registros`;
          const acts = document.createElement('div');
          acts.className = 'pagination-actions';
          const prev = document.createElement('button');
          prev.type = 'button';
          prev.className = 'btn';
          prev.textContent = 'Anterior';
          prev.disabled = currentPage <= 1;
          prev.addEventListener('click', () => {
            if (currentPage > 1) {
              currentPage -= 1;
              renderFlatTable(filtered);
            }
          });
          const next = document.createElement('button');
          next.type = 'button';
          next.className = 'btn';
          next.textContent = 'Siguiente';
          next.disabled = currentPage >= totalPages;
          next.addEventListener('click', () => {
            if (currentPage < totalPages) {
              currentPage += 1;
              renderFlatTable(filtered);
            }
          });
          acts.append(prev, next);
          pagEl.append(info, acts);
        }
      }

      function refreshAll() {
        currentPage = 1;
        const filtered = getFilteredRows();
        renderChartView(filtered);
        if (isContable) renderBalanceView(filtered);
        renderFlatTable(filtered);
      }

      syncDimSelects();

      if (totalesCheck) totalesCheck.onchange = refreshAll;
      if (ocultasCheck) ocultasCheck.onchange = refreshAll;
      if (freqSelect) {
        freqSelect.onchange = () => {
          activeFreq = freqSelect.value;
          syncDimSelects();
          refreshAll();
        };
      }
      if (rowFilterInput) {
        let timer = null;
        rowFilterInput.oninput = () => {
          clearTimeout(timer);
          timer = setTimeout(refreshAll, 120);
        };
      }

      refreshAll();
    }

    if (tblSelect) {
      tblSelect.onchange = () => {
        activeTableIdx = Number(tblSelect.value || 0);
        renderActiveTable(activeTableIdx);
      };
    }

    if (balancePanel && !isContable) {
      balancePanel.setAttribute('hidden', '');
    }

    resetTabToDefault();
    await renderActiveTable(activeTableIdx);
  }

  // Event bindings
  if (fArea) {
    fArea.addEventListener('change', () => {
      updateSubareaOptions();
      catalogPage = 1;
      renderCatalog();
    });
  }
  for (const el of [fSubarea, fTerritorio, fFrecuencia, fTipo]) {
    el?.addEventListener('change', () => {
      catalogPage = 1;
      renderCatalog();
    });
  }
  if (fQuery) {
    let t = null;
    fQuery.addEventListener('input', () => {
      clearTimeout(t);
      t = setTimeout(() => {
        catalogPage = 1;
        renderCatalog();
      }, 100);
    });
  }
  fReset?.addEventListener('click', () => {
    if (fArea) fArea.value = '';
    updateSubareaOptions();
    if (fSubarea) fSubarea.value = '';
    if (fTerritorio) fTerritorio.value = '';
    if (fFrecuencia) fFrecuencia.value = '';
    if (fTipo) fTipo.value = '';
    if (fQuery) fQuery.value = '';
    catalogPage = 1;
    renderCatalog();
  });

  document.getElementById('viewer-back-btn')?.addEventListener('click', (e) => {
    e.preventDefault();
    showCatalog(true);
  });

  window.addEventListener('popstate', () => {
    const c = new URLSearchParams(window.location.search).get('cuadro');
    if (c && bySlug.has(c)) openCuadro(c, false);
    else showCatalog(false);
  });

  initTabs('#viewer-tabs');
  applyCatalogParamsFromUrl();

  const initialSlug = new URLSearchParams(window.location.search).get('cuadro');
  if (initialSlug && bySlug.has(initialSlug)) {
    await openCuadro(initialSlug, false);
  } else {
    showCatalog(false);
  }
}
