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
  fmtYearMonthEs,
  getBaseUrl,
  renderLegend,
} from './runtime.js';

function renderSubareaCards(containerId, subareas, areaKey) {
  const host = document.getElementById(containerId);
  if (!host) return;
  const base = getBaseUrl();
  host.innerHTML = '';

  for (const sub of subareas) {
    const card = document.createElement('article');
    card.className = 'card';

    const header = document.createElement('div');
    header.className = 'card-header';
    const heading = document.createElement('div');
    heading.className = 'card-heading';
    const h3 = document.createElement('h3');
    h3.className = 'card-title';
    h3.textContent = sub.nombre;
    const desc = document.createElement('p');
    desc.className = 'card-desc';
    desc.textContent = `${fmtInt(sub.cuadros)} cuadros · ${sub.periodo}`;
    heading.append(h3, desc);

    const linkAll = document.createElement('a');
    linkAll.className = 'btn';
    linkAll.href = `${base}datos/?area=${encodeURIComponent(areaKey)}&subarea=${encodeURIComponent(sub.clave)}`;
    linkAll.textContent = 'Explorar';
    header.append(heading, linkAll);
    card.appendChild(header);

    const ul = document.createElement('ul');
    ul.className = 'series-link-list';
    for (const item of sub.destacados) {
      const li = document.createElement('li');
      li.className = 'series-link-item';
      const a = document.createElement('a');
      a.className = 'series-link-title';
      a.href = `${base}datos/?cuadro=${encodeURIComponent(item.slug)}`;
      a.textContent = item.titulo;
      const meta = document.createElement('span');
      meta.className = 'series-link-meta';
      meta.textContent = `${item.periodo} · ${item.territorio}`;
      li.append(a, meta);
      ul.appendChild(li);
    }
    card.appendChild(ul);
    host.appendChild(card);
  }
}

