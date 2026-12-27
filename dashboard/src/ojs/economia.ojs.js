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
      else if (k.unit === 'M$') el.textContent = `${fmtInt(k.value)} M`;
      else el.textContent = fmtInt(k.value);
    }
    if (de) de.textContent = k.delta || '';
  });

  renderSubareaCards('economia-subareas', data.subareas, 'macroeconomico');

  const { main } = createOjsModule();
  defineResponsiveWidth(main, document.getElementById('eco-chart-ramas'), 280, 540);

  defineChart(
    main,
    'ramasChart',
    '#eco-chart-ramas',
    (width) =>
      Plot.plot({
        width,
        height: 290,
        marginLeft: Math.min(200, Math.round(width * 0.44)),
        marginRight: 36,
        style: PLOT_STYLE,
        x: { grid: true, label: '% anual', tickFormat: (d) => `${d}%` },
        y: { label: null },
        marks: [
          Plot.ruleX([0], { stroke: PALETTE.inkMuted }),
          Plot.barX(data.pibRamas.filas, {
            y: 'rama',
            x: 'valor',
            sort: { y: '-x' },
            fill: (d) => (d.valor >= 0 ? PALETTE.accent : PALETTE.danger),
            tip: { format: { x: (d) => `${fmtDec(d, 2)}%` } },
          }),
        ],
      }),
    ['width'],
  );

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
        height: 290,
        marginLeft: 56,
        marginBottom: 32,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Millones de bolivianos', tickFormat: (d) => `${Math.round(d / 1000)}k` },
        x: { label: null, tickFormat: 'd' },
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
            tip: { format: { y: (d) => `${fmtDec(d, 2)}%` } },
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
        { label: 'No tradicionales', color: PALETTE.green },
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
        marginLeft: 52,
        marginBottom: 32,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Millones de dólares', tickFormat: (d) => `${Math.round(d / 1000)}k` },
        x: { label: null, tickFormat: 'd' },
        color: {
          domain: ['Tradicionales', 'No tradicionales'],
          range: [PALETTE.accent, PALETTE.green],
        },
        marks: [
          Plot.areaY(
            data.externo.puntos,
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
}
