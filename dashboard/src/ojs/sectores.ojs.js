import {
  PALETTE,
  PLOT_STYLE,
  Plot,
  computeNumericXTicks,
  computeYearTicks,
  createOjsModule,
  defineChart,
  defineResponsiveWidth,
  fetchJson,
  fmtCompactEs,
  fmtDec,
  fmtInt,
  renderLegend,
  renderSubareaCards,
} from './runtime.js';

function setMeta(id, text) {
  const el = document.getElementById(id);
  if (el && text) el.textContent = text;
}

export async function mountSectores() {
  const data = await fetchJson('data/views/sectores.json');
  const kpiIds = ['kpi-sec-cuadros', 'kpi-sec-mineria', 'kpi-sec-litio', 'kpi-sec-regalias'];
  data.kpis.forEach((k, i) => {
    const el = document.getElementById(kpiIds[i]);
    const de = document.getElementById(`${kpiIds[i]}-delta`);
    if (el) {
      if (k.unit === 't') el.textContent = `${fmtInt(k.value)} t`;
      else if (k.unit === 'M$') el.textContent = `US$ ${fmtDec(k.value, k.value >= 1000 ? 0 : 1)} M`;
      else el.textContent = fmtInt(k.value);
    }
    if (de) de.textContent = k.delta || '';
  });

  setMeta('sec-meta-regalias', `US$ ${fmtDec(data.regalias.ultimo.valor, 1)} M (${data.regalias.ultimo.anio})`);
  setMeta('sec-meta-mineria', `US$ ${fmtInt(data.mineria.ultimo.valor)} M (${data.mineria.ultimo.anio})`);
  setMeta('sec-meta-litio', `${fmtInt(data.litio.ultimo.valor)} t (${data.litio.ultimo.anio})`);
  setMeta('sec-meta-agro', `${data.agro.ultimo.producto} (${data.agro.anio})`);

  renderSubareaCards('sectores-subareas', data.subareas, 'sectorial');

  const { main } = createOjsModule();
  defineResponsiveWidth(main, document.getElementById('sec-chart-regalias'), 260, 560);

  // 1. Hidrocarburos (c02020108)
  const regYears = data.regalias.puntos.map((d) => d.anio);
  defineChart(
    main,
    'regaliasChart',
    '#sec-chart-regalias',
    (width) => {
      const marginLeft = 52;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(regYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 260,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 28,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Millones de dólares', tickFormat: fmtCompactEs },
        x: { label: null, ticks: xTicks, tickFormat: 'd' },
        marks: [
          Plot.areaY(data.regalias.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.accentSoft,
          }),
          Plot.lineY(data.regalias.puntos, {
            x: 'anio',
            y: 'valor',
            stroke: PALETTE.accent,
            strokeWidth: 2,
            tip: { format: { x: 'd', y: (d) => `US$ ${fmtDec(d, 1)} M` } },
          }),
        ],
      });
    },
    ['width'],
  );

  // 2. Minería (c02080107)
  const minCats = ['Oro', 'Plata', 'Zinc', 'Estaño', 'Otros'];
  const minColors = [PALETTE.warn, PALETTE.cyan, PALETTE.accent, PALETTE.purple, PALETTE.inkSubtle];
  const minLegend = document.getElementById('sec-legend-mineria');
  if (minLegend) {
    minLegend.innerHTML = '';
    minLegend.appendChild(
      renderLegend(minCats.map((label, idx) => ({ label, color: minColors[idx] }))),
    );
  }
  const minYears = [...new Set(data.mineria.puntos.map((d) => d.anio))].sort((a, b) => a - b);
  defineChart(
    main,
    'mineriaChart',
    '#sec-chart-mineria',
    (width) => {
      const marginLeft = 52;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(minYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 260,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 28,
        style: PLOT_STYLE,
        y: { grid: true, nice: true, label: 'Millones de dólares', tickFormat: fmtCompactEs },
        x: {
          label: null,
          domain: [minYears[0] - 0.5, minYears[minYears.length - 1] + 0.5],
          ticks: xTicks,
          tickFormat: 'd',
        },
        color: {
          domain: minCats,
          range: minColors,
        },
        marks: [
          Plot.areaY(
            data.mineria.puntos,
            Plot.stackY({
              x: 'anio',
              y: 'valor',
              fill: 'categoria',
              fillOpacity: 0.9,
              order: minCats,
              tip: { format: { x: 'd', y: (d) => `US$ ${fmtDec(d, 1)} M` } },
            }),
          ),
        ],
      });
    },
    ['width'],
  );

  // 3. Evaporíticos (c02090101)
  const litioYears = data.litio.puntos.map((d) => d.anio);
  defineChart(
    main,
    'litioChart',
    '#sec-chart-litio',
    (width) => {
      const marginLeft = 52;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(litioYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 260,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 28,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Toneladas', tickFormat: fmtCompactEs },
        x: { label: null, ticks: xTicks, tickFormat: 'd' },
        marks: [
          Plot.barY(data.litio.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.green,
            tip: { format: { x: 'd', y: (d) => `${fmtDec(d, 1)} t` } },
          }),
        ],
      });
    },
    ['width'],
  );

  // 4. Agropecuario (c02040105)
  const agroMax = Math.ceil(Math.max(...data.agro.puntos.map((d) => d.valor)) / 2000) * 2000;
  defineChart(
    main,
    'agroChart',
    '#sec-chart-agro',
    (width) => {
      const marginLeft = width < 400 ? Math.min(126, Math.round(width * 0.4)) : 148;
      const marginRight = 22;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeNumericXTicks(0, agroMax, plotWidth, fmtCompactEs, {
        minGapPx: 14,
        maxTicks: 5,
      });
      return Plot.plot({
        width,
        height: 260,
        marginLeft,
        marginRight,
        marginBottom: 42,
        marginTop: 12,
        style: PLOT_STYLE,
        x: {
          grid: true,
          domain: [0, agroMax],
          ticks: xTicks,
          label: 'Miles de toneladas',
          tickFormat: fmtCompactEs,
          tickPadding: 6,
        },
        y: { label: null },
        marks: [
          Plot.barX(data.agro.puntos, {
            y: 'producto',
            x: 'valor',
            sort: { y: '-x' },
            fill: PALETTE.accent,
            tip: { format: { x: (d) => `${fmtDec(d, 1)} mil t` } },
          }),
        ],
      });
    },
    ['width'],
  );
}