export async function mountEconomia() {
  const data = await fetchJson('data/views/economia.json');
  const kpiIds = ['kpi-eco-cuadros', 'kpi-eco-pib', 'kpi-eco-inflacion', 'kpi-eco-exp'];
  data.kpis.forEach((k, i) => {
    const el = document.getElementById(kpiIds[i]);
    const de = document.getElementById(`${kpiIds[i]}-delta`);
    if (el) {
      if (k.unit === '%') el.textContent = fmtPct(k.value, 1);
      else if (k.unit === 'M$') el.textContent = `US$ ${fmtInt(k.value)} M`;
      else el.textContent = fmtInt(k.value);
    }
    if (de) de.textContent = k.delta || '';
  });

  renderSubareaCards('economia-subareas', data.subareas, 'macroeconomico');

  const { main } = createOjsModule();
  defineResponsiveWidth(main, document.getElementById('eco-chart-ramas'), 280, 540);

  function shortRamaLabel(rama) {
    const s = String(rama || '');
    const rules = [
      [/servicios comunales/i, 'Servicios comunales y pers.'],
      [/establecimientos financieros/i, 'Financieros e inmobiliarios'],
      [/transporte,\s*almacenamiento/i, 'Transporte y comunic.'],
      [/agricultura,\s*silvicultura/i, 'Agricultura y pesca'],
      [/extracci[oó]n de minas/i, 'Minas y canteras'],
      [/industrias manufactureras/i, 'Manufactura'],
      [/electricidad,\s*gas/i, 'Electricidad, gas y agua'],
      [/restaurantes y hoteles/i, 'Restaurantes y hoteles'],
    ];
    for (const [re, label] of rules) {
      if (re.test(s)) return label;
    }
    return s.length > 28 ? `${s.slice(0, 27)}…` : s;
  }

  defineChart(
    main,
    'ramasChart',
    '#eco-chart-ramas',
    (width) =>
      Plot.plot({
        width,
        height: 360,
        marginLeft: Math.min(188, Math.round(width * 0.42)),
        marginRight: 36,
        marginBottom: 44,
        style: PLOT_STYLE,
        x: { grid: true, label: '% anual', ticks: [-3, -2, -1, 0, 1, 2, 3, 4, 5], tickFormat: (d) => `${d}%`, tickPadding: 6 },
        y: { label: null, tickFormat: shortRamaLabel },
        marks: [
          Plot.ruleX([0], { stroke: PALETTE.inkMuted }),
          Plot.barX(data.pibRamas.filas, {
            y: 'rama',
            x: 'valor',
            sort: { y: '-x' },
            fill: (d) => (d.valor >= 0 ? PALETTE.accent : PALETTE.danger),
            channels: { Actividad: 'rama' },
            tip: { format: { y: false, Actividad: true, x: (d) => `${fmtDec(d, 2)}%` } },
          }),
        ],
      }),
    ['width'],
  );

  const fiscalVals = data.fiscal.puntos.map((d) => d.valor);
  const fiscalMin = Math.floor(Math.min(...fiscalVals, -50000) / 50000) * 50000;
  const fiscalMax = Math.max(...fiscalVals, 150000);
  const fiscalTicks = [];
  for (let t = fiscalMin; t <= fiscalMax; t += 50000) fiscalTicks.push(t);

  const fLegend = document.getElementById('eco-legend-fiscal');
  if (fLegend) {
    fLegend.innerHTML = '';
    fLegend.appendChild(
      renderLegend([
        { label: 'Ingresos', color: PALETTE.accent },
        { label: 'Egresos', color: PALETTE.warn },
        { label: 'Saldo global', color: PALETTE.danger },
      ]),
    );
  }
  defineChart(
    main,
    'ecoFiscal',
    '#eco-chart-fiscal',
    (width) =>
      Plot.plot({
        width,
        height: 360,
        marginLeft: 56,
        marginBottom: 36,
        marginTop: 22,
        style: PLOT_STYLE,
        y: {
          grid: true,
          domain: [fiscalMin, Math.ceil(fiscalMax / 10000) * 10000],
          ticks: fiscalTicks,
          label: 'Millones de bolivianos',
          tickFormat: (d) => (d === 0 ? '0' : `${Math.round(d / 1000)}k`),
        },
        x: { label: null, tickFormat: 'd', tickPadding: 6 },
        color: {
          domain: ['Ingresos', 'Egresos', 'Saldo global'],
          range: [PALETTE.accent, PALETTE.warn, PALETTE.danger],
        },
        marks: [
          Plot.ruleY([0], { stroke: PALETTE.inkMuted }),
          Plot.lineY(data.fiscal.puntos, {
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

  defineChart(
    main,
    'ecoInflacion',
    '#eco-chart-inflacion',
    (width) => {
      const pts = data.inflacion.puntos.map((d) => ({
        ...d,
        date: new Date(d.anio, d.mes - 1, 1),
      }));
      return Plot.plot({
        width,
        height: 250,
        marginLeft: 42,
        marginBottom: 32,
        marginTop: 20,
        style: PLOT_STYLE,
        y: { grid: true, label: '% 12 meses', tickFormat: (d) => `${d}%` },
        x: { label: null },
        marks: [
          Plot.areaY(pts, { x: 'date', y: 'valor', fill: PALETTE.dangerSoft }),
          Plot.lineY(pts, {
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

  const eLegend = document.getElementById('eco-legend-externo');
  if (eLegend) {
    eLegend.innerHTML = '';
    eLegend.appendChild(
      renderLegend([
        { label: 'Tradicionales', color: PALETTE.accent },
        { label: 'No tradicionales', color: PALETTE.warn },
      ]),
    );
  }
  defineChart(
    main,
    'ecoExterno',
    '#eco-chart-externo',
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: 56,
        marginBottom: 38,
        marginTop: 26,
        style: PLOT_STYLE,
        y: {
          grid: true,
          nice: true,
          label: 'Millones de dólares',
          tickFormat: (d) => (d === 0 ? '0' : `${Math.round(d / 1000)}k`),
        },
        x: {
          label: null,
          domain: [1978.5, 2025.5],
          ticks: [1980, 1990, 2000, 2010, 2020, 2025],
          tickFormat: 'd',
          tickPadding: 6,
        },
        color: {
          domain: ['Tradicionales', 'No tradicionales'],
          range: [PALETTE.accent, PALETTE.warn],
        },
        marks: [
          Plot.areaY(
            data.externo.puntos,
            Plot.stackY({
              x: 'anio',
              y: 'valor',
              fill: 'categoria',
              fillOpacity: 0.9,
              tip: { format: { x: 'd', y: (d) => `${fmtInt(d)} M` } },
            }),
          ),
        ],
      }),
    ['width'],
  );
}
