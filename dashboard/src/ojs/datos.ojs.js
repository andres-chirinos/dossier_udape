import {
  PALETTE,
  PLOT_STYLE,
  Plot,
  computeDateTicks,
  computeNumericXTicks,
  computeYearTicks,
  createOjsModule,
  d3,
  defineChart,
  defineResponsiveWidth,
  esCollator,
  fetchJson,
  fmtCompactEs,
  fmtDec,
  fmtInt,
  fmtYearMonthEs,
  getBaseUrl,
  normalizeText,
  renderEditorialTable,
  resolveDataUrl,
  toNum,
} from './runtime.js';

const CATALOG_PAGE_SIZE = 50;
const TABLE_PAGE_SIZE = 100;
const EMPTY_SENTINEL = '__EMPTY__';

const TOTAL_LABEL_RE =
  /^(total(\b|\s)|saldo(\b|\s)|resultado(\b|\s)|super[aá]vit|d[eé]ficit|producto interno bruto\b|pib\b|activo$|pasivo$|patrimonio$)/i;
const SUBTOTAL_LABEL_RE =
  /^(subtotal(\b|\s)|sub-total(\b|\s)|parcial\b|ingresos?\s+(corrientes|totales|de capital)|egresos?\s+(corrientes|totales|de capital)|gastos?\s+(corrientes|totales|de capital))/i;
const HIERARCHY_COL_PRIORITY = [
  'concepto',
  'rama_actividad',
  'actividad_economica',
  'indicador',
  'medida',
  'entidad',
  'instrumento',
  'sector',
  'pais',
  'ramo',
  'variable',
];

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

