import {
  PALETTE,
  PLOT_STYLE,
  Plot,
  createOjsModule,
  defineChart,
  defineResponsiveWidth,
  fetchJson,
  fmtDec,
  fmtInt,
  fmtPct,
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

  const { s } = { s: data.series };
  populateMeta('meta-pib', `${fmtPct(s.pib.ultimo.valor, 2)} en ${s.pib.ultimo.anio}`);
  populateMeta('meta-inflacion', `${fmtPct(s.inflacion.ultimo.valor, 1)} en ${s.inflacion.ultimo.fecha}`);
  populateMeta('meta-fiscal', `${fmtInt(s.fiscal.ultimo.valor)} millones (${s.fiscal.ultimo.anio})`);
  populateMeta('meta-externo', `${fmtInt(s.externo.ultimo.valor)} millones (${s.externo.ultimo.anio})`);
  populateMeta('meta-pobreza', `${fmtPct(s.pobreza.ultimo.valor, 1)} en ${s.pobreza.ultimo.anio}`);
  populateMeta('meta-empleo', `${fmtPct(s.empleo.ultimo.valor, 1)} en ${s.empleo.ultimo.periodo}`);

  const { main } = createOjsModule();
  const refHost = document.getElementById('chart-pib');
  defineResponsiveWidth(main, refHost, 280, 540);

  const pibYears = s.pib.puntos.map((d) => d.anio);
  const pibTicks = pibYears.filter((y, i) => y % 5 === 0 || i === pibYears.length - 1);

  defineChart(
    main,
    'pibChart',
    '#chart-pib',
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: 42,
        marginBottom: 32,
        marginTop: 14,
        style: PLOT_STYLE,
        y: { grid: true, label: '% anual', tickFormat: (d) => `${d}%` },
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
      }),
    ['width'],
  );

  defineChart(
    main,
    'inflacionChart',
    '#chart-inflacion',
    (width) => {
      const pts = s.inflacion.puntos.map((d) => ({
        ...d,
        date: new Date(d.anio, d.mes - 1, 1),
      }));
      return Plot.plot({
        width,
        height: 250,
        marginLeft: 42,
        marginBottom: 32,
        marginTop: 14,
        style: PLOT_STYLE,
        y: { grid: true, label: '% 12 meses', tickFormat: (d) => `${d}%` },
        x: { label: null },
        marks: [
          Plot.ruleY([0], { stroke: PALETTE.borderStrong }),
          Plot.areaY(pts, {
            x: 'date',
            y: 'valor',
            fill: PALETTE.dangerSoft,
          }),
          Plot.lineY(pts, {
            x: 'date',
            y: 'valor',
            stroke: PALETTE.danger,
            strokeWidth: 2,
            tip: { format: { y: (d) => `${fmtDec(d, 2)}%` } },
          }),
        ],
      });
    },
    ['width'],
  );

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
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: 56,
        marginBottom: 32,
        marginTop: 14,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Millones de bolivianos', tickFormat: (d) => `${Math.round(d / 1000)}k` },
        x: { label: null, tickFormat: 'd' },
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
      }),
    ['width'],
  );

  const externoLegend = document.getElementById('legend-externo');
  if (externoLegend) {
    externoLegend.innerHTML = '';
    externoLegend.appendChild(
      renderLegend([
        { label: 'Tradicionales', color: PALETTE.accent },
        { label: 'No tradicionales', color: PALETTE.green },
      ]),
    );
  }
  defineChart(
    main,
    'externoChart',
    '#chart-externo',
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: 52,
        marginBottom: 32,
        marginTop: 14,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Millones de dólares', tickFormat: (d) => `${Math.round(d / 1000)}k` },
        x: { label: null, tickFormat: 'd' },
        color: {
          domain: ['Tradicionales', 'No tradicionales'],
          range: [PALETTE.accent, PALETTE.green],
        },
        marks: [
          Plot.areaY(
            s.externo.puntos,
            Plot.stackY({
              x: 'anio',
              y: 'valor',
              fill: 'categoria',
              fillOpacity: 0.85,
              tip: { format: { x: 'd', y: (d) => `${fmtInt(d)} M` } },
            }),
          ),
        ],
      }),
    ['width'],
  );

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
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: 42,
        marginBottom: 32,
        marginTop: 14,
        style: PLOT_STYLE,
        y: { grid: true, domain: [0, 55], label: '% personas', tickFormat: (d) => `${d}%` },
        x: { label: null, tickFormat: 'd' },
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
      }),
    ['width'],
  );

  defineChart(
    main,
    'empleoChart',
    '#chart-empleo',
    (width) => {
      const pts = s.empleo.puntos.map((d) => ({
        ...d,
        date: new Date(d.anio, (d.trimestre - 1) * 3, 1),
      }));
      return Plot.plot({
        width,
        height: 250,
        marginLeft: 42,
        marginBottom: 32,
        marginTop: 14,
        style: PLOT_STYLE,
        y: { grid: true, label: '% desocupación', tickFormat: (d) => `${d}%` },
        x: { label: null },
        marks: [
          Plot.areaY(pts, {
            x: 'date',
            y: 'valor',
            fill: PALETTE.accentSoft,
          }),
          Plot.lineY(pts, {
            x: 'date',
            y: 'valor',
            stroke: PALETTE.accent,
            strokeWidth: 2,
          }),
          Plot.dot(pts, {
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
