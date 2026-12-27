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
  getBaseUrl,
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

export async function mountSectores() {
  const data = await fetchJson('data/views/sectores.json');
  const kpiIds = ['kpi-sec-cuadros', 'kpi-sec-litio', 'kpi-sec-regalias', 'kpi-sec-turismo'];
  data.kpis.forEach((k, i) => {
    const el = document.getElementById(kpiIds[i]);
    const de = document.getElementById(`${kpiIds[i]}-delta`);
    if (el) {
      if (k.unit === 't') el.textContent = `${fmtInt(k.value)} t`;
      else if (k.unit === 'M$') el.textContent = `US$ ${fmtDec(k.value, 1)} M`;
      else el.textContent = fmtInt(k.value);
    }
    if (de) de.textContent = k.delta || '';
  });

  renderSubareaCards('sectores-subareas', data.subareas, 'sectorial');

  const { main } = createOjsModule();
  defineResponsiveWidth(main, document.getElementById('sec-chart-regalias'), 280, 540);

  defineChart(
    main,
    'regaliasChart',
    '#sec-chart-regalias',
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: 52,
        marginBottom: 32,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Millones de dólares' },
        x: { label: null, tickFormat: 'd' },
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
      }),
    ['width'],
  );

  defineChart(
    main,
    'litioChart',
    '#sec-chart-litio',
    (width) => {
      const yrs = data.litio.puntos.map((d) => d.anio);
      const ticks = yrs.filter((y, i) => i % 2 === 0 || i === yrs.length - 1);
      return Plot.plot({
        width,
        height: 250,
        marginLeft: 52,
        marginBottom: 32,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Toneladas' },
        x: { label: null, ticks, tickFormat: 'd' },
        marks: [
          Plot.barY(data.litio.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.green,
            tip: { format: { x: 'd', y: (d) => `${fmtInt(d)} t` } },
          }),
        ],
      });
    },
    ['width'],
  );

  defineChart(
    main,
    'invofimChart',
    '#sec-chart-invofim',
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: 48,
        marginBottom: 32,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Base 2017 = 100' },
        x: { label: null, tickFormat: 'd' },
        marks: [
          Plot.ruleY([100], { stroke: PALETTE.borderStrong, strokeDasharray: '4 3' }),
          Plot.lineY(data.invofim.puntos, {
            x: 'anio',
            y: 'valor',
            stroke: PALETTE.warn,
            strokeWidth: 2.2,
          }),
          Plot.dot(data.invofim.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.warn,
            r: 2.8,
            tip: { format: { x: 'd', y: (d) => fmtDec(d, 1) } },
          }),
        ],
      }),
    ['width'],
  );

  defineChart(
    main,
    'agroChart',
    '#sec-chart-agro',
    (width) =>
      Plot.plot({
        width,
        height: 250,
        marginLeft: Math.min(185, Math.round(width * 0.42)),
        marginRight: 32,
        marginBottom: 44,
        style: PLOT_STYLE,
        x: { grid: true, label: 'Miles de toneladas', ticks: 4, tickPadding: 6 },
        y: { label: null },
        marks: [
          Plot.barX(data.agro.puntos, {
            y: 'producto',
            x: 'valor',
            sort: { y: '-x' },
            fill: PALETTE.accent,
            tip: { format: { x: (d) => `${fmtInt(d)} mil t` } },
          }),
        ],
      }),
    ['width'],
  );
}