const FLAT_SLICE_CANDIDATES = [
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

function isBlankDisplayValue(v) {
  if (v === null || v === undefined) return true;
  const s = String(v).trim();
  return s === '' || s === '—';
}

function csvEscapeCell(val) {
  const s = val === null || val === undefined ? '' : String(val);
  if (/[",\n\r]/.test(s)) {
    return `"${s.replace(/"/g, '""')}"`;
  }
  return s;
}

function toRfc4180Csv(headers, dataRows) {
  const lines = [headers.map(csvEscapeCell).join(',')];
  for (const row of dataRows) {
    lines.push(row.map(csvEscapeCell).join(','));
  }
  return `${lines.join('\n')}\n`;
}

function triggerCsvDownload(filename, csvContent) {
  const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  a.hidden = true;
  document.body.appendChild(a);
  a.click();
  a.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function readCuadroParam(search = window.location.search) {
  const params = new URLSearchParams(search);
  const direct = params.get('cuadro');
  if (direct) return { slug: direct, needsReplace: false };
  const alias = params.get('c');
  if (alias) return { slug: alias, needsReplace: true };
  return { slug: null, needsReplace: false };
}

function buildSerieLabelMap(tabla, rawRows) {
  const map = new Map();
  if (tabla.serieLabels && typeof tabla.serieLabels === 'object') {
    for (const [k, v] of Object.entries(tabla.serieLabels)) {
      if (v) map.set(String(k).trim(), String(v).trim());
    }
  }
  const ranges = new Map();
  for (const r of rawRows) {
    const sv = String(r.serie ?? '').trim();
    if (!sv || map.has(sv)) continue;
    const yr = toNum(r.anio ?? r.gestion);
    if (yr === null) continue;
    const cur = ranges.get(sv);
    if (!cur) ranges.set(sv, { min: yr, max: yr });
    else {
      if (yr < cur.min) cur.min = yr;
      if (yr > cur.max) cur.max = yr;
    }
  }
  for (const [sv, { min, max }] of ranges.entries()) {
    const span = min === max ? `${min}` : `${min}–${max}`;
    map.set(sv, `Serie ${sv} (${span})`);
  }
  return map;
}

function cleanCellValue(
  colKey,
  rawVal,
  varMap,
  row = null,
  muniMap = null,
  conceptoRutaAmbiguous = false,
  serieLabelMap = null,
) {
  if (colKey === 'concepto' && conceptoRutaAmbiguous && row?.concepto_ruta) {
    return String(row.concepto_ruta).replace(/\s*>\s*/g, ' — ').trim();
  }
  if (rawVal === null || rawVal === undefined || rawVal === '') return '';
  const str = String(rawVal).trim();
  if (/^#{3,}$/.test(str)) return 'Sin especificar';
  if (colKey === 'serie') {
    if (serieLabelMap && serieLabelMap.has(str)) return serieLabelMap.get(str);
    return /^serie\b/i.test(str) ? str : `Serie ${str}`;
  }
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
  let datosMeta = null;
  try {
    [catalog, datosMeta] = await Promise.all([
      fetchJson('data/catalog.json'),
      fetchJson('data/views/datos.json'),
    ]);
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
    const q = normalizeText(fQuery?.value || '');

    const filtered = catalog.filter((item) => {
      if (areaVal && item.areaClave !== areaVal) return false;
      if (subVal && item.subareaClave !== subVal) return false;
      if (terVal && item.territorio !== terVal) return false;
      if (freqVal && item.frecuencia !== freqVal) return false;
      if (q) {
        const hay = normalizeText(
          `${item.titulo} ${item.subtitulo || ''} ${item.area} ${item.subarea} ${item.territorio} ${item.frecuencia} ${item.unidad}`,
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

    const isUnfiltered = sorted.length === catalog.length;
    const kpiCount = document.getElementById('kpi-dat-filtrados');
    const kpiCountDelta = document.getElementById('kpi-dat-filtrados-delta');
    const kpiRows = document.getElementById('kpi-dat-filas');
    const kpiRowsDelta = document.getElementById('kpi-dat-filas-delta');
    const kpiSub = document.getElementById('kpi-dat-subareas');
    const kpiSubDelta = document.getElementById('kpi-dat-subareas-delta');
    const kpiCob = document.getElementById('kpi-dat-cobertura');
    const kpiCobDelta = document.getElementById('kpi-dat-cobertura-delta');

    if (kpiCount) kpiCount.textContent = fmtInt(isUnfiltered ? datosMeta.cuadros : sorted.length);
    if (kpiCountDelta) {
      kpiCountDelta.textContent = isUnfiltered
        ? datosMeta.kpis?.[0]?.delta || 'Catálogo completo'
        : 'Coincidencias actuales';
    }
    if (kpiRows) {
      kpiRows.textContent = fmtInt(
        isUnfiltered ? datosMeta.registros : sorted.reduce((acc, r) => acc + r.filas, 0),
      );
    }
    if (kpiRowsDelta) {
      kpiRowsDelta.textContent = isUnfiltered
        ? datosMeta.kpis?.[1]?.delta || 'Observaciones publicadas'
        : 'Filas del corte actual';
    }
    if (kpiSub) {
      const subCount = isUnfiltered
        ? datosMeta.subareas
        : new Set(sorted.map((r) => r.subareaClave)).size;
      kpiSub.textContent = fmtInt(subCount);
    }
    if (kpiSubDelta) {
      kpiSubDelta.textContent = isUnfiltered
        ? datosMeta.kpis?.[2]?.delta || '3 áreas temáticas'
        : `De ${fmtInt(datosMeta.subareas)} subáreas`;
    }
    if (kpiCob) kpiCob.textContent = `${datosMeta.anioMin}–${datosMeta.anioMax}`;
    if (kpiCobDelta) {
      kpiCobDelta.textContent =
        datosMeta.kpis?.[3]?.delta ||
        `Observado hasta ${datosMeta.anioMaxObservado} · meta ${datosMeta.anioMax}`;
    }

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
            const subParts = [];
            if (row.subtitulo) subParts.push(row.subtitulo);
            if (
              row.unidad &&
              (!row.subtitulo || !normalizeText(row.subtitulo).includes(normalizeText(row.unidad)))
            ) {
              subParts.push(row.unidad);
            }
            if (subParts.length) {
              const sub = document.createElement('span');
              sub.className = 'cell-sub';
              sub.textContent = subParts.join(' · ');
              wrap.appendChild(sub);
            }
            return wrap;
          },
        },
        { key: 'area', label: 'Área' },
        { key: 'subarea', label: 'Subárea' },
        { key: 'territorio', label: 'Territorio' },
        { key: 'frecuencia', label: 'Frecuencia' },
        { key: 'periodo', label: 'Periodo', nowrap: true },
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
        cuadro.unidad,
        `${fmtInt(cuadro.filas)} filas`,
      ].filter(Boolean)) {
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

    const balanceSection = document.getElementById('viewer-section-balance');
    const tableHeading = document.getElementById('heading-viewer-tabla');
    const tableDesc = document.getElementById('viewer-table-desc');
    const hasBalance = Boolean(cuadro.tieneBalance);
    if (balanceSection) {
      balanceSection.hidden = !hasBalance;
    }
    if (tableHeading) {
      tableHeading.textContent = hasBalance ? 'Registros' : 'Tabla';
    }
    if (tableDesc) {
      tableDesc.textContent = hasBalance
        ? 'Registros individuales paginados del archivo completo.'
        : 'Registros filtrados del corte visible.';
    }

    const dlFilteredBtn = document.getElementById('viewer-dl-filtered');
    const dlStatus = document.getElementById('viewer-dl-status');
    const dlCsv = document.getElementById('viewer-dl-csv');
    const dlPq = document.getElementById('viewer-dl-parquet');

    let activeTableIdx = 0;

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
      if (dlFilteredBtn) {
        dlFilteredBtn.disabled = true;
        dlFilteredBtn.onclick = null;
      }
      if (dlStatus) dlStatus.textContent = '';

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
      if (hasBalance) {
        renderStateMessage(balanceHost, 'loading-state', 'Cargando balance...');
      } else if (balanceHost) {
        balanceHost.innerHTML = '';
      }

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
        if (hasBalance) renderStateMessage(balanceHost, 'empty-state', msg);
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
      const serieLabelMap = colsSet.has('serie') ? buildSerieLabelMap(tabla, rawRows) : null;

      // Detect duplicate leaf concepto under distinct concepto_ruta (77 hierarchical tables incl. c03060101)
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
        cleanCellValue(
          colKey,
          rawVal,
          varMap,
          row,
          muniMap,
          conceptoRutaAmbiguous,
          serieLabelMap,
        );

      // Determine frequency selector mode:
      // Case A: periodo column mixes 'anual' with monthly/quarterly/other (e.g. c01020301/mensual, c01030301/flujo_caja)
      // Case B: Flat table with es_agregado + mes/trimestre having both blank-subperiod annual totals and subperiod rows (52 tables incl. c02060101)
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
      } else if (!hasBalance && hasAgregado && (hasMes || hasTrimestre)) {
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

      function sortDimOptions(entries, hasBalanceMode) {
        const rank = (lbl) => {
          const l = lbl.toLowerCase();
          if (l === 'total' || l === 'todos' || l === 'nacional / total' || l === 'total nacional') return 0;
          if (l === 'nacional' || l === 'bolivia') return 1;
          return 2;
        };
        return entries.sort((a, b) => {
          if (hasBalanceMode || a.raw === EMPTY_SENTINEL || b.raw === EMPTY_SENTINEL) {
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
        if (hasBalance) {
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
          // Flat table mode: serie (if >1, default max), primary categoryKey, and key slice dims
          const orderedKeys = [];
          if (colsSet.has('serie')) orderedKeys.push('serie');
          if (categoryKey && !orderedKeys.includes(categoryKey)) orderedKeys.push(categoryKey);
          for (const ck of FLAT_SLICE_CANDIDATES) {
            if (colsSet.has(ck) && !orderedKeys.includes(ck)) {
              // Avoid giant municipio dropdowns unless it's categoryKey or reasonable size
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
            wrap.className = dimKey === 'serie' ? 'field field-serie' : 'field';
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
          !hasBalance &&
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

          const baseCatFn = (r) => {
            if (!categoryKey) return 'Serie';
            const cleaned = cellClean(categoryKey, r[categoryKey], r);
            if (!isBlankDisplayValue(cleaned)) return String(cleaned).trim();
            return categoryKey === 'departamento' || categoryKey === 'area_geografica'
              ? 'Nacional'
              : 'Total';
          };
          let res = buildBuckets(baseCatFn);

          // Zero-silent-averaging: attempt splitting by a varying secondary dimension first
          let splitLabel = '';
          if (res.maxDup > 1) {
            const isSingleBase = res.counts.size === 1;
            for (const sd of CHART_SPLIT_PRIORITY) {
              if (sd === categoryKey || !colsSet.has(sd)) continue;
              const distinctSd = new Set(numericRows.map(({ r }) => String(r[sd] ?? '')));
              if (distinctSd.size <= 1 || distinctSd.size > 12) continue;
              const tryFn = (r) => {
                const base = String(baseCatFn(r) || '').trim();
                const rawSv = r[sd];
                const sv =
                  rawSv === '' || rawSv === null || rawSv === undefined
                    ? sd === 'area_geografica' || sd === 'departamento'
                      ? 'Nacional'
                      : 'Total'
                    : String(cellClean(sd, rawSv, r) || '').trim() || 'Total';
                if (!base || base === 'Serie' || base === sv || (isSingleBase && distinctSd.size > 1)) {
                  return sv;
                }
                return `${base} · ${sv}`;
              };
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

          const xOrders = plotRows.map((r) => r.xOrder);
          const minXOrder = xOrders.length ? Math.min(...xOrders) : 0;
          const maxXOrder = xOrders.length ? Math.max(...xOrders) : 1;
          const dateVals = useDateAxis
            ? plotRows.map((r) => r.x).filter((d) => d instanceof Date && !Number.isNaN(d.getTime()))
            : [];
          const minDate = dateVals.length ? new Date(Math.min(...dateVals.map((d) => d.getTime()))) : null;
          const maxDate = dateVals.length ? new Date(Math.max(...dateVals.map((d) => d.getTime()))) : null;
          const shortDateSpan =
            minDate && maxDate ? maxDate.getTime() - minDate.getTime() < 730 * 86_400_000 : false;
          const intYears = !useDateAxis
            ? [...new Set(plotRows.map((r) => Math.floor(r.xOrder)))].sort((a, b) => a - b)
            : [];
          const fmtSubTick = (d) => {
            const y = Math.floor(d);
            const m = Math.round((d - y) * 12) + 1;
            return m >= 1 && m <= 12 ? fmtYearMonthEs(y, m) : String(y);
          };

          defineChart(
            viewerOjs.main,
            'viewerPlot',
            chartHost,
            (width) => {
              const marginLeft = width < 420 ? 52 : 60;
              const marginRight = 22;
              const plotWidth = Math.max(80, width - marginLeft - marginRight);
              let xConfig;
              if (useDateAxis && minDate && maxDate) {
                const fmtDate = (d) =>
                  shortDateSpan
                    ? fmtYearMonthEs(d.getUTCFullYear(), d.getUTCMonth() + 1)
                    : String(d.getUTCFullYear());
                xConfig = {
                  label: 'Fecha',
                  ticks: computeDateTicks(minDate, maxDate, plotWidth, {
                    minSpacingPx: shortDateSpan ? 80 : 62,
                    formatTick: fmtDate,
                  }),
                  tickFormat: fmtDate,
                };
              } else if (isSubAnnual && maxXOrder - minXOrder < 2) {
                xConfig = {
                  label: 'Periodo',
                  domain:
                    minXOrder === maxXOrder ? [minXOrder - 0.5, maxXOrder + 0.5] : [minXOrder, maxXOrder],
                  ticks: computeNumericXTicks(
                    minXOrder,
                    maxXOrder === minXOrder ? minXOrder + 1 : maxXOrder,
                    plotWidth,
                    fmtSubTick,
                    { minGapPx: 16, maxTicks: 5 },
                  ),
                  tickFormat: fmtSubTick,
                };
              } else {
                const yearsForTicks = isSubAnnual
                  ? intYears
                  : plotRows.map((r) => Number(r.x));
                const xTicks = computeYearTicks(yearsForTicks, plotWidth, {
                  minSpacingPx: 50,
                  includeLast: true,
                });
                const xDom =
                  minXOrder === maxXOrder
                    ? [minXOrder - 0.5, maxXOrder + 0.5]
                    : undefined;
                xConfig = {
                  label: isSubAnnual ? 'Periodo' : 'Año',
                  domain: xDom,
                  ticks: xTicks,
                  tickFormat: isSubAnnual ? (d) => String(Math.floor(d)) : 'd',
                };
              }
              return Plot.plot({
                width,
                height: 310,
                marginTop: 28,
                marginLeft: width < 420 ? 52 : 60,
                marginRight,
                marginBottom: 40,
                style: PLOT_STYLE,
                x: xConfig,
                y: {
                  grid: true,
                  label: yLabel,
                  tickFormat: (d) => (Math.abs(d) >= 1000 ? fmtCompactEs(d) : formatNumberFriendly(d)),
                },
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
              });
            },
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
          const barMin = Math.min(0, ...barRows.map((r) => r.valor));
          const barMax = Math.max(0, ...barRows.map((r) => r.valor));
          const fmtBarX = (d) => (Math.abs(d) >= 1000 ? fmtCompactEs(d) : formatNumberFriendly(d));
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
            (width) => {
              const marginLeft = Math.min(200, Math.round(width * 0.42));
              const marginRight = 24;
              const plotWidth = Math.max(80, width - marginLeft - marginRight);
              const safeMax = barMax === barMin ? barMin + 1 : barMax;
              const xTicks = computeNumericXTicks(barMin, safeMax, plotWidth, fmtBarX, {
                minGapPx: 16,
                maxTicks: 5,
                includeZero: true,
              });
              return Plot.plot({
                width,
                height: Math.max(240, barRows.length * 24 + 54),
                marginTop: 12,
                marginLeft,
                marginRight,
                marginBottom: 42,
                style: PLOT_STYLE,
                x: {
                  grid: true,
                  domain: [barMin, safeMax],
                  ticks: xTicks,
                  tickFormat: fmtBarX,
                  label: maxDup > 1 ? `Promedio · ${cuadro.unidad}` : cuadro.unidad,
                },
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
              });
            },
            ['width'],
          );
        }
      }

      let activeExport = null;

      function applyRowIndentation(container, rowsList, colIdx, depthKey) {
        if (colIdx < 0) return;
        if (!rowsList.some((r) => (Number(r[depthKey]) || 0) > 0)) return;
        const tbodyRows = container.querySelectorAll('tbody tr');
        rowsList.forEach((rowObj, idx) => {
          const depth = Math.min(Math.max(0, Number(rowObj[depthKey]) || 0), 5);
          if (depth <= 0) return;
          const cell = tbodyRows[idx]?.cells?.[colIdx];
          if (cell) {
            cell.style.paddingInlineStart = `calc(12px + ${depth} * min(14px, 2.8vw))`;
          }
        });
      }

      function renderBalanceView(filtered) {
        if (!balanceHost || !hasBalance) return;
        const hasVar = colsSet.has('variable');
        const hasVal = colsSet.has('valor');
        if (!hasVar || !hasVal) {
          activeExport = null;
          renderStateMessage(balanceHost, 'empty-state', 'Este recurso no tiene estructura pivotable por partida.');
          return;
        }

        const nonBlankPeriods = new Set();
        for (const r of filtered) {
          if (isBlankDisplayValue(r.valor)) continue;
          const p = buildPeriodLabel(r, colsSet, activeFreq);
          if (p) nonBlankPeriods.add(p);
        }
        const periodLabels = [...nonBlankPeriods].sort(comparePeriodLabels);
        const shownPeriods = periodLabels.slice(-12);
        const periodSet = new Set(shownPeriods);

        const pivotMap = new Map();
        const varOrder = [];
        for (const v of tabla.variables) {
          if (!pivotMap.has(v.key)) {
            pivotMap.set(v.key, {
              label: v.rotulo,
              tipo: v.tipo,
              nivel: Number.isInteger(v.nivel) ? v.nivel : 0,
              esTotal: Boolean(v.esTotal),
              vals: {},
              multi: {},
            });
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
              nivel: 0,
              esTotal: false,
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
            const rowObj = {
              concepto: rec.label,
              _tipo: rec.tipo,
              _nivel: rec.nivel,
              _esTotal: rec.esTotal,
              _multi: rec.multi,
            };
            let anyVal = false;
            for (const p of shownPeriods) {
              rowObj[`p_${p}`] = rec.multi[p] ? 'Múltiple' : (rec.vals[p] ?? null);
              if (rec.multi[p] || !isBlankDisplayValue(rec.vals[p])) anyVal = true;
            }
            return anyVal ? rowObj : null;
          })
          .filter(Boolean);

        activeExport = {
          headers: ['Partida', ...shownPeriods],
          rows: rows.map((rowObj) => [
            rowObj.concepto,
            ...shownPeriods.map((p) => {
              const v = rowObj[`p_${p}`];
              return v === null || v === undefined ? '' : String(v);
            }),
          ]),
        };

        const cols = [
          { key: 'concepto', label: 'Partida', sortable: false },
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
            ? `Balance (${shownPeriods[0]}–${shownPeriods[shownPeriods.length - 1]}, últimos ${shownPeriods.length} de ${periodLabels.length} periodos)${biweeklyNote}. Descargue el archivo completo para ver todo el histórico.`
            : `Balance (${periodCountLabel}) · ${cuadro.unidad}${biweeklyNote}`;

        const tableWrap = document.createElement('div');
        balanceHost.innerHTML = '';
        if (collisionCount > 0) {
          const warn = document.createElement('div');
          warn.className = 'callout callout-warn';
          warn.style.marginBottom = '12px';
          warn.textContent = `Se detectaron ${fmtInt(collisionCount)} registros duplicados para la misma partida y periodo. Ajuste los filtros o consulte la sección Registros para ver cada fila por separado.`;
          balanceHost.appendChild(warn);
        }
        balanceHost.appendChild(tableWrap);

        renderEditorialTable(tableWrap, {
          caption: capText,
          columns: cols,
          rows,
          stickyFirstCol: true,
          rowClassName: (r) => {
            const label = String(r.concepto || '').trim();
            if ((r._tipo === 'Compuesta' || r._esTotal) && r._nivel === 0) return 'is-total';
            if (r._nivel === 0 && TOTAL_LABEL_RE.test(label)) return 'is-total';
            if (r._tipo === 'Compuesta' || r._tipo === 'Parcial' || r._esTotal) return 'is-subtotal';
            if (SUBTOTAL_LABEL_RE.test(label)) return 'is-subtotal';
            return null;
          },
        });
        applyRowIndentation(tableWrap, rows, 0, '_nivel');
      }

      function renderFlatTable(filtered) {
        if (!tableHost) return;
        const rutaKey = colsSet.has('concepto_ruta')
          ? 'concepto_ruta'
          : [...colsSet].find((k) => k.endsWith('_ruta')) || null;
        const hasNivelCol = colsSet.has('nivel');

        const getRawDepth = (r) => {
          if (hasNivelCol) {
            const n = toNum(r.nivel);
            if (n !== null) return n;
          }
          if (rutaKey && r[rutaKey]) {
            const parts = String(r[rutaKey]).split('>').map((s) => s.trim()).filter(Boolean);
            if (parts.length > 0) return parts.length - 1;
          }
          return 0;
        };

        // Auto-hide columns that are entirely blank / '—' across the filtered slice (short-circuit per col)
        const nonEmptyCols = visibleCols.filter((c) =>
          filtered.some((r) => !isBlankDisplayValue(cellClean(c.key, r[c.key], r))),
        );
        const displayCols = nonEmptyCols.length > 0 ? nonEmptyCols : visibleCols;

        const hierColKey =
          HIERARCHY_COL_PRIORITY.find((k) => displayCols.some((c) => c.key === k)) ||
          displayCols.find((c) => !PERIOD_KEYS.has(c.key) && c.tipo === 'string')?.key ||
          null;
        const hierColIdx = hierColKey ? displayCols.findIndex((c) => c.key === hierColKey) : -1;

        let minDepth = Infinity;
        let maxDepth = -Infinity;
        if (hasNivelCol || rutaKey) {
          for (const r of filtered) {
            const d = getRawDepth(r);
            if (d < minDepth) minDepth = d;
            if (d > maxDepth) maxDepth = d;
          }
        }
        if (!Number.isFinite(minDepth)) {
          minDepth = 0;
          maxDepth = 0;
        }
        const hasDepthRange = maxDepth > minDepth;

        if (!hasBalance) {
          activeExport = {
            headers: displayCols.map((c) => c.label),
            rows: filtered.map((r) =>
              displayCols.map((c) => {
                if (c.key === 'valor') {
                  return r.valor === null || r.valor === undefined ? '' : String(r.valor);
                }
                const cleaned = cellClean(c.key, r[c.key], r);
                return cleaned === null || cleaned === undefined ? '' : String(cleaned);
              }),
            ),
          };
        }

        const totalPages = Math.max(1, Math.ceil(filtered.length / TABLE_PAGE_SIZE));
        if (currentPage > totalPages) currentPage = totalPages;
        const start = (currentPage - 1) * TABLE_PAGE_SIZE;
        const slice = filtered.slice(start, start + TABLE_PAGE_SIZE).map((r) => {
          const out = {};
          for (const c of displayCols) {
            out[c.key] = cellClean(c.key, r[c.key], r);
          }
          const rawDepth = hasDepthRange ? getRawDepth(r) : 0;
          const relDepth = hasDepthRange ? Math.max(0, Math.round(rawDepth - minDepth)) : 0;
          const label = hierColKey ? String(out[hierColKey] || '').trim() : '';
          const isAgg = hasAgregado && parseBool(r.es_agregado);
          out._relDepth = relDepth;
          if (isAgg) {
            out._rowTone =
              !hasDepthRange || relDepth === 0 || TOTAL_LABEL_RE.test(label)
                ? 'is-total'
                : 'is-subtotal';
          } else if (!hasAgregado && TOTAL_LABEL_RE.test(label)) {
            out._rowTone = 'is-total';
          } else if (!hasAgregado && SUBTOTAL_LABEL_RE.test(label)) {
            out._rowTone = 'is-subtotal';
          } else {
            out._rowTone = null;
          }
          return out;
        });

        const captionText =
          filtered.length < rawRows.length
            ? `Mostrando ${fmtInt(slice.length)} de ${fmtInt(filtered.length)} registros del corte seleccionado (${fmtInt(rawRows.length)} en el archivo completo · página ${currentPage} de ${totalPages})`
            : `Mostrando ${fmtInt(slice.length)} de ${fmtInt(filtered.length)} registros (página ${currentPage} de ${totalPages})`;

        renderEditorialTable(tableHost, {
          caption: captionText,
          columns: displayCols.map((c) => ({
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
          rowClassName: (r) => r._rowTone || null,
        });
        applyRowIndentation(tableHost, slice, hierColIdx, '_relDepth');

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
        activeExport = null;
        const filtered = getFilteredRows();
        renderChartView(filtered);
        if (hasBalance) renderBalanceView(filtered);
        renderFlatTable(filtered);
        if (dlFilteredBtn) {
          const canExport = Boolean(activeExport && activeExport.rows.length > 0);
          dlFilteredBtn.disabled = !canExport;
          dlFilteredBtn.onclick = () => {
            if (!activeExport || !activeExport.rows.length) return;
            const safeId = String(tabla.id || cuadro.slug).replace(/[^a-zA-Z0-9_-]/g, '_');
            const csv = toRfc4180Csv(activeExport.headers, activeExport.rows);
            triggerCsvDownload(`${safeId}-filtrado.csv`, csv);
            if (dlStatus) {
              dlStatus.textContent = `CSV filtrado descargado (${fmtInt(activeExport.rows.length)} filas).`;
            }
          };
        }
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
  for (const el of [fSubarea, fTerritorio, fFrecuencia]) {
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
    if (fQuery) fQuery.value = '';
    catalogPage = 1;
    renderCatalog();
  });

  document.getElementById('viewer-back-btn')?.addEventListener('click', (e) => {
    e.preventDefault();
    showCatalog(true);
  });

  async function syncViewerFromUrl() {
    const { slug, needsReplace } = readCuadroParam(window.location.search);
    if (slug && bySlug.has(slug)) {
      if (needsReplace) {
        const canonicalUrl = `${window.location.pathname}?cuadro=${encodeURIComponent(slug)}`;
        window.history.replaceState({ cuadro: slug }, '', canonicalUrl);
      }
      await openCuadro(slug, false);
    } else {
      showCatalog(false);
    }
  }

  window.addEventListener('popstate', () => {
    syncViewerFromUrl();
  });

  applyCatalogParamsFromUrl();
  await syncViewerFromUrl();
}
