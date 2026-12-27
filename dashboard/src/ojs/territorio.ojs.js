import boliviaGeojson from '../data/bolivia-deptos.json';
import {
  PALETTE,
  PLOT_STYLE,
  Plot,
  computeNumericXTicks,
  computeYearTicks,
  createOjsModule,
  defineChart,
  defineResponsiveWidth,
  esCollator,
  fetchJson,
  fmtCompactEs,
  fmtDec,
  fmtInt,
  fmtPct,
  getBaseUrl,
  initScrollHints,
  initTabs,
  normalizeText,
  renderBoliviaChoropleth,
  renderEditorialTable,
  renderLegend,
  toNum,
} from './runtime.js';

const MUNI_PAGE_SIZE = 50;

function formatIndValue(v, ind) {
  const n = toNum(v);
  if (n === null) return ind.emptyLabel || 'Sin dato';
  switch (ind.formato) {
    case 'dec1':
      return fmtDec(n, 1);
    case 'dec2':
      return fmtDec(n, 2);
    case 'dec3':
      return fmtDec(n, 3);
    case 'pct1':
      return fmtPct(n, 1);
    default:
      return fmtInt(n);
  }
}

function formatIndTick(v, ind) {
  const n = toNum(v);
  if (n === null) return '';
  if (ind.formato === 'pct1') return `${fmtInt(n)}%`;
  if (ind.formato === 'dec3') return fmtDec(n, 2);
  if (Math.abs(n) >= 1000) return fmtCompactEs(n);
  if (ind.formato === 'dec2') return fmtDec(n, 1);
  return fmtInt(n);
}

function computeGlobalDomain(ind) {
  const vals = [];
  for (const code of Object.keys(ind.valores || {})) {
    for (const v of ind.valores[code] || []) {
      const n = toNum(v);
      if (n !== null) vals.push(n);
    }
  }
  if (!vals.length) return [0, 1];
  const minVal = Math.min(...vals);
  const maxVal = Math.max(...vals);
  return [minVal, maxVal === minVal ? minVal + 1 : maxVal];
}

function buildGapAwareSeries(anios, rawValues) {
  const isAnnual =
    anios.length > 6 &&
    anios.slice(1).filter((y, i) => y - anios[i] === 1).length >= Math.floor(anios.length / 2);
  const out = [];
  for (let i = 0; i < anios.length; i += 1) {
    if (isAnnual && i > 0 && anios[i] - anios[i - 1] > 1) {
      for (let missingY = anios[i - 1] + 1; missingY < anios[i]; missingY += 1) {
        out.push({ anio: missingY, valor: null });
      }
    }
    out.push({ anio: anios[i], valor: toNum(rawValues[i]) });
  }
  return out;
}

function lookupYearValue(ind, code, targetYear) {
  const exactIdx = ind.anios.indexOf(targetYear);
  if (exactIdx >= 0) {
    return { val: toNum(ind.valores?.[code]?.[exactIdx]), anio: targetYear, exact: true };
  }
  // For sparse census series in the multi-indicator table, fall back to latest year <= targetYear
  let bestIdx = -1;
  for (let i = 0; i < ind.anios.length; i += 1) {
    if (ind.anios[i] <= targetYear) bestIdx = i;
  }
  if (bestIdx >= 0) {
    return { val: toNum(ind.valores?.[code]?.[bestIdx]), anio: ind.anios[bestIdx], exact: false };
  }
  return { val: toNum(ind.valores?.[code]?.[0]), anio: ind.anios[0], exact: false };
}

