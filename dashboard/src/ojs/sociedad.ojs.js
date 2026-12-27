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

export async function mountSociedad() {
  const data = await fetchJson('data/views/sociedad.json');
  const kpiIds = ['kpi-soc-cuadros', 'kpi-soc-pobreza', 'kpi-soc-gini', 'kpi-soc-matricula'];
  data.kpis.forEach((k, i) => {
    const el = document.getElementById(kpiIds[i]);
    const de = document.getElementById(`${kpiIds[i]}-delta`);
    if (el) {
      if (k.unit === '%') el.textContent = fmtPct(k.value, 1);
      else if (k.unit === 'dec') el.textContent = fmtDec(k.value, 3);
      else el.textContent = fmtInt(k.value);
    }
    if (de) de.textContent = k.delta || '';
  });

  renderSubareaCards('sociedad-subareas', data.subareas, 'social');

  const { main } = createOjsModule();
  defineResponsiveWidth(main, document.getElementById('soc-chart-pobreza'), 280, 540);

  const pobLegend = document.getElementById('soc-legend-pobreza');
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
    'socPobreza',
    '#soc-chart-pobreza',
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: 42,
        marginBottom: 32,
        style: PLOT_STYLE,
        y: { grid: true, domain: [0, 55], label: '% personas', tickFormat: (d) => `${d}%` },
        x: { label: null, tickFormat: 'd' },
        color: {
          domain: ['Moderada', 'Extrema'],
          range: [PALETTE.warn, PALETTE.danger],
        },
        marks: [
          Plot.lineY(data.pobreza.puntos, {
            x: 'anio',
            y: 'valor',
            stroke: 'indicador',
            strokeWidth: 2.2,
          }),
          Plot.dot(data.pobreza.puntos, {
            x: 'anio',
            y: 'valor',
            fill: 'indicador',
            r: 2.5,
            tip: { format: { x: 'd', y: (d) => `${fmtDec(d, 1)}%` } },
          }),
        ],
      }),
    ['width'],
  );

  defineChart(
    main,
    'socGini',
    '#soc-chart-gini',
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: 46,
        marginBottom: 32,
        style: PLOT_STYLE,
        y: { grid: true, domain: [0.35, 0.65], label: 'Índice de Gini' },
        x: { label: null, tickFormat: 'd' },
        marks: [
          Plot.lineY(data.gini.puntos, {
            x: 'anio',
            y: 'valor',
            stroke: PALETTE.purple,
            strokeWidth: 2.2,
          }),
          Plot.dot(data.gini.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.purple,
            r: 2.6,
            tip: { format: { x: 'd', y: (d) => fmtDec(d, 3) } },
          }),
        ],
      }),
    ['width'],
  );

  defineChart(
    main,
    'socSalud',
    '#soc-chart-salud',
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: 44,
        marginBottom: 32,
        style: PLOT_STYLE,
        y: { grid: true, domain: [0, 100], label: '% cobertura', tickFormat: (d) => `${d}%` },
        x: { label: null, tickFormat: 'd' },
        marks: [
          Plot.areaY(data.salud.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.accentSoft,
          }),
          Plot.lineY(data.salud.puntos, {
            x: 'anio',
            y: 'valor',
            stroke: PALETTE.accent,
            strokeWidth: 2,
            tip: { format: { x: 'd', y: (d) => `${fmtDec(d, 1)}%` } },
          }),
        ],
      }),
    ['width'],
  );

  defineChart(
    main,
    'socMatricula',
    '#soc-chart-matricula',
    (width) => {
      const yrs = data.matricula.puntos.map((d) => d.anio);
      const ticks = yrs.filter((y, i) => y % 5 === 0 || i === yrs.length - 1);
      return Plot.plot({
        width,
        height: 250,
        marginLeft: 56,
        marginBottom: 32,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Estudiantes', tickFormat: (d) => `${(d / 1e6).toFixed(1)}M` },
        x: { label: null, ticks, tickFormat: 'd' },
        marks: [
          Plot.barY(data.matricula.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.green,
            tip: { format: { x: 'd', y: (d) => fmtInt(d) } },
          }),
        ],
      });
    },
    ['width'],
  );
}
