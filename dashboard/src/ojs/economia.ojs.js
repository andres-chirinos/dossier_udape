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
  fmtPct,
  renderLegend,
  renderSubareaCards,
} from './runtime.js';

function shortActividadLabel(label) {
  const s = String(label || '');
  const map = {
    'Transporte y almacenamiento': 'Transporte y almac.',
    'Otros servicios y cultura': 'Servicios y cultura',
    'Industria manufacturera': 'Manufactura',
    'Salud y asistencia social': 'Salud y asistencia',
    'Administración pública': 'Admin. pública',
    'Agricultura y ganadería': 'Agricultura y gan.',
    'Inmobiliarias y alquiler': 'Inmobiliarias',
    'Alojamiento y comidas': 'Alojamiento y comidas',
    'Actividad extractiva': 'Extractiva',
    'Electricidad y agua': 'Electricidad y agua',
    'Finanzas y seguros': 'Finanzas y seguros',
  };
  return map[s] || (s.length > 22 ? `${s.slice(0, 21)}…` : s);
}

function setMeta(id, text) {
  const el = document.getElementById(id);
  if (el && text) el.textContent = text;
}

export async function mountEconomia() {
  const data = await fetchJson('data/views/economia.json');
  const kpiIds = ['kpi-eco-cuadros', 'kpi-eco-pib', 'kpi-eco-deuda', 'kpi-eco-tributos'];
  data.kpis.forEach((k, i) => {
    const el = document.getElementById(kpiIds[i]);
    const de = document.getElementById(`${kpiIds[i]}-delta`);
    if (el) {
      if (k.unit === '%') el.textContent = fmtPct(k.value, 1);
      else if (k.unit === 'M$') el.textContent = `US$ ${fmtInt(k.value)} M`;
      else if (k.unit === 'MBs') el.textContent = `Bs ${fmtInt(k.value)} M`;
      else el.textContent = fmtInt(k.value);
    }
    if (de) de.textContent = k.delta || '';
  });

  setMeta('eco-meta-actividades', `${fmtPct(data.actividades.ultimo.valor, 1)} (${data.actividades.anio})`);
  setMeta(
    'eco-meta-deuda',
    `Ext. US$ ${fmtInt(data.deuda.ultimo.valor)} M · Int. US$ ${fmtInt(data.deuda.ultimo.interna)} M (${data.deuda.ultimo.anio})`,
  );
  setMeta('eco-meta-tributos', `Bs ${fmtInt(data.tributos.ultimo.valor)} M (${data.tributos.ultimo.anio})`);
  setMeta(
    'eco-meta-finanzas',
    `Cartera Bs ${fmtInt(data.finanzas.ultimo.cartera)} M (${data.finanzas.ultimo.anio})`,
  );
  if (data.deuda.nota) setMeta('eco-note-deuda', data.deuda.nota);
  if (data.tributos.nota) setMeta('eco-note-tributos', data.tributos.nota);

  renderSubareaCards('economia-subareas', data.subareas, 'macroeconomico');

  const { main } = createOjsModule();
  defineResponsiveWidth(main, document.getElementById('eco-chart-actividades'), 260, 560);

  // 1. Actividades (c01010130)
  const actVals = data.actividades.filas.map((f) => f.valor);
  const actMin = Math.floor(Math.min(...actVals, -15) / 5) * 5;
  const actMax = Math.ceil(Math.max(...actVals, 8) / 2) * 2;
  defineChart(
    main,
    'actividadesChart',
    '#eco-chart-actividades',
    (width) => {
      const marginLeft = width < 400 ? Math.min(144, Math.round(width * 0.43)) : 168;
      const marginRight = 22;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeNumericXTicks(actMin, actMax, plotWidth, (d) => `${fmtInt(d)}%`, {
        minGapPx: 14,
        maxTicks: 6,
        includeZero: true,
      });
      return Plot.plot({
        width,
        height: 360,
        marginLeft,
        marginRight,
        marginBottom: 42,
        marginTop: 10,
        style: PLOT_STYLE,
        x: {
          grid: true,
          domain: [actMin, actMax],
          ticks: xTicks,
          label: '% anual (base 2017)',
          tickFormat: (d) => `${fmtInt(d)}%`,
          tickPadding: 6,
        },
        y: { label: null, tickFormat: shortActividadLabel },
        marks: [
          Plot.ruleX([0], { stroke: PALETTE.inkMuted }),
          Plot.barX(data.actividades.filas, {
            y: 'rama',
            x: 'valor',
            sort: { y: '-x' },
            fill: (d) => (d.valor >= 0 ? PALETTE.accent : PALETTE.danger),
            channels: { Actividad: 'detalle' },
            tip: { format: { y: false, Actividad: true, x: (d) => `${fmtDec(d, 2)}%` } },
          }),
        ],
      });
    },
    ['width'],
  );

  // 2. Deuda (c01020401 externa stacked bars + c01030901 interna TGN line, both M USD)
  const deudaCats = ['Multilateral', 'Bilateral', 'Títulos y otros'];
  const deudaColors = [PALETTE.accent, PALETTE.cyan, PALETTE.warn];
  const deudaLegend = document.getElementById('eco-legend-deuda');
  if (deudaLegend) {
    deudaLegend.innerHTML = '';
    deudaLegend.appendChild(
      renderLegend([
        { label: 'Multilateral', color: PALETTE.accent },
        { label: 'Bilateral', color: PALETTE.cyan },
        { label: 'Títulos y otros', color: PALETTE.warn },
        { label: 'Interna (TGN)', color: PALETTE.danger },
      ]),
    );
  }
  // Pre-stack external debt into y1/y2 rects so Plot.rectY shares a pure linear X scale with lineY/dot
  const deudaByYear = new Map();
  for (const p of data.deuda.puntos) {
    if (!deudaByYear.has(p.anio)) deudaByYear.set(p.anio, {});
    deudaByYear.get(p.anio)[p.categoria] = p.valor;
  }
  const deudaRects = [];
  for (const [anio, cats] of [...deudaByYear.entries()].sort((a, b) => a[0] - b[0])) {
    let acc = 0;
    for (const categoria of deudaCats) {
      const val = Number(cats[categoria] || 0);
      if (val > 0) {
        deudaRects.push({
          anio,
          x1: anio - 0.38,
          x2: anio + 0.38,
          y1: acc,
          y2: acc + val,
          categoria,
          valor: val,
        });
        acc += val;
      }
    }
  }
  const deudaYears = [
    ...new Set([
      ...data.deuda.puntos.map((d) => d.anio),
      ...data.deuda.interna.map((d) => d.anio),
    ]),
  ].sort((a, b) => a - b);
  const deudaMinY = deudaYears[0];
  const deudaMaxY = deudaYears[deudaYears.length - 1];
  const deudaMaxVal = Math.max(
    ...data.deuda.totales.map((d) => d.valor),
    ...data.deuda.interna.map((d) => d.valor),
  );
  defineChart(
    main,
    'deudaChart',
    '#eco-chart-deuda',
    (width) => {
      const marginLeft = 52;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(deudaYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 360,
        marginLeft,
        marginRight,
        marginBottom: 38,
        marginTop: 28,
        style: PLOT_STYLE,
        y: {
          grid: true,
          domain: [0, Math.ceil(deudaMaxVal / 5000) * 5000],
          label: 'Millones de dólares',
          tickFormat: fmtCompactEs,
        },
        x: {
          label: null,
          domain: [deudaMinY - 0.6, deudaMaxY + 0.6],
          ticks: xTicks,
          tickFormat: 'd',
          tickPadding: 6,
        },
        color: {
          domain: deudaCats,
          range: deudaColors,
        },
        marks: [
          Plot.rectY(deudaRects, {
            x1: 'x1',
            x2: 'x2',
            y1: 'y1',
            y2: 'y2',
            fill: 'categoria',
            fillOpacity: 0.85,
            channels: { Año: 'anio', Valor: 'valor' },
            tip: {
              format: {
                x1: false,
                x2: false,
                y1: false,
                y2: false,
                Año: 'd',
                Valor: (d) => `US$ ${fmtDec(d, 1)} M`,
              },
            },
          }),
          Plot.lineY(data.deuda.interna, {
            x: 'anio',
            y: 'valor',
            stroke: PALETTE.danger,
            strokeWidth: 2.4,
          }),
          Plot.dot(data.deuda.interna, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.danger,
            r: 2.2,
            channels: { Serie: () => 'Interna (TGN)' },
            tip: { format: { x: 'd', Serie: true, y: (d) => `US$ ${fmtDec(d, 1)} M` } },
          }),
        ],
      });
    },
    ['width'],
  );

  // 3. Tributos (c01030401)
  const tribCats = ['IVA', 'IUE', 'IT', 'IDH e IEHD', 'Otros'];
  const tribColors = [PALETTE.accent, PALETTE.green, PALETTE.warn, PALETTE.danger, PALETTE.inkSubtle];
  const tribLegend = document.getElementById('eco-legend-tributos');
  if (tribLegend) {
    tribLegend.innerHTML = '';
    tribLegend.appendChild(
      renderLegend(tribCats.map((label, idx) => ({ label, color: tribColors[idx] }))),
    );
  }
  const tribYears = [...new Set(data.tributos.puntos.map((d) => d.anio))].sort((a, b) => a - b);
  defineChart(
    main,
    'tributosChart',
    '#eco-chart-tributos',
    (width) => {
      const marginLeft = 52;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(tribYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 260,
        marginLeft,
        marginRight,
        marginBottom: 36,
        marginTop: 28,
        style: PLOT_STYLE,
        y: {
          grid: true,
          nice: true,
          label: 'Millones de bolivianos',
          tickFormat: fmtCompactEs,
        },
        x: {
          label: null,
          domain: [tribYears[0] - 0.5, tribYears[tribYears.length - 1] + 0.5],
          ticks: xTicks,
          tickFormat: 'd',
          tickPadding: 6,
        },
        color: {
          domain: tribCats,
          range: tribColors,
        },
        marks: [
          Plot.areaY(
            data.tributos.puntos,
            Plot.stackY({
              x: 'anio',
              y: 'valor',
              fill: 'categoria',
              fillOpacity: 0.9,
              order: tribCats,
              tip: { format: { x: 'd', y: (d) => `Bs ${fmtDec(d, 1)} M` } },
            }),
          ),
        ],
      });
    },
    ['width'],
  );

  // 4. Finanzas (c01060101 Cartera vs c01060102 Depósitos)
  const finLegend = document.getElementById('eco-legend-finanzas');
  if (finLegend) {
    finLegend.innerHTML = '';
    finLegend.appendChild(
      renderLegend([
        { label: 'Cartera', color: PALETTE.accent },
        { label: 'Depósitos', color: PALETTE.green },
      ]),
    );
  }
  const finYears = [...new Set(data.finanzas.puntos.map((d) => d.anio))].sort((a, b) => a - b);
  defineChart(
    main,
    'finanzasChart',
    '#eco-chart-finanzas',
    (width) => {
      const marginLeft = 56;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(finYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 260,
        marginLeft,
        marginRight,
        marginBottom: 36,
        marginTop: 28,
        style: PLOT_STYLE,
        y: {
          grid: true,
          domain: [0, Math.ceil(Math.max(...data.finanzas.puntos.map((p) => p.valor)) / 50000) * 50000],
          label: 'Millones de bolivianos',
          tickFormat: fmtCompactEs,
        },
        x: {
          label: null,
          ticks: xTicks,
          tickFormat: 'd',
          tickPadding: 6,
        },
        color: {
          domain: ['Cartera', 'Depósitos'],
          range: [PALETTE.accent, PALETTE.green],
        },
        marks: [
          Plot.lineY(data.finanzas.puntos, {
            x: 'anio',
            y: 'valor',
            stroke: 'categoria',
            strokeWidth: 2.3,
          }),
          Plot.dot(data.finanzas.puntos, {
            x: 'anio',
            y: 'valor',
            fill: 'categoria',
            r: 2.6,
            tip: { format: { x: 'd', y: (d) => `Bs ${fmtDec(d, 1)} M` } },
          }),
        ],
      });
    },
    ['width'],
  );
}
