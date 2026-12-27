import {
  PALETTE,
  PLOT_STYLE,
  Plot,
  computeDateTicks,
  computeYearTicks,
  createOjsModule,
  defineChart,
  defineResponsiveWidth,
  fetchJson,
  fmtCompactEs,
  fmtDec,
  fmtInt,
  fmtPct,
  fmtYearMonthEs,
  renderLegend,
} from './runtime.js';

function populateKpis(kpis) {
  const mapIds = [
    'kpi-cuadros',
    'kpi-pib',
    'kpi-inflacion',
    'kpi-pobreza',
    'kpi-desocupacion',
    'kpi-salud',
  ];
  kpis.forEach((k, idx) => {
    const valEl = document.getElementById(mapIds[idx]);
    const deltaEl = document.getElementById(`${mapIds[idx]}-delta`);
    if (valEl) {
      if (k.unit === '%') valEl.textContent = fmtPct(k.value, 1);
      else valEl.textContent = fmtInt(k.value);
    }
    if (deltaEl) deltaEl.textContent = k.delta || '';
  });
}

function populateMeta(elId, text) {
  const el = document.getElementById(elId);
  if (el) el.textContent = text;
}

export async function mountResumen() {
  const data = await fetchJson('data/views/resumen.json');
  populateKpis(data.kpis);

  const s = data.series;
  populateMeta('meta-pib', `${fmtPct(s.pib.ultimo.valor, 2)} en ${s.pib.ultimo.anio}`);
  populateMeta('meta-inflacion', `${fmtPct(s.inflacion.ultimo.valor, 1)} en ${fmtYearMonthEs(s.inflacion.ultimo.fecha)}`);
  populateMeta('meta-fiscal', `${fmtInt(s.fiscal.ultimo.valor)} millones (${s.fiscal.ultimo.anio})`);
  populateMeta('meta-externo', `${fmtInt(s.externo.ultimo.valor)} millones (${s.externo.ultimo.anio})`);
  populateMeta('meta-pobreza', `${fmtPct(s.pobreza.ultimo.valor, 1)} en ${s.pobreza.ultimo.anio}`);
  populateMeta('meta-empleo', `${fmtPct(s.empleo.ultimo.valor, 1)} en ${s.empleo.ultimo.periodo}`);
  if (s.empleo.nota) populateMeta('note-empleo', s.empleo.nota);

  const { main } = createOjsModule();
  const refHost = document.getElementById('chart-pib');
  defineResponsiveWidth(main, refHost, 260, 560);

  const pibYears = s.pib.puntos.map((d) => d.anio);
  defineChart(
    main,
    'pibChart',
    '#chart-pib',
    (width) => {
      const marginLeft = 42;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const pibTicks = computeYearTicks(pibYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 250,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 14,
        style: PLOT_STYLE,
        y: { grid: true, label: '% anual', tickFormat: (d) => `${fmtInt(d)}%` },
        x: { label: null, ticks: pibTicks, tickFormat: 'd' },
        marks: [
          Plot.ruleY([0], { stroke: PALETTE.inkMuted, strokeWidth: 1 }),
          Plot.barY(s.pib.puntos, {
            x: 'anio',
            y: 'valor',
            fill: (d) => (d.valor >= 0 ? PALETTE.accent : PALETTE.danger),
            tip: { format: { x: 'd', y: (d) => `${fmtDec(d, 2)}%` } },
          }),
        ],
      });
    },
    ['width'],
  );

  const inflacionPts = s.inflacion.puntos.map((d) => ({
    ...d,
    date: new Date(d.anio, d.mes - 1, 1),
  }));
  const inflMinDate = inflacionPts[0]?.date;
  const inflMaxDate = inflacionPts[inflacionPts.length - 1]?.date;
  defineChart(
    main,
    'inflacionChart',
    '#chart-inflacion',
    (width) => {
      const marginLeft = 42;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const ticks = computeDateTicks(inflMinDate, inflMaxDate, plotWidth, { minSpacingPx: 62 });
      return Plot.plot({
        width,
        height: 250,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 14,
        style: PLOT_STYLE,
        y: { grid: true, label: '% 12 meses', tickFormat: (d) => `${fmtInt(d)}%` },
        x: { label: null, ticks, tickFormat: (d) => String(d.getFullYear()) },
        marks: [
          Plot.ruleY([0], { stroke: PALETTE.borderStrong }),
          Plot.areaY(inflacionPts, {
            x: 'date',
            y: 'valor',
            fill: PALETTE.dangerSoft,
          }),
          Plot.lineY(inflacionPts, {
            x: 'date',
            y: 'valor',
            stroke: PALETTE.danger,
            strokeWidth: 2,
            tip: {
              format: {
                x: (d) => fmtYearMonthEs(d.getFullYear(), d.getMonth() + 1),
                y: (d) => `${fmtDec(d, 2)}%`,
              },
            },
          }),
        ],
      });
    },
    ['width'],
  );

  const fiscalVals = s.fiscal.puntos.map((d) => d.valor);
  const fiscalYears = s.fiscal.puntos.map((d) => d.anio);
  const fiscalMin = Math.floor(Math.min(...fiscalVals, -50000) / 50000) * 50000;
  const fiscalMax = Math.max(...fiscalVals, 150000);
  const fiscalTicks = [];
  for (let t = fiscalMin; t <= fiscalMax; t += 50000) fiscalTicks.push(t);

  const fiscalLegend = document.getElementById('legend-fiscal');
  if (fiscalLegend) {
    fiscalLegend.innerHTML = '';
    fiscalLegend.appendChild(
      renderLegend([
        { label: 'Ingresos', color: PALETTE.accent },
        { label: 'Egresos', color: PALETTE.warn },
        { label: 'Saldo global', color: PALETTE.danger },
      ]),
    );
  }
  defineChart(
    main,
    'fiscalChart',
    '#chart-fiscal',
    (width) => {
      const marginLeft = 56;
      const marginRight = 20;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(fiscalYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 250,
        marginLeft,
        marginRight,
        marginBottom: 36,
        marginTop: 22,
        style: PLOT_STYLE,
        y: {
          grid: true,
          domain: [fiscalMin, Math.ceil(fiscalMax / 10000) * 10000],
          ticks: fiscalTicks,
          label: 'Millones de bolivianos',
          tickFormat: fmtCompactEs,
        },
        x: { label: null, ticks: xTicks, tickFormat: 'd', tickPadding: 6 },
        color: {
          domain: ['Ingresos', 'Egresos', 'Saldo global'],
          range: [PALETTE.accent, PALETTE.warn, PALETTE.danger],
        },
        marks: [
          Plot.ruleY([0], { stroke: PALETTE.inkMuted }),
          Plot.lineY(s.fiscal.puntos, {
            x: 'anio',
            y: 'valor',
            stroke: 'variable',
            strokeWidth: 2,
            tip: { format: { x: 'd', y: (d) => `${fmtInt(d)} M` } },
          }),
        ],
      });
    },
    ['width'],
  );

  const externoYears = s.externo.puntos.map((d) => d.anio);
  const externoMinY = Math.min(...externoYears);
  const externoMaxY = Math.max(...externoYears);
  const externoLegend = document.getElementById('legend-externo');
  if (externoLegend) {
    externoLegend.innerHTML = '';
    externoLegend.appendChild(
      renderLegend([
        { label: 'Tradicionales', color: PALETTE.accent },
        { label: 'No tradicionales', color: PALETTE.warn },
      ]),
    );
  }
  defineChart(
    main,
    'externoChart',
    '#chart-externo',
    (width) => {
      const marginLeft = 56;
      const marginRight = 20;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(externoYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 250,
        marginLeft,
        marginRight,
        marginBottom: 38,
        marginTop: 26,
        style: PLOT_STYLE,
        y: {
          grid: true,
          nice: true,
          label: 'Millones de dólares',
          tickFormat: fmtCompactEs,
        },
        x: {
          label: null,
          domain: [externoMinY - 0.5, externoMaxY + 0.5],
          ticks: xTicks,
          tickFormat: 'd',
          tickPadding: 6,
        },
        color: {
          domain: ['Tradicionales', 'No tradicionales'],
          range: [PALETTE.accent, PALETTE.warn],
        },
        marks: [
          Plot.areaY(
            s.externo.puntos,
            Plot.stackY({
              x: 'anio',
              y: 'valor',
              fill: 'categoria',
              fillOpacity: 0.9,
              tip: { format: { x: 'd', y: (d) => `${fmtInt(d)} M` } },
            }),
          ),
        ],
      });
    },
    ['width'],
  );

  const pobrezaYears = s.pobreza.puntos.map((d) => d.anio);
  const pobLegend = document.getElementById('legend-pobreza');
  if (pobLegend) {
    pobLegend.innerHTML = '';
    pobLegend.appendChild(
      renderLegend([
        { label: 'Moderada', color: PALETTE.warn },
        { label: 'Extrema', color: PALETTE.danger },
      ]),
    );
  }
  defineChart(
    main,
    'pobrezaChart',
    '#chart-pobreza',
    (width) => {
      const marginLeft = 42;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(pobrezaYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 250,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 14,
        style: PLOT_STYLE,
        y: { grid: true, domain: [0, 55], label: '% personas', tickFormat: (d) => `${fmtInt(d)}%` },
        x: { label: null, ticks: xTicks, tickFormat: 'd' },
        color: {
          domain: ['Moderada', 'Extrema'],
          range: [PALETTE.warn, PALETTE.danger],
        },
        marks: [
          Plot.lineY(s.pobreza.puntos, {
            x: 'anio',
            y: 'valor',
            stroke: 'indicador',
            strokeWidth: 2.2,
          }),
          Plot.dot(s.pobreza.puntos, {
            x: 'anio',
            y: 'valor',
            fill: 'indicador',
            r: 2.6,
            tip: { format: { x: 'd', y: (d) => `${fmtDec(d, 1)}%` } },
          }),
        ],
      });
    },
    ['width'],
  );

  const empleoPts = s.empleo.puntos.map((d) => ({
    ...d,
    date: new Date(d.anio, (d.trimestre - 1) * 3, 1),
  }));
  const empMinDate = empleoPts[0]?.date;
  const empMaxDate = empleoPts[empleoPts.length - 1]?.date;
  defineChart(
    main,
    'empleoChart',
    '#chart-empleo',
    (width) => {
      const marginLeft = 42;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const ticks = computeDateTicks(empMinDate, empMaxDate, plotWidth, { minSpacingPx: 62 });
      return Plot.plot({
        width,
        height: 250,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 14,
        style: PLOT_STYLE,
        y: { grid: true, label: '% desocupación', tickFormat: (d) => `${fmtInt(d)}%` },
        x: { label: null, ticks, tickFormat: (d) => String(d.getFullYear()) },
        marks: [
          Plot.areaY(empleoPts, {
            x: 'date',
            y: 'valor',
            fill: PALETTE.accentSoft,
          }),
          Plot.lineY(empleoPts, {
            x: 'date',
            y: 'valor',
            stroke: PALETTE.accent,
            strokeWidth: 2,
          }),
          Plot.dot(empleoPts, {
            x: 'date',
            y: 'valor',
            fill: PALETTE.accent,
            r: 2,
            tip: { format: { y: (d) => `${fmtDec(d, 1)}%` } },
          }),
        ],
      });
    },
    ['width'],
  );
}
