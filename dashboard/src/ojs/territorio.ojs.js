import boliviaGeojson from '../data/bolivia-deptos.json';
import {
  PALETTE,
  PLOT_STYLE,
  Plot,
  createOjsModule,
  defineChart,
  defineResponsiveWidth,
  esCollator,
  fetchJson,
  fmtDec,
  fmtInt,
  getBaseUrl,
  initTabs,
  normalizeText,
  renderBoliviaChoropleth,
  renderEditorialTable,
} from './runtime.js';

const MUNI_PAGE_SIZE = 50;

export async function mountTerritorio() {
  const data = await fetchJson('data/views/territorio.json');
  const base = getBaseUrl();

  const kpiIds = ['kpi-ter-deptos', 'kpi-ter-munis', 'kpi-ter-ciudades', 'kpi-ter-pob'];
  data.kpis.forEach((k, i) => {
    const el = document.getElementById(kpiIds[i]);
    const de = document.getElementById(`${kpiIds[i]}-delta`);
    if (el) el.textContent = fmtInt(k.value);
    if (de) de.textContent = k.delta || '';
  });

  const notaPib = document.getElementById('ter-nota-pib');
  if (notaPib) notaPib.textContent = data.notaPib;

  const transfNote = document.getElementById('ter-transf-note');
  if (transfNote && data.notaTransferencias) transfNote.textContent = data.notaTransferencias;

  const urlParams = new URLSearchParams(window.location.search);
  const initialDeptoCode = urlParams.get('depto');
  const matchedInit = data.departamentos.find((d) => d.codigo === initialDeptoCode);

  let activeMetric = data.metricas[0];
  let selectedDepto = matchedInit ? matchedInit.departamento : null;
  let muniQuery = '';
  let muniDeptoFilter = selectedDepto || '';
  let muniPage = 1;
  let muniSortKey = 'poblacion';
  let muniSortDir = 'descending';

  const chipHost = document.getElementById('ter-metric-chips');
  const mapSourceLink = document.getElementById('ter-map-source-link');
  const barTitle = document.getElementById('ter-bar-meta');
  const selectedBox = document.getElementById('ter-selected-info');

  const { main } = createOjsModule();
  defineResponsiveWidth(main, document.getElementById('ter-bar-chart'), 280, 560);

  function formatMetricValue(v, metric) {
    if (metric.formato === 'dec3') return fmtDec(v, 3);
    return fmtInt(v);
  }

  function renderChips() {
    if (!chipHost) return;
    chipHost.innerHTML = '';
    for (const metric of data.metricas) {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'chip';
      btn.setAttribute('aria-pressed', metric.clave === activeMetric.clave ? 'true' : 'false');
      btn.textContent = metric.label;
      btn.addEventListener('click', () => {
        activeMetric = metric;
        renderChips();
        renderMapAndBars();
      });
      chipHost.appendChild(btn);
    }
  }

  function renderMapAndBars() {
    const valuesByDepto = {};
    for (const row of data.departamentos) {
      valuesByDepto[row.departamento] = row[activeMetric.clave];
    }

    if (mapSourceLink) {
      mapSourceLink.href = `${base}datos/?cuadro=${encodeURIComponent(activeMetric.cuadro)}`;
    }
    if (barTitle) {
      barTitle.textContent = activeMetric.unidad;
    }

    renderBoliviaChoropleth('#ter-map', {
      geojson: boliviaGeojson,
      valuesByDepto,
      legendLabel: `${activeMetric.label} · ${activeMetric.unidad}`,
      selectedDepto,
      formatValue: (v) => formatMetricValue(v, activeMetric),
      onSelect: (depto) => {
        selectedDepto = selectedDepto === depto ? null : depto;
        muniDeptoFilter = selectedDepto || '';
        muniPage = 1;
        const sel = document.getElementById('ter-muni-depto');
        if (sel) sel.value = muniDeptoFilter;
        renderMapAndBars();
        renderMuniTable();
      },
    });

    if (selectedBox) {
      if (selectedDepto) {
        const rec = data.departamentos.find((d) => d.departamento === selectedDepto);
        selectedBox.textContent = rec
          ? `${rec.departamento}: ${formatMetricValue(rec[activeMetric.clave], activeMetric)} (${activeMetric.unidad}). Haga clic de nuevo en el mapa para quitar el filtro.`
          : '';
        selectedBox.hidden = false;
      } else {
        selectedBox.hidden = true;
      }
    }

    const chartRows = [...data.departamentos]
      .sort((a, b) => b[activeMetric.clave] - a[activeMetric.clave])
      .map((d) => ({
        departamento: d.departamento,
        valor: d[activeMetric.clave],
        activo: !selectedDepto || d.departamento === selectedDepto,
      }));

    defineChart(
      main,
      'terBar',
      '#ter-bar-chart',
      (width) =>
        Plot.plot({
          width,
          height: 310,
          marginLeft: 96,
          marginRight: 44,
          marginBottom: 42,
          style: PLOT_STYLE,
          x: {
            grid: true,
            ticks: 4,
            label: activeMetric.unidad,
            tickFormat: (d) => {
              if (activeMetric.formato === 'dec3') return fmtDec(d, 2);
              if (Math.abs(d) >= 1e6) return `${fmtDec(d / 1e6, 1)}M`;
              if (Math.abs(d) >= 1000) return `${Math.round(d / 1000)}k`;
              return fmtInt(d);
            },
          },
          y: { label: null },
          marks: [
            Plot.barX(chartRows, {
              y: 'departamento',
              x: 'valor',
              sort: { y: '-x' },
              fill: (d) => (d.activo ? PALETTE.accent : PALETTE.borderStrong),
              tip: { format: { x: (d) => formatMetricValue(d, activeMetric) } },
            }),
          ],
        }),
      ['width'],
    );

    renderEditorialTable('#ter-depto-table', {
      caption: 'Comparativa departamental con cifras disponibles (9 departamentos)',
      initialSortKey: activeMetric.clave,
      initialSortDir: 'descending',
      stickyFirstCol: true,
      tableClassName: 'is-sticky-compact',
      highlightRow: (row) => selectedDepto && row.departamento === selectedDepto,
      onRowClick: (row) => {
        selectedDepto = selectedDepto === row.departamento ? null : row.departamento;
        muniDeptoFilter = selectedDepto || '';
        muniPage = 1;
        const sel = document.getElementById('ter-muni-depto');
        if (sel) sel.value = muniDeptoFilter;
        renderMapAndBars();
        renderMuniTable();
      },
      columns: [
        { key: 'departamento', label: 'Departamento' },
        { key: 'poblacion', label: 'Población', numeric: true, format: fmtInt },
        { key: 'idh', label: 'Desarrollo', numeric: true, format: (v) => fmtDec(v, 3) },
        { key: 'empresas', label: 'Empresas', numeric: true, format: fmtInt },
        { key: 'internet', label: 'Internet', numeric: true, format: fmtInt },
        { key: 'lineas', label: 'Móviles', numeric: true, format: fmtInt },
        { key: 'bono', label: 'Bono', numeric: true, format: fmtInt },
      ],
      rows: data.departamentos,
    });
  }

  function renderMuniTable() {
    const q = normalizeText(muniQuery);
    const filtered = data.municipios.filter((row) => {
      if (muniDeptoFilter && row.departamento !== muniDeptoFilter) return false;
      if (!q) return true;
      return (
        normalizeText(row.municipio).includes(q) ||
        normalizeText(row.departamento).includes(q)
      );
    });

    const factor = muniSortDir === 'ascending' ? 1 : -1;
    const sorted = [...filtered].sort((a, b) => {
      if (muniSortKey === 'poblacion') {
        const na = a.poblacion ?? null;
        const nb = b.poblacion ?? null;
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
    if (countEl) {
      countEl.textContent = `${fmtInt(sorted.length)} ${noun}`;
    }

    renderEditorialTable('#ter-muni-table', {
      caption: sorted.length
        ? `Mostrando ${fmtInt(start + 1)}–${fmtInt(start + slice.length)} de ${fmtInt(sorted.length)} ${noun} (Censo 2024)`
        : 'Población por municipio (Censo 2024)',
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
        { key: 'poblacion', label: 'Población', numeric: true, format: fmtInt },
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
    renderEditorialTable('#ter-transf-table', {
      caption: `Transferencias anuales por impuesto a hidrocarburos (${data.transferencias[0]?.anio || 2025}, principales 60 municipios)`,
      initialSortKey: 'monto',
      initialSortDir: 'descending',
      columns: [
        { key: 'municipio', label: 'Municipio' },
        { key: 'departamento', label: 'Departamento' },
        { key: 'monto', label: 'Millones de bolivianos', numeric: true, format: (v) => fmtDec(v, 2) },
      ],
      rows: data.transferencias,
    });
  }

  function renderCiudadesTable() {
    renderEditorialTable('#ter-ciudades-table', {
      caption: 'Líneas de pobreza mensual por persona en ciudades capitales (en bolivianos)',
      initialSortKey: 'moderada',
      initialSortDir: 'descending',
      columns: [
        { key: 'ciudad', label: 'Ciudad' },
        { key: 'moderada', label: 'Pobreza moderada', numeric: true, format: (v) => fmtDec(v, 1) },
        { key: 'extrema', label: 'Pobreza extrema', numeric: true, format: (v) => fmtDec(v, 1) },
      ],
      rows: data.ciudades,
    });
  }

  const deptoSelect = document.getElementById('ter-muni-depto');
  if (deptoSelect) {
    for (const d of data.departamentos) {
      const opt = document.createElement('option');
      opt.value = d.departamento;
      opt.textContent = d.departamento;
      deptoSelect.appendChild(opt);
    }
    deptoSelect.value = muniDeptoFilter;
    deptoSelect.addEventListener('change', () => {
      muniDeptoFilter = deptoSelect.value;
      muniPage = 1;
      renderMuniTable();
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
  renderChips();
  renderMapAndBars();
  renderMuniTable();
  renderTransferenciasTable();
  renderCiudadesTable();
}
