import {
  PALETTE,
  PLOT_STYLE,
  Plot,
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

function setMeta(id, text) {
  const el = document.getElementById(id);
  if (el && text) el.textContent = text;
}

export async function mountSociedad() {
  const data = await fetchJson('data/views/sociedad.json');
  const kpiIds = ['kpi-soc-cuadros', 'kpi-soc-gini', 'kpi-soc-salario', 'kpi-soc-matricula'];
  data.kpis.forEach((k, i) => {
    const el = document.getElementById(kpiIds[i]);
    const de = document.getElementById(`${kpiIds[i]}-delta`);
    if (el) {
      if (k.unit === 'dec') el.textContent = fmtDec(k.value, 2);
      else if (k.unit === 'Bs') el.textContent = `Bs ${fmtInt(k.value)}`;
      else el.textContent = fmtInt(k.value);
    }
    if (de) de.textContent = k.delta || '';
  });

  setMeta('soc-meta-desigualdad', `${fmtDec(data.desigualdad.ultimo.valor, 2)} (${data.desigualdad.ultimo.anio})`);
  setMeta('soc-meta-salarios', `Bs ${fmtInt(data.salarios.ultimo.valor)} (${data.salarios.ultimo.anio})`);
  setMeta('soc-meta-educacion', `${fmtInt(data.educacion.ultimo.valor)} (${data.educacion.ultimo.anio})`);
  setMeta('soc-meta-vacunacion', `${fmtPct(data.vacunacion.ultimo.valor, 1)} (${data.vacunacion.ultimo.anio})`);
  if (data.desigualdad.nota) setMeta('soc-note-desigualdad', data.desigualdad.nota);
  if (data.vacunacion.nota) setMeta('soc-note-vacunacion', data.vacunacion.nota);

  renderSubareaCards('sociedad-subareas', data.subareas, 'social');

  const { main } = createOjsModule();
  defineResponsiveWidth(main, document.getElementById('soc-chart-desigualdad'), 260, 560);

  // 1. Desigualdad (c03060102) — keep Serie 1 and Serie 2 visually separate (do NOT connect across methodology break)
  const giniLabels = [...new Set(data.desigualdad.puntos.map((d) => d.serieLabel))];
  const giniColors = [PALETTE.purple, PALETTE.accent];
  const giniLegend = document.getElementById('soc-legend-desigualdad');
  if (giniLegend) {
    giniLegend.innerHTML = '';
    giniLegend.appendChild(
      renderLegend(giniLabels.map((label, idx) => ({ label, color: giniColors[idx] || PALETTE.inkMuted }))),
    );
  }
  const giniYears = [...new Set(data.desigualdad.puntos.map((d) => d.anio))].sort((a, b) => a - b);
  defineChart(
    main,
    'socDesigualdad',
    '#soc-chart-desigualdad',
    (width) => {
      const marginLeft = 46;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(giniYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 260,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 28,
        style: PLOT_STYLE,
        y: {
          grid: true,
          domain: [0.35, 0.65],
          label: 'Índice de Gini',
          tickFormat: (d) => fmtDec(d, 2),
        },
        x: { label: null, ticks: xTicks, tickFormat: 'd' },
        color: {
          domain: giniLabels,
          range: giniColors,
        },
        marks: [
          Plot.lineY(data.desigualdad.puntos, {
            x: 'anio',
            y: 'valor',
            z: 'serie',
            stroke: 'serieLabel',
            strokeWidth: 2.2,
          }),
          Plot.dot(data.desigualdad.puntos, {
            x: 'anio',
            y: 'valor',
            fill: 'serieLabel',
            r: 2.8,
            channels: { Serie: 'serieLabel' },
            tip: { format: { x: 'd', Serie: true, y: (d) => fmtDec(d, 2) } },
          }),
        ],
      });
    },
    ['width'],
  );

  // 2. Salarios (c03020201)
  const salYears = data.salarios.puntos.map((d) => d.anio);
  defineChart(
    main,
    'socSalarios',
    '#soc-chart-salarios',
    (width) => {
      const marginLeft = 48;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(salYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 260,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 28,
        style: PLOT_STYLE,
        y: {
          grid: true,
          nice: true,
          label: 'Bolivianos mensuales',
          tickFormat: fmtCompactEs,
        },
        x: { label: null, ticks: xTicks, tickFormat: 'd' },
        marks: [
          Plot.areaY(data.salarios.puntos, {
            x: 'anio',
            y: 'valor',
            curve: 'step-after',
            fill: PALETTE.accentSoft,
          }),
          Plot.lineY(data.salarios.puntos, {
            x: 'anio',
            y: 'valor',
            curve: 'step-after',
            stroke: PALETTE.accent,
            strokeWidth: 2.2,
          }),
          Plot.dot(data.salarios.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.accent,
            r: 2,
            tip: { format: { x: 'd', y: (d) => `Bs ${fmtInt(d)}` } },
          }),
        ],
      });
    },
    ['width'],
  );

  // 3. Educación (c03030203)
  const eduYears = data.educacion.puntos.map((d) => d.anio);
  defineChart(
    main,
    'socEducacion',
    '#soc-chart-educacion',
    (width) => {
      const marginLeft = 48;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(eduYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 260,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 28,
        style: PLOT_STYLE,
        y: { grid: true, label: 'Estudiantes', tickFormat: fmtCompactEs },
        x: { label: null, ticks: xTicks, tickFormat: 'd' },
        marks: [
          Plot.barY(data.educacion.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.green,
            tip: { format: { x: 'd', y: (d) => `${fmtInt(d)} estudiantes` } },
          }),
        ],
      });
    },
    ['width'],
  );

  // 4. Vacunación (c03040302)
  const vacYears = data.vacunacion.puntos.map((d) => d.anio);
  defineChart(
    main,
    'socVacunacion',
    '#soc-chart-vacunacion',
    (width) => {
      const marginLeft = 44;
      const marginRight = 18;
      const plotWidth = Math.max(80, width - marginLeft - marginRight);
      const xTicks = computeYearTicks(vacYears, plotWidth, { minSpacingPx: 50, includeLast: true });
      return Plot.plot({
        width,
        height: 260,
        marginLeft,
        marginRight,
        marginBottom: 34,
        marginTop: 28,
        style: PLOT_STYLE,
        y: {
          grid: true,
          domain: [0, 100],
          label: '% menores de 1 año',
          tickFormat: (d) => `${fmtInt(d)}%`,
        },
        x: { label: null, ticks: xTicks, tickFormat: 'd' },
        marks: [
          Plot.areaY(data.vacunacion.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.accentSoft,
          }),
          Plot.lineY(data.vacunacion.puntos, {
            x: 'anio',
            y: 'valor',
            stroke: PALETTE.accent,
            strokeWidth: 2.2,
          }),
          Plot.dot(data.vacunacion.puntos, {
            x: 'anio',
            y: 'valor',
            fill: PALETTE.accent,
            r: 2.4,
            tip: { format: { x: 'd', y: (d) => `${fmtDec(d, 1)}%` } },
          }),
        ],
      });
    },
    ['width'],
  );
}
