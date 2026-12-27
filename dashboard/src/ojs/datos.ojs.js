import {
  PALETTE,
  PLOT_STYLE,
  Plot,
  createOjsModule,
  d3,
  defineChart,
  defineResponsiveWidth,
  fetchJson,
  fmtDec,
  fmtInt,
  getBaseUrl,
  initTabs,
  normalizeText,
  renderEditorialTable,
  resolveDataUrl,
  toNum,
} from './runtime.js';

const CATALOG_PAGE_SIZE = 50;
const TABLE_PAGE_SIZE = 100;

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
};

function humanizeSlug(val) {
  const low = val.toLowerCase();
  if (FRIENDLY_SLUGS[low]) return FRIENDLY_SLUGS[low];
  return val
    .replace(/_/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .split(' ')
    .map((w, idx) => {
      if (['de', 'del', 'la', 'las', 'los', 'y', 'en', 'e', 'a'].includes(w) && idx > 0) {
        return w;
      }
      return w.charAt(0).toUpperCase() + w.slice(1);
    })
    .join(' ');
}

function cleanCellValue(colKey, rawVal, varMap) {
  if (rawVal === null || rawVal === undefined || rawVal === '') return '';
  const str = String(rawVal).trim();
  if (colKey === 'variable' && varMap && varMap.has(str)) {
    return varMap.get(str);
  }
  if (colKey === 'departamento' || colKey === 'lugar') {
    const low = str.toLowerCase();
    if (FRIENDLY_SLUGS[low]) return FRIENDLY_SLUGS[low];
  }
  if (str === 'true') return 'Sí';
  if (str === 'false') return 'No';
  // Convert any raw snake_case identifier stored in model tables into clean readable Spanish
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
  if (keys.includes('anio')) return 'anio';
  if (keys.includes('fecha')) return 'fecha';
  if (keys.includes('periodo')) return 'periodo';
  if (keys.includes('gestion')) return 'gestion';
  return null;
}

function pickCategoryKey(cols, periodKey) {
  const skip = new Set(['valor', 'unidad', 'preliminar', 'serie', periodKey, 'mes', 'trimestre']);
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
  if (Math.abs(n) >= 1000) return fmtInt(n);
  if (Number.isInteger(n)) return fmtInt(n);
  return fmtDec(n, Math.abs(n) < 10 ? 2 : 1);
}

function buildPeriodLabel(row, hasMes, hasTrimestre) {
  const a = row.anio || row.gestion || row.fecha || row.periodo || '';
  if (hasMes && row.mes) return `${a}-${String(row.mes).padStart(2, '0')}`;
  if (hasTrimestre && row.trimestre) return `${a} T${row.trimestre}`;
  return String(a);
}

export async function mountDatos() {
  const catalog = await fetchJson('data/catalog.json');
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
    [...new Set(catalog.map((c) => c.territorio))].sort().map((v) => [v, v]),
    'Todos',
  );
  fillSelect(
    fFrecuencia,
    [...new Set(catalog.map((c) => c.frecuencia))].sort().map((v) => [v, v]),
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
          `${item.titulo} ${item.area} ${item.subarea} ${item.territorio} ${item.unidad}`,
        );
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    const totalPages = Math.max(1, Math.ceil(filtered.length / CATALOG_PAGE_SIZE));
    if (catalogPage > totalPages) catalogPage = totalPages;
    const start = (catalogPage - 1) * CATALOG_PAGE_SIZE;
    const pageRows = filtered.slice(start, start + CATALOG_PAGE_SIZE);

    const kpiCount = document.getElementById('kpi-dat-filtrados');
    if (kpiCount) kpiCount.textContent = fmtInt(filtered.length);
    const kpiRows = document.getElementById('kpi-dat-filas');
    if (kpiRows) kpiRows.textContent = fmtInt(filtered.reduce((acc, r) => acc + r.filas, 0));
    const kpiStd = document.getElementById('kpi-dat-std');
    if (kpiStd) kpiStd.textContent = fmtInt(filtered.filter((r) => r.tipo === 'Estándar').length);
    const kpiMod = document.getElementById('kpi-dat-mod');
    if (kpiMod) kpiMod.textContent = fmtInt(filtered.filter((r) => r.tipo === 'Contable').length);

    renderEditorialTable('#datos-catalog-table', {
      caption: `Mostrando ${fmtInt(pageRows.length)} de ${fmtInt(filtered.length)} cuadros disponibles`,
      initialSortKey: 'titulo',
      initialSortDir: 'ascending',
      onRowClick: (row) => openCuadro(row.slug, true),
      columns: [
        {
          key: 'titulo',
          label: 'Título',
          render: (val, row) => {
            const a = document.createElement('a');
            a.href = `${getBaseUrl()}datos/?cuadro=${encodeURIComponent(row.slug)}`;
            a.textContent = val;
            a.addEventListener('click', (e) => {
              e.preventDefault();
              openCuadro(row.slug, true);
            });
            return a;
          },
        },
        { key: 'area', label: 'Área' },
        { key: 'subarea', label: 'Subárea' },
        { key: 'territorio', label: 'Territorio' },
        { key: 'periodo', label: 'Periodo' },
        { key: 'tipo', label: 'Tipo' },
        { key: 'filas', label: 'Filas', numeric: true, format: fmtInt },
      ],
      rows: pageRows,
    });

    const pagEl = document.getElementById('datos-catalog-pagination');
    if (pagEl) {
      pagEl.innerHTML = '';
      const info = document.createElement('span');
      info.textContent = `Página ${catalogPage} de ${totalPages} (${fmtInt(filtered.length)} cuadros)`;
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
  const csvCache = new Map();

  async function loadTableRows(tabla) {
    if (csvCache.has(tabla.archivoCsv)) return csvCache.get(tabla.archivoCsv);
    const res = await fetch(resolveDataUrl(tabla.archivoCsv));
    if (!res.ok) throw new Error(`Error al cargar datos (${res.status})`);
    const text = await res.text();
    const parsed = d3.csvParse(text);
    csvCache.set(tabla.archivoCsv, parsed);
    return parsed;
  }

  function showCatalog(pushUrl = false) {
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
    if (titleEl) titleEl.textContent = cuadro.titulo;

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
      if (chartHost) chartHost.innerHTML = '<div class="loading-state">Cargando cifras...</div>';
      if (tableHost) tableHost.innerHTML = '<div class="loading-state">Cargando tabla...</div>';
      if (balanceHost) balanceHost.innerHTML = '<div class="loading-state">Cargando balance...</div>';

      let rawRows;
      try {
        rawRows = await loadTableRows(tabla);
      } catch (err) {
        if (chartHost) chartHost.innerHTML = `<div class="empty-state">${err.message}</div>`;
        if (tableHost) tableHost.innerHTML = `<div class="empty-state">${err.message}</div>`;
        if (balanceHost) balanceHost.innerHTML = `<div class="empty-state">${err.message}</div>`;
        return;
      }

      const varMap = new Map(tabla.variables.map((v) => [v.key, v.rotulo]));
      const visibleCols = tabla.columnas.filter((c) => !c.interna);
      const hasAgregado = tabla.columnas.some((c) => c.key === 'es_agregado');
      const hasOculta = tabla.columnas.some((c) => c.key === 'oculta_en_fuente');
      const hasMes = tabla.columnas.some((c) => c.key === 'mes');
      const hasTrimestre = tabla.columnas.some((c) => c.key === 'trimestre');
      const periodKey = pickPeriodKey(tabla.columnas);
      const categoryKey = pickCategoryKey(tabla.columnas, periodKey);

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

      const dimSelectWrap = document.getElementById('viewer-dim-wrap');
      const dimSelectLabel = document.getElementById('viewer-dim-label');
      const dimSelect = document.getElementById('viewer-dim-select');
      let dimKey = null;
      if (isContable) {
        // Choose extra dimension other than period, variable, valor
        const extra = visibleCols.find(
          (c) =>
            !['anio', 'mes', 'trimestre', 'periodo', 'gestion', 'fecha', 'variable', 'valor', 'preliminar'].includes(
              c.key,
            ) && c.tipo === 'string',
        );
        dimKey = extra ? extra.key : null;
      } else {
        dimKey = categoryKey;
      }

      if (dimSelectWrap && dimSelect && dimKey) {
        const distinctVals = [...new Set(rawRows.map((r) => cleanCellValue(dimKey, r[dimKey], varMap)).filter(Boolean))];
        if (distinctVals.length > 1 && distinctVals.length <= 450) {
          const colMeta = tabla.columnas.find((c) => c.key === dimKey);
          if (dimSelectLabel) dimSelectLabel.textContent = colMeta ? colMeta.label : 'Filtro';
          dimSelect.innerHTML = '';
          const allOpt = document.createElement('option');
          allOpt.value = '';
          allOpt.textContent = isContable ? distinctVals[0] : 'Todos';
          if (isContable) {
            allOpt.value = distinctVals[0];
          }
          dimSelect.appendChild(allOpt);
          const startIdx = isContable ? 1 : 0;
          for (const val of distinctVals.slice(startIdx)) {
            const opt = document.createElement('option');
            opt.value = val;
            opt.textContent = val;
            dimSelect.appendChild(opt);
          }
          dimSelectWrap.hidden = false;
        } else {
          dimSelectWrap.hidden = true;
          dimKey = null;
        }
      } else if (dimSelectWrap) {
        dimSelectWrap.hidden = true;
        dimKey = null;
      }

      let currentPage = 1;

      function getFilteredRows() {
        const showTotals = !hasAgregado || (totalesCheck ? totalesCheck.checked : true);
        const showHidden = !hasOculta || (ocultasCheck ? ocultasCheck.checked : false);
        const selectedDim = dimKey && dimSelect ? dimSelect.value : '';
        const q = normalizeText(rowFilterInput ? rowFilterInput.value : '');

        return rawRows.filter((r) => {
          if (!showTotals && parseBool(r.es_agregado)) return false;
          if (!showHidden && parseBool(r.oculta_en_fuente)) return false;
          if (selectedDim && cleanCellValue(dimKey, r[dimKey], varMap) !== selectedDim) return false;
          if (q) {
            let matched = false;
            for (const c of visibleCols) {
              if (normalizeText(cleanCellValue(c.key, r[c.key], varMap)).includes(q)) {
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
        const hasValor = tabla.columnas.some((c) => c.key === 'valor');
        if (!hasValor || !filtered.length) {
          chartHost.innerHTML = '<div class="empty-state">No hay valores numéricos suficientes para graficar.</div>';
          if (chartNote) chartNote.textContent = '';
          return;
        }

        // Safely aggregate/cap rows so 91k-row tables render instantaneously
        const numericRows = [];
        for (const r of filtered) {
          const val = toNum(r.valor);
          if (val === null) continue;
          numericRows.push({ r, val });
          if (numericRows.length >= 20000) break;
        }
        if (!numericRows.length) {
          chartHost.innerHTML = '<div class="empty-state">Todos los registros filtrados carecen de cifra numérica.</div>';
          if (chartNote) chartNote.textContent = '';
          return;
        }

        if (viewerOjs) viewerOjs.runtime.dispose();
        viewerOjs = createOjsModule();
        defineResponsiveWidth(viewerOjs.main, chartHost, 280, 1080);

        if (periodKey && (periodKey === 'anio' || periodKey === 'gestion')) {
          // Aggregate by year (mean if rates/indices or sum if totals? Prefer distinct series / top 1)
          const byYearCat = new Map();
          const seriesCounts = new Map();
          for (const { r, val } of numericRows) {
            const yr = toNum(r[periodKey]);
            if (yr === null) continue;
            const catRaw = categoryKey ? cleanCellValue(categoryKey, r[categoryKey], varMap) : '';
            const cat = catRaw || 'Serie';
            seriesCounts.set(cat, (seriesCounts.get(cat) || 0) + 1);
            const k = `${yr}||${cat}`;
            const cur = byYearCat.get(k) || { anio: yr, cat, sum: 0, n: 0 };
            cur.sum += val;
            cur.n += 1;
            byYearCat.set(k, cur);
          }
          const topCats = [...seriesCounts.entries()]
            .sort((a, b) => b[1] - a[1])
            .slice(0, 6)
            .map(([k]) => k);
          const topSet = new Set(topCats);
          const plotRows = [];
          for (const item of byYearCat.values()) {
            if (!topSet.has(item.cat)) continue;
            plotRows.push({ anio: item.anio, cat: item.cat, valor: item.sum / item.n });
          }
          plotRows.sort((a, b) => a.anio - b.anio);

          if (chartNote) {
            chartNote.textContent =
              filtered.length > 20000
                ? 'Gráfico resumido sobre las primeras 20.000 filas filtradas. Use filtros o la pestaña Tabla para revisar el detalle completo.'
                : topCats.length === 6 && seriesCounts.size > 6
                  ? `Mostrando las 6 series más frecuentes de ${fmtInt(seriesCounts.size)} categorías.`
                  : `${fmtInt(filtered.length)} registros filtrados.`;
          }

          defineChart(
            viewerOjs.main,
            'viewerPlot',
            chartHost,
            (width) =>
              Plot.plot({
                width,
                height: 300,
                marginLeft: 62,
                marginBottom: 34,
                style: PLOT_STYLE,
                x: { label: null, tickFormat: 'd' },
                y: { grid: true, label: cuadro.unidad },
                color: {
                  legend: topCats.length > 1,
                  range: [
                    PALETTE.accent,
                    PALETTE.danger,
                    PALETTE.warn,
                    PALETTE.green,
                    PALETTE.purple,
                    PALETTE.inkMuted,
                  ],
                },
                marks: [
                  Plot.ruleY([0], { stroke: PALETTE.borderStrong }),
                  Plot.lineY(plotRows, {
                    x: 'anio',
                    y: 'valor',
                    stroke: topCats.length > 1 ? 'cat' : PALETTE.accent,
                    strokeWidth: 2,
                  }),
                  Plot.dot(plotRows, {
                    x: 'anio',
                    y: 'valor',
                    fill: topCats.length > 1 ? 'cat' : PALETTE.accent,
                    r: plotRows.length > 150 ? 1.5 : 2.8,
                    tip: { format: { x: 'd', y: (d) => formatNumberFriendly(d) } },
                  }),
                ],
              }),
            ['width'],
          );
        } else {
          // Cross-section top bars
          const agg = new Map();
          for (const { r, val } of numericRows) {
            const label = categoryKey ? cleanCellValue(categoryKey, r[categoryKey], varMap) : 'Valor';
            const k = label || 'Total';
            const cur = agg.get(k) || { label: k, sum: 0, n: 0 };
            cur.sum += val;
            cur.n += 1;
            agg.set(k, cur);
          }
          const barRows = [...agg.values()]
            .map((x) => ({ label: x.label, valor: x.sum / x.n }))
            .sort((a, b) => b.valor - a.valor)
            .slice(0, 15);
          if (chartNote) chartNote.textContent = `Resumen de las ${barRows.length} categorías principales.`;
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
                x: { grid: true, label: cuadro.unidad },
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
        const hasVar = tabla.columnas.some((c) => c.key === 'variable');
        const hasVal = tabla.columnas.some((c) => c.key === 'valor');
        if (!hasVar || !hasVal) {
          balanceHost.innerHTML = '<div class="empty-state">Este recurso no tiene estructura pivotable por concepto.</div>';
          return;
        }

        const periodLabels = [
          ...new Set(filtered.map((r) => buildPeriodLabel(r, hasMes, hasTrimestre)).filter(Boolean)),
        ].sort();
        const shownPeriods = periodLabels.slice(-12);
        const periodSet = new Set(shownPeriods);

        const pivotMap = new Map();
        const varOrder = [];
        for (const v of tabla.variables) {
          if (!pivotMap.has(v.key)) {
            pivotMap.set(v.key, { label: v.rotulo, tipo: v.tipo, vals: {} });
            varOrder.push(v.key);
          }
        }
        for (const r of filtered) {
          const p = buildPeriodLabel(r, hasMes, hasTrimestre);
          if (!periodSet.has(p)) continue;
          const vk = r.variable || '';
          if (!pivotMap.has(vk)) {
            pivotMap.set(vk, {
              label: cleanCellValue('variable', vk, varMap),
              tipo: 'Partida',
              vals: {},
            });
            varOrder.push(vk);
          }
          pivotMap.get(vk).vals[p] = r.valor;
        }

        const rows = varOrder
          .map((vk) => {
            const rec = pivotMap.get(vk);
            const rowObj = { concepto: rec.label, _tipo: rec.tipo };
            let anyVal = false;
            for (const p of shownPeriods) {
              rowObj[`p_${p}`] = rec.vals[p] ?? null;
              if (rec.vals[p] !== undefined && rec.vals[p] !== '') anyVal = true;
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
            format: (v) => formatNumberFriendly(v),
          })),
        ];

        renderEditorialTable(balanceHost, {
          caption:
            periodLabels.length > shownPeriods.length
              ? `Estado contable (${shownPeriods[0]}–${shownPeriods[shownPeriods.length - 1]}, últimos ${shownPeriods.length} de ${periodLabels.length} periodos). Descargue el archivo completo para ver todo el histórico.`
              : `Estado contable (${shownPeriods.length} periodos) · ${cuadro.unidad}`,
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
            out[c.key] = cleanCellValue(c.key, r[c.key], varMap);
          }
          out._isTotal = hasAgregado && parseBool(r.es_agregado);
          return out;
        });

        renderEditorialTable(tableHost, {
          caption: `Mostrando ${fmtInt(slice.length)} de ${fmtInt(filtered.length)} registros (página ${currentPage} de ${totalPages})`,
          columns: visibleCols.map((c) => ({
            key: c.key,
            label: c.label,
            numeric: c.tipo === 'number' && !['anio', 'mes', 'trimestre', 'gestion'].includes(c.key),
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

      if (totalesCheck) totalesCheck.onchange = refreshAll;
      if (ocultasCheck) ocultasCheck.onchange = refreshAll;
      if (dimSelect) dimSelect.onchange = refreshAll;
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