export async function mountTerritorio() {
  const data = await fetchJson('data/views/territorio.json');
  const base = getBaseUrl();

  const kpiIds = [
    'kpi-ter-deptos',
    'kpi-ter-indicadores',
    'kpi-ter-munis',
    'kpi-ter-ciudades',
  ];
  data.kpis.forEach((k, i) => {
    const el = document.getElementById(kpiIds[i]);
    const de = document.getElementById(`${kpiIds[i]}-delta`);
    if (el) el.textContent = fmtInt(k.value);
    if (de) de.textContent = k.delta || '';
  });

  const transfNote = document.getElementById('ter-transf-note');
  if (transfNote && data.notaTransferencias) transfNote.textContent = data.notaTransferencias;

  const deptByCode = new Map(data.departamentos.map((d) => [d.codigo, d.departamento]));
  const transferenciasAll = data.municipios.filter((m) => toNum(m.idh2025) !== null);
  const indicatorsByAmbito = new Map();
  for (const ind of data.indicadores) {
    if (!indicatorsByAmbito.has(ind.ambito)) indicatorsByAmbito.set(ind.ambito, []);
    indicatorsByAmbito.get(ind.ambito).push(ind);
  }
  const indicatorById = new Map(data.indicadores.map((ind) => [ind.id, ind]));
  const domainCache = new Map(data.indicadores.map((ind) => [ind.id, computeGlobalDomain(ind)]));

  const urlParams = new URLSearchParams(window.location.search);
  const initialDeptoCode = urlParams.get('depto');
  let selectedDeptoCode = deptByCode.has(initialDeptoCode) ? initialDeptoCode : null;

  let activeAmbito = data.ambitos[0];
  let activeInd =
    indicatorById.get(activeAmbito.defaultIndicador) ||
    indicatorsByAmbito.get(activeAmbito.id)?.[0] ||
    data.indicadores[0];
  let activeYearIdx = Math.max(0, activeInd.anios.length - 1);

  let muniQuery = '';
  let muniPage = 1;
  let muniSortKey = 'poblacion';
  let muniSortDir = 'descending';
  let playTimer = null;

  const ambitoHost = document.getElementById('ter-ambito-tabs');
  const chipHost = document.getElementById('ter-metric-chips');
  const yearSlider = document.getElementById('ter-year-slider');
  const yearPrev = document.getElementById('ter-year-prev');
  const yearNext = document.getElementById('ter-year-next');
  const yearOutput = document.getElementById('ter-year-output');
  const yearMinEl = document.getElementById('ter-year-min');
  const yearMaxEl = document.getElementById('ter-year-max');
  const yearPlayBtn = document.getElementById('ter-year-play');

  const mapSourceLink = document.getElementById('ter-map-source-link');
  const mapDesc = document.getElementById('ter-map-desc');
  const selectedBar = document.getElementById('ter-selected-bar');
  const selectedInfo = document.getElementById('ter-selected-info');
  const resetMapBtn = document.getElementById('ter-reset-depto');

  const barMeta = document.getElementById('ter-bar-meta');
  const barDesc = document.getElementById('ter-bar-desc');
  const barNote = document.getElementById('ter-bar-note');

  const trendDesc = document.getElementById('ter-trend-desc');
  const trendMeta = document.getElementById('ter-trend-meta');
  const trendResetBtn = document.getElementById('ter-trend-reset');
  const trendLegend = document.getElementById('ter-trend-legend');
  const trendNote = document.getElementById('ter-trend-note');
  const deptoSelect = document.getElementById('ter-muni-depto');

  const prefersReducedMotion =
    typeof window !== 'undefined' &&
    window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
  if (yearPlayBtn && prefersReducedMotion) {
    yearPlayBtn.hidden = true;
  }

  // Two independent responsive width modules so span-6 ranking and span-12 trend measure accurately
  const halfModule = createOjsModule();
  defineResponsiveWidth(halfModule.main, document.getElementById('ter-bar-chart'), 260, 560);
  const fullModule = createOjsModule();
  defineResponsiveWidth(fullModule.main, document.getElementById('ter-trend-chart'), 260, 1140);

  function stopPlayback() {
    if (playTimer !== null) {
      clearInterval(playTimer);
      playTimer = null;
    }
    if (yearPlayBtn) {
      yearPlayBtn.textContent = 'Reproducir';
      yearPlayBtn.setAttribute('aria-pressed', 'false');
    }
  }

  function syncUrl() {
    const params = new URLSearchParams(window.location.search);
    if (selectedDeptoCode) params.set('depto', selectedDeptoCode);
    else params.delete('depto');
    const qs = params.toString();
    const nextUrl = `${window.location.pathname}${qs ? `?${qs}` : ''}`;
    window.history.replaceState({ depto: selectedDeptoCode }, '', nextUrl);
  }

  function syncSliderUi() {
    const anios = activeInd.anios;
    const maxIdx = Math.max(0, anios.length - 1);
    const activeYear = anios[activeYearIdx];
    if (yearSlider) {
      yearSlider.min = '0';
      yearSlider.max = String(maxIdx);
      yearSlider.value = String(activeYearIdx);
      yearSlider.disabled = maxIdx === 0;
      yearSlider.setAttribute('aria-valuetext', String(activeYear));
      yearSlider.style.setProperty('--attr-min', '0');
      yearSlider.style.setProperty('--attr-max', String(maxIdx));
      yearSlider.style.setProperty('--control-value', String(activeYearIdx));
    }
    if (yearOutput) yearOutput.textContent = String(activeYear);
    if (yearMinEl) yearMinEl.textContent = String(anios[0]);
    if (yearMaxEl) yearMaxEl.textContent = String(anios[maxIdx]);
    if (yearPrev) yearPrev.disabled = activeYearIdx <= 0;
    if (yearNext) yearNext.disabled = activeYearIdx >= maxIdx;
  }

  function setSelectedDepto(nextCode) {
    const normalized = nextCode && deptByCode.has(nextCode) ? nextCode : null;
    selectedDeptoCode = normalized;
    muniPage = 1;
    if (deptoSelect) deptoSelect.value = selectedDeptoCode || '';
    syncUrl();
    renderVisuals();
    renderDeptoTable();
    renderMuniTable();
    renderTransferenciasTable();
    renderCiudadesTable();
  }

  function toggleDepto(code) {
    setSelectedDepto(selectedDeptoCode === code ? null : code);
  }

  function syncAmbitoTabState() {
    if (!ambitoHost) return;
    for (const btn of ambitoHost.querySelectorAll('button[role="tab"]')) {
      const selected = btn.dataset.ambitoId === activeAmbito.id;
      btn.setAttribute('aria-selected', selected ? 'true' : 'false');
      btn.setAttribute('tabindex', selected ? '0' : '-1');
    }
  }

  function renderAmbitoTabs() {
    if (!ambitoHost) return;
    if (ambitoHost.querySelectorAll('button[role="tab"]').length === data.ambitos.length) {
      syncAmbitoTabState();
      return;
    }
    ambitoHost.innerHTML = '';
    for (const amb of data.ambitos) {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.role = 'tab';
      btn.id = `ter-ambito-${amb.id}`;
      btn.dataset.ambitoId = amb.id;
      btn.className = 'tab-btn';
      btn.textContent = amb.label;
      btn.addEventListener('click', () => {
        if (activeAmbito.id === amb.id) return;
        stopPlayback();
        activeAmbito = amb;
        activeInd =
          indicatorById.get(amb.defaultIndicador) || indicatorsByAmbito.get(amb.id)[0];
        activeYearIdx = Math.max(0, activeInd.anios.length - 1);
        syncAmbitoTabState();
        renderChips();
        syncSliderUi();
        renderVisuals();
        renderDeptoTable();
        btn.scrollIntoView({ block: 'nearest', inline: 'nearest', container: 'nearest' });
      });
      btn.addEventListener('keydown', (event) => {
        const idx = data.ambitos.indexOf(amb);
        let targetIdx = -1;
        if (event.key === 'ArrowRight') targetIdx = (idx + 1) % data.ambitos.length;
        else if (event.key === 'ArrowLeft')
          targetIdx = (idx - 1 + data.ambitos.length) % data.ambitos.length;
        else if (event.key === 'Home') targetIdx = 0;
        else if (event.key === 'End') targetIdx = data.ambitos.length - 1;
        if (targetIdx >= 0) {
          event.preventDefault();
          const targetBtn = document.getElementById(`ter-ambito-${data.ambitos[targetIdx].id}`);
          targetBtn?.focus();
          targetBtn?.click();
        }
      });
      ambitoHost.appendChild(btn);
    }
    syncAmbitoTabState();
    initScrollHints(ambitoHost);
  }

  function syncChipState() {
    if (!chipHost) return;
    for (const btn of chipHost.querySelectorAll('button.chip')) {
      btn.setAttribute('aria-pressed', btn.dataset.indId === activeInd.id ? 'true' : 'false');
    }
  }

  function renderChips() {
    if (!chipHost) return;
    chipHost.innerHTML = '';
    const list = indicatorsByAmbito.get(activeAmbito.id) || [];
    for (const ind of list) {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.id = `ter-chip-${ind.id}`;
      btn.dataset.indId = ind.id;
      btn.className = 'chip';
      btn.setAttribute('aria-pressed', ind.id === activeInd.id ? 'true' : 'false');
      btn.textContent = ind.label;
      btn.addEventListener('click', () => {
        if (activeInd.id === ind.id) return;
        stopPlayback();
        activeInd = ind;
        activeYearIdx = Math.max(0, activeInd.anios.length - 1);
        syncChipState();
        syncSliderUi();
        renderVisuals();
        renderDeptoTable();
        btn.scrollIntoView({ block: 'nearest', inline: 'nearest', container: 'nearest' });
      });
      chipHost.appendChild(btn);
    }
    initScrollHints(chipHost);
  }

  function renderVisuals() {
    const ind = activeInd;
    const activeYear = ind.anios[activeYearIdx];
    const activeColor = ind.escala === 'seq_danger' ? PALETTE.danger : PALETTE.accent;
    const globalDomain = domainCache.get(ind.id);
    const valuesByDepto = {};
    const rowsAll = [];
    for (const d of data.departamentos) {
      const val = toNum(ind.valores?.[d.codigo]?.[activeYearIdx]);
      valuesByDepto[d.departamento] = val;
      valuesByDepto[d.codigo] = val;
      rowsAll.push({ codigo: d.codigo, departamento: d.departamento, valor: val });
    }

    if (mapSourceLink) {
      mapSourceLink.href = `${base}datos/?cuadro=${encodeURIComponent(ind.cuadro)}`;
    }
    if (mapDesc) {
      mapDesc.textContent = `${ind.titulo} (${activeYear}).`;
    }

    if (selectedBar && selectedInfo) {
      if (selectedDeptoCode) {
        const name = deptByCode.get(selectedDeptoCode);
        const val = toNum(ind.valores?.[selectedDeptoCode]?.[activeYearIdx]);
        selectedInfo.textContent = `${name} (${activeYear}): ${formatIndValue(val, ind)}${val !== null ? ` · ${ind.unidad}` : ''}`;
        selectedBar.classList.toggle('is-danger', ind.escala === 'seq_danger');
        selectedBar.hidden = false;
      } else {
        selectedBar.hidden = true;
      }
    }

    renderBoliviaChoropleth('#ter-map', {
      geojson: boliviaGeojson,
      valuesByDepto,
      domain: globalDomain,
      palette: ind.escala,
      emptyLabel: ind.emptyLabel || 'Sin dato',
      legendLabel: `${ind.label} · ${ind.unidad} (escala ${ind.anios[0]}–${ind.anios[ind.anios.length - 1]})`,
      selectedDepto: selectedDeptoCode,
      formatValue: (v) => formatIndValue(v, ind),
      onSelectDepto: (code) => toggleDepto(code),
    });

    // Clasificación horizontal bar chart
    const validRows = rowsAll
      .filter((r) => r.valor !== null)
      .sort((a, b) => b.valor - a.valor)
      .map((r) => ({
        ...r,
        activo: !selectedDeptoCode || r.codigo === selectedDeptoCode,
      }));
    const missingDepts = rowsAll.filter((r) => r.valor === null).map((r) => r.departamento);

    if (barMeta) barMeta.textContent = `${ind.unidad} · ${activeYear}`;
    if (barDesc) {
      barDesc.textContent =
        validRows.length === 9
          ? 'Comparación ordenada entre los nueve departamentos.'
          : `Comparación entre los ${validRows.length} departamentos con registro.`;
    }
    if (barNote) {
      if (missingDepts.length > 0) {
        barNote.textContent = `${ind.emptyLabel}: ${missingDepts.join(', ')}.`;
        barNote.hidden = false;
      } else {
        barNote.hidden = true;
      }
    }

    const barMax = validRows.length ? Math.max(...validRows.map((r) => r.valor)) : 1;
    const barMin = validRows.length ? Math.min(0, ...validRows.map((r) => r.valor)) : 0;
    defineChart(
      halfModule.main,
      'terBar',
      '#ter-bar-chart',
      (width) => {
        const marginLeft = width < 380 ? 86 : 96;
        const marginRight = 24;
        const plotWidth = Math.max(80, width - marginLeft - marginRight);
        const xTicks = computeNumericXTicks(barMin, barMax, plotWidth, (d) => formatIndTick(d, ind), {
          minGapPx: 14,
          maxTicks: 5,
        });
        const svgNode = Plot.plot({
          width,
          height: Math.max(220, validRows.length * 32 + 48),
          marginLeft,
          marginRight,
          marginBottom: 42,
          marginTop: 8,
          style: PLOT_STYLE,
          x: {
            grid: true,
            domain: [barMin, barMax === barMin ? barMin + 1 : barMax],
            ticks: xTicks,
            label: ind.unidad,
            tickFormat: (d) => formatIndTick(d, ind),
            tickPadding: 6,
          },
          y: { label: null },
          marks: [
            Plot.barX(validRows, {
              y: 'departamento',
              x: 'valor',
              sort: { y: '-x' },
              fill: (d) => (d.activo ? activeColor : PALETTE.borderStrong),
              tip: {
                format: {
                  y: true,
                  x: (d) => formatIndValue(d, ind),
                },
              },
            }),
          ],
        });
        // Wire direct click-to-select on both bar rects and y-axis labels
        const rects = svgNode.querySelectorAll('g[aria-label="bar"] rect');
        rects.forEach((rect, idx) => {
          const item = validRows[idx];
          if (!item) return;
          rect.style.cursor = 'pointer';
          rect.dataset.codigo = item.codigo;
          rect.addEventListener('click', () => toggleDepto(item.codigo));
        });
        const yLabels = svgNode.querySelectorAll('g[aria-label="y-axis tick label"] text');
        yLabels.forEach((labelEl) => {
          const txt = labelEl.textContent?.trim();
          const match = validRows.find((r) => r.departamento === txt);
          if (!match) return;
          labelEl.style.cursor = 'pointer';
          labelEl.addEventListener('click', () => toggleDepto(match.codigo));
        });
        return svgNode;
      },
      ['width'],
    );

    // Evolución full-width chart
    const selectedName = selectedDeptoCode ? deptByCode.get(selectedDeptoCode) : null;
    const isRateSeries = /promedio|densidad|índice/i.test(ind.nacionalLabel || '');
    const selectedSeriesPts = selectedDeptoCode
      ? buildGapAwareSeries(ind.anios, ind.valores?.[selectedDeptoCode] || [])
      : buildGapAwareSeries(ind.anios, ind.nacional || []);
    const activeVal = selectedDeptoCode
      ? toNum(ind.valores?.[selectedDeptoCode]?.[activeYearIdx])
      : toNum(ind.nacional?.[activeYearIdx]);

    if (trendResetBtn) trendResetBtn.hidden = !selectedDeptoCode;
    if (trendDesc) {
      trendDesc.textContent = selectedName
        ? `${ind.titulo} — ${selectedName} frente al resto de departamentos (${ind.anios[0]}–${ind.anios[ind.anios.length - 1]}).`
        : `${ind.titulo} — ${ind.nacionalLabel} (${ind.anios[0]}–${ind.anios[ind.anios.length - 1]}).`;
    }
    if (trendMeta) {
      trendMeta.textContent = `${selectedName || ind.nacionalLabel} · ${activeYear}: ${formatIndValue(activeVal, ind)}`;
    }
    if (trendLegend) {
      trendLegend.innerHTML = '';
      if (selectedName) {
        trendLegend.appendChild(
          renderLegend([
            { label: selectedName, color: activeColor },
            { label: 'Otros departamentos', color: PALETTE.borderStrong },
          ]),
        );
      } else {
        const items = [{ label: ind.nacionalLabel, color: activeColor }];
        if (isRateSeries) items.push({ label: 'Departamentos', color: PALETTE.borderStrong });
        trendLegend.appendChild(renderLegend(items));
      }
    }
    if (trendNote) {
      if (ind.nota) {
        trendNote.textContent = ind.nota;
        trendNote.hidden = false;
      } else {
        trendNote.hidden = true;
      }
    }

    // Build background context lines for all departments when viewing a dept or rate series
    const bgLines = [];
    if (selectedDeptoCode || isRateSeries) {
      for (const d of data.departamentos) {
        if (selectedDeptoCode && d.codigo === selectedDeptoCode) continue;
        const pts = buildGapAwareSeries(ind.anios, ind.valores?.[d.codigo] || []);
        for (const p of pts) bgLines.push({ ...p, departamento: d.departamento });
      }
    }

    const allTrendVals = [
      ...selectedSeriesPts.map((p) => p.valor),
      ...bgLines.map((p) => p.valor),
    ].filter((v) => v !== null);
    const tMinRaw = allTrendVals.length ? Math.min(...allTrendVals) : 0;
    const tMaxRaw = allTrendVals.length ? Math.max(...allTrendVals) : 1;
    const yLo =
      ind.formato === 'pct1' || tMinRaw >= 0 ? Math.max(0, tMinRaw > 0 && isRateSeries ? Math.floor(tMinRaw * 0.9) : 0) : tMinRaw;
    const yHi = tMaxRaw <= yLo ? yLo + 1 : tMaxRaw * 1.06;

    defineChart(
      fullModule.main,
      'terTrend',
      '#ter-trend-chart',
      (width) => {
        const marginLeft = width < 420 ? 48 : 58;
        const marginRight = 22;
        const plotWidth = Math.max(80, width - marginLeft - marginRight);
        const xTicks = computeYearTicks(ind.anios, plotWidth, {
          minSpacingPx: 50,
          includeLast: true,
        });
        const marks = [
          Plot.ruleX([activeYear], {
            stroke: PALETTE.inkMuted,
            strokeDasharray: '4 3',
            strokeWidth: 1.25,
          }),
        ];
        if (bgLines.length) {
          marks.push(
            Plot.lineY(bgLines, {
              x: 'anio',
              y: 'valor',
              z: 'departamento',
              defined: (d) => d.valor !== null,
              stroke: PALETTE.borderStrong,
              strokeWidth: 1.1,
              strokeOpacity: selectedDeptoCode ? 0.85 : 0.65,
            }),
          );
        }
        marks.push(
          Plot.lineY(selectedSeriesPts, {
            x: 'anio',
            y: 'valor',
            defined: (d) => d.valor !== null,
            stroke: activeColor,
            strokeWidth: 2.5,
          }),
          Plot.dot(
            selectedSeriesPts.filter((p) => p.valor !== null),
            {
              x: 'anio',
              y: 'valor',
              fill: (d) => (d.anio === activeYear ? PALETTE.surface : activeColor),
              stroke: activeColor,
              strokeWidth: (d) => (d.anio === activeYear ? 2.5 : 0),
              r: (d) => (d.anio === activeYear ? 5 : 2.6),
              tip: {
                format: {
                  x: 'd',
                  y: (d) => formatIndValue(d, ind),
                },
              },
            },
          ),
        );
        return Plot.plot({
          width,
          height: 270,
          marginLeft,
          marginRight,
          marginBottom: 34,
          marginTop: 26,
          style: PLOT_STYLE,
          y: {
            grid: true,
            domain: [yLo, yHi],
            label: ind.unidad,
            tickFormat: (d) => formatIndTick(d, ind),
          },
          x: {
            label: null,
            domain: [ind.anios[0] - 0.5, ind.anios[ind.anios.length - 1] + 0.5],
            ticks: xTicks,
            tickFormat: 'd',
          },
          marks,
        });
      },
      ['width'],
    );
  }

  function renderDeptoTable() {
    const activeYear = activeInd.anios[activeYearIdx];
    const ambIndicators = indicatorsByAmbito.get(activeAmbito.id) || [];
    const fallbackUsed = ambIndicators.some((ind) => !ind.anios.includes(activeYear));

    const tableRows = data.departamentos.map((d) => {
      const row = { codigo: d.codigo, departamento: d.departamento };
      for (const ind of ambIndicators) {
        const hit = lookupYearValue(ind, d.codigo, activeYear);
        row[ind.id] = hit.val;
        row[`__yr_${ind.id}`] = hit.anio;
      }
      return row;
    });

    const columns = [
      { key: 'departamento', label: 'Departamento' },
      ...ambIndicators.map((ind) => ({
        key: ind.id,
        label: ind.label,
        numeric: true,
        render: (val, row) => {
          const span = document.createElement('span');
          span.textContent = formatIndValue(val, ind);
          const yr = row[`__yr_${ind.id}`];
          if (yr !== activeYear && yr !== undefined) {
            const sub = document.createElement('span');
            sub.className = 'cell-sub';
            sub.textContent = String(yr);
            span.appendChild(sub);
          }
          return span;
        },
      })),
    ];

    renderEditorialTable('#ter-depto-table', {
      caption: fallbackUsed
        ? `Ámbito ${activeAmbito.label} · ${activeYear} (las series censales muestran el último dato disponible hasta ${activeYear})`
        : `Ámbito ${activeAmbito.label} · comparativa de los 9 departamentos (${activeYear})`,
      initialSortKey: activeInd.id,
      initialSortDir: 'descending',
      stickyFirstCol: true,
      tableClassName: 'is-sticky-compact',
      highlightRow: (row) => selectedDeptoCode && row.codigo === selectedDeptoCode,
      onRowClick: (row) => toggleDepto(row.codigo),
      columns,
      rows: tableRows,
    });
  }

  function renderMuniTable() {
    const q = normalizeText(muniQuery);
    const filtered = data.municipios.filter((row) => {
      if (selectedDeptoCode && row.deptoCodigo !== selectedDeptoCode) return false;
      if (!q) return true;
      return (
        normalizeText(row.municipio).includes(q) ||
        normalizeText(row.departamento).includes(q)
      );
    });

    const factor = muniSortDir === 'ascending' ? 1 : -1;
    const sorted = [...filtered].sort((a, b) => {
      if (muniSortKey === 'poblacion' || muniSortKey === 'pob2012' || muniSortKey === 'idh2025') {
        const na = toNum(a[muniSortKey]);
        const nb = toNum(b[muniSortKey]);
        if (na === null && nb === null) return 0;
        if (na === null) return 1;
        if (nb === null) return -1;
        const diff = na - nb;
        if (diff !== 0) return factor * diff;
      } else {
        const diff = esCollator.compare(String(a[muniSortKey] || ''), String(b[muniSortKey] || ''));
        if (diff !== 0) return factor * diff;
      }
      return (
        esCollator.compare(String(a.departamento || ''), String(b.departamento || '')) ||
        esCollator.compare(String(a.municipio || ''), String(b.municipio || ''))
      );
    });

    const totalPages = Math.max(1, Math.ceil(sorted.length / MUNI_PAGE_SIZE));
    if (muniPage > totalPages) muniPage = totalPages;
    const start = (muniPage - 1) * MUNI_PAGE_SIZE;
    const slice = sorted.slice(start, start + MUNI_PAGE_SIZE);

    const noun = sorted.length === 1 ? 'municipio' : 'municipios';
    const countEl = document.getElementById('ter-muni-count');
    if (countEl) countEl.textContent = `${fmtInt(sorted.length)} ${noun}`;

    const scopeLabel = selectedDeptoCode ? ` · ${deptByCode.get(selectedDeptoCode)}` : '';
    renderEditorialTable('#ter-muni-table', {
      caption: sorted.length
        ? `Mostrando ${fmtInt(start + 1)}–${fmtInt(start + slice.length)} de ${fmtInt(sorted.length)} ${noun}${scopeLabel}`
        : `Sin municipios para el filtro actual${scopeLabel}`,
      sortKey: muniSortKey,
      sortDir: muniSortDir,
      onSortChange: (key, dir) => {
        muniSortKey = key;
        muniSortDir = dir;
        muniPage = 1;
        renderMuniTable();
        document.querySelector('#ter-muni-table th[aria-sort] .sort-btn')?.focus();
      },
      columns: [
        { key: 'municipio', label: 'Municipio' },
        { key: 'departamento', label: 'Departamento' },
        { key: 'poblacion', label: 'Población 2024', numeric: true, format: fmtInt },
        { key: 'pob2012', label: 'Población 2012', numeric: true, format: fmtInt },
        {
          key: 'idh2025',
          label: 'Asignación',
          numeric: true,
          format: (v) => (toNum(v) === null ? '—' : fmtDec(v, 2)),
        },
      ],
      rows: slice,
    });

    const pagEl = document.getElementById('ter-muni-pagination');
    if (pagEl) {
      pagEl.innerHTML = '';
      if (sorted.length > 0) {
        const info = document.createElement('span');
        info.textContent = `Página ${muniPage} de ${totalPages} · ${fmtInt(sorted.length)} ${noun}`;
        const acts = document.createElement('div');
        acts.className = 'pagination-actions';
        const prev = document.createElement('button');
        prev.type = 'button';
        prev.className = 'btn';
        prev.textContent = 'Anterior';
        prev.disabled = muniPage <= 1;
        prev.addEventListener('click', () => {
          if (muniPage > 1) {
            muniPage -= 1;
            renderMuniTable();
          }
        });
        const next = document.createElement('button');
        next.type = 'button';
        next.className = 'btn';
        next.textContent = 'Siguiente';
        next.disabled = muniPage >= totalPages;
        next.addEventListener('click', () => {
          if (muniPage < totalPages) {
            muniPage += 1;
            renderMuniTable();
          }
        });
        acts.append(prev, next);
        pagEl.append(info, acts);
      }
    }
  }

  function renderTransferenciasTable() {
    const filtered = selectedDeptoCode
      ? transferenciasAll.filter((m) => m.deptoCodigo === selectedDeptoCode)
      : transferenciasAll;
    const scopeLabel = selectedDeptoCode ? ` · ${deptByCode.get(selectedDeptoCode)}` : '';
    renderEditorialTable('#ter-transf-table', {
      caption: `Transferencias anuales por impuesto a hidrocarburos (${data.ciudadesAnio || 2025}) · ${fmtInt(filtered.length)} municipios${scopeLabel}`,
      initialSortKey: 'idh2025',
      initialSortDir: 'descending',
      columns: [
        { key: 'municipio', label: 'Municipio' },
        { key: 'departamento', label: 'Departamento' },
        {
          key: 'idh2025',
          label: 'Millones de bolivianos',
          numeric: true,
          format: (v) => fmtDec(v, 2),
        },
      ],
      rows: filtered,
    });
  }

  function renderCiudadesTable() {
    const filtered = selectedDeptoCode
      ? data.ciudades.filter((c) => c.deptoCodigo === selectedDeptoCode)
      : data.ciudades;
    const scopeLabel = selectedDeptoCode ? ` · ${deptByCode.get(selectedDeptoCode)}` : '';
    renderEditorialTable('#ter-ciudades-table', {
      caption: `Ciudades capitales y El Alto (${data.ciudadesAnio || 2025}) · Líneas de pobreza (Bs/persona/mes) y visitantes de hospedaje · ${filtered.length} ${filtered.length === 1 ? 'ciudad' : 'ciudades'}${scopeLabel}`,
      initialSortKey: 'moderada',
      initialSortDir: 'descending',
      columns: [
        { key: 'ciudad', label: 'Ciudad' },
        { key: 'departamento', label: 'Departamento' },
        { key: 'moderada', label: 'Moderada', numeric: true, format: (v) => fmtDec(v, 1) },
        { key: 'extrema', label: 'Extrema', numeric: true, format: (v) => fmtDec(v, 1) },
        { key: 'visitantes', label: 'Visitantes', numeric: true, format: fmtInt },
      ],
      rows: filtered,
    });
  }

  // Bind controls
  if (yearSlider) {
    yearSlider.addEventListener('input', () => {
      stopPlayback();
      activeYearIdx = Number(yearSlider.value) || 0;
      syncSliderUi();
      renderVisuals();
      renderDeptoTable();
    });
  }
  yearPrev?.addEventListener('click', () => {
    stopPlayback();
    if (activeYearIdx > 0) {
      activeYearIdx -= 1;
      syncSliderUi();
      renderVisuals();
      renderDeptoTable();
    }
  });
  yearNext?.addEventListener('click', () => {
    stopPlayback();
    if (activeYearIdx < activeInd.anios.length - 1) {
      activeYearIdx += 1;
      syncSliderUi();
      renderVisuals();
      renderDeptoTable();
    }
  });
  yearPlayBtn?.addEventListener('click', () => {
    if (playTimer !== null) {
      stopPlayback();
      return;
    }
    if (prefersReducedMotion || activeInd.anios.length <= 1) return;
    if (activeYearIdx >= activeInd.anios.length - 1) activeYearIdx = 0;
    yearPlayBtn.textContent = 'Pausar';
    yearPlayBtn.setAttribute('aria-pressed', 'true');
    syncSliderUi();
    renderVisuals();
    renderDeptoTable();
    playTimer = window.setInterval(() => {
      if (activeYearIdx >= activeInd.anios.length - 1) {
        stopPlayback();
        return;
      }
      activeYearIdx += 1;
      syncSliderUi();
      renderVisuals();
      renderDeptoTable();
    }, 650);
  });

  resetMapBtn?.addEventListener('click', () => setSelectedDepto(null));
  trendResetBtn?.addEventListener('click', () => setSelectedDepto(null));

  if (deptoSelect) {
    for (const d of data.departamentos) {
      const opt = document.createElement('option');
      opt.value = d.codigo;
      opt.textContent = d.departamento;
      deptoSelect.appendChild(opt);
    }
    deptoSelect.value = selectedDeptoCode || '';
    deptoSelect.addEventListener('change', () => {
      setSelectedDepto(deptoSelect.value || null);
    });
  }

  const muniInput = document.getElementById('ter-muni-search');
  if (muniInput) {
    muniInput.addEventListener('input', () => {
      muniQuery = muniInput.value;
      muniPage = 1;
      renderMuniTable();
    });
  }

  initTabs('#ter-tabs');
  renderAmbitoTabs();
  renderChips();
  syncSliderUi();
  renderVisuals();
  renderDeptoTable();
  renderMuniTable();
  renderTransferenciasTable();
  renderCiudadesTable();
}
