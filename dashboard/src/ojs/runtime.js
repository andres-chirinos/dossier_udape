import { Runtime } from '@observablehq/runtime';
import { Inspector } from '@observablehq/inspector';
import { Library } from '@observablehq/stdlib';
import * as Plot from '@observablehq/plot';
import * as d3 from 'd3';

export const PALETTE = {
  accent: '#1D4E6E',
  accentSoft: '#EBF2F6',
  danger: '#B84A39',
  dangerSoft: '#F9ECEA',
  warn: '#C27D2C',
  warnSoft: '#FBF4EA',
  green: '#3D6B5E',
  purple: '#6B5478',
  cyan: '#3A748A',
  ink: '#1B2024',
  inkMuted: '#5A626A',
  inkSubtle: '#848C94',
  border: '#E4E2DC',
  borderStrong: '#CBC8BF',
  bg: '#FAFAF8',
  surface: '#FFFFFF',
};

export const EDITORIAL_CATEGORICAL = [
  '#1D4E6E',
  '#B84A39',
  '#C27D2C',
  '#3D6B5E',
  '#5A626A',
  '#3A748A',
  '#8C5A4B',
  '#6B5478',
  '#848C94',
];

export const PLOT_STYLE = {
  background: 'transparent',
  color: '#1B2024',
  fontSize: '12px',
  fontFamily: "'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif",
};

export function getBaseUrl() {
  const raw = document.body?.dataset?.base || '/';
  return raw.endsWith('/') ? raw : `${raw}/`;
}

export function resolveDataUrl(relativePath) {
  const base = getBaseUrl();
  const clean = String(relativePath || '').replace(/^\/+/, '');
  return new URL(clean, new URL(base, window.location.origin)).toString();
}

export function resolveEl(target) {
  if (!target) return null;
  if (typeof target === 'string') return document.querySelector(target);
  return target;
}

export function createOjsModule() {
  const builtins = Object.assign(new Library(), {
    Plot: () => Plot,
    d3: () => d3,
  });
  const runtime = new Runtime(builtins);
  const main = runtime.module();
  main.define('baseUrl', () => getBaseUrl());
  return { runtime, main, Plot, d3 };
}

export function defineChart(main, name, target, fn, deps = []) {
  const el = resolveEl(target);
  if (!el) return null;
  el.innerHTML = '';
  return main.variable(Inspector.into(el)()).define(name, deps, fn);
}

export function defineResponsiveWidth(main, target, minWidth = 280, maxWidth = 1120) {
  const el = resolveEl(target);
  const clamp = (w) => Math.max(minWidth, Math.min(maxWidth, Math.floor(w || 640)));
  return main.define('width', ['Generators'], (Generators) =>
    Generators.observe((notify) => {
      let timer = null;
      const measure = () => {
        const w = el ? el.getBoundingClientRect().width : window.innerWidth - 48;
        notify(clamp(w));
      };
      measure();
      const ro =
        typeof ResizeObserver !== 'undefined' && el
          ? new ResizeObserver(() => {
              clearTimeout(timer);
              timer = setTimeout(measure, 100);
            })
          : null;
      if (ro && el) ro.observe(el);
      const onResize = () => {
        clearTimeout(timer);
        timer = setTimeout(measure, 100);
      };
      window.addEventListener('resize', onResize);
      return () => {
        clearTimeout(timer);
        if (ro) ro.disconnect();
        window.removeEventListener('resize', onResize);
      };
    }),
  );
}

export function toNum(v) {
  if (v === null || v === undefined) return null;
  if (typeof v === 'number') return Number.isFinite(v) ? v : null;
  const s = String(v).trim();
  if (!s || s === 'NA' || s === 'NaN' || s === 'null') return null;
  const n = Number(s);
  return Number.isFinite(n) ? n : null;
}

export function fmtInt(v) {
  const n = toNum(v);
  if (n === null) return '—';
  return Math.round(n).toLocaleString('es-BO');
}

export function fmtDec(v, digits = 1) {
  const n = toNum(v);
  if (n === null) return '—';
  return n.toLocaleString('es-BO', {
    minimumFractionDigits: digits,
    maximumFractionDigits: digits,
  });
}

export function fmtPct(v, digits = 1) {
  const n = toNum(v);
  if (n === null) return '—';
  return `${fmtDec(n, digits)}%`;
}

export function fmtSignedPct(v, digits = 1) {
  const n = toNum(v);
  if (n === null) return '—';
  const sign = n > 0 ? '+' : '';
  return `${sign}${fmtDec(n, digits)}%`;
}

const MONTH_SHORT_ES = [
  'ene.',
  'feb.',
  'mar.',
  'abr.',
  'may.',
  'jun.',
  'jul.',
  'ago.',
  'sep.',
  'oct.',
  'nov.',
  'dic.',
];

export function fmtYearMonthEs(fechaOrAnio, mesOpt = null) {
  let yr;
  let mo;
  if (mesOpt !== null && mesOpt !== undefined) {
    yr = Number(fechaOrAnio);
    mo = Number(mesOpt);
  } else {
    const m = /^(\d{4})-(\d{1,2})/.exec(String(fechaOrAnio || '').trim());
    if (!m) return String(fechaOrAnio || '');
    yr = Number(m[1]);
    mo = Number(m[2]);
  }
  if (!Number.isFinite(yr) || !Number.isFinite(mo) || mo < 1 || mo > 12) {
    return String(fechaOrAnio || '');
  }
  return `${MONTH_SHORT_ES[mo - 1]} ${yr}`;
}

export function normalizeText(s) {
  return String(s || '')
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .trim();
}

export function renderLegend(items) {
  const div = document.createElement('div');
  div.className = 'chart-legend';
  for (const item of items) {
    const span = document.createElement('span');
    span.className = 'chart-legend-item';
    const sw = document.createElement('span');
    sw.className = 'chart-legend-swatch';
    sw.style.backgroundColor = item.color;
    const tx = document.createElement('span');
    tx.textContent = item.label;
    span.append(sw, tx);
    div.appendChild(span);
  }
  return div;
}

export async function fetchJson(relativePath) {
  const res = await fetch(resolveDataUrl(relativePath));
  if (!res.ok) {
    throw new Error(`No se pudo cargar el archivo (${res.status})`);
  }
  return res.json();
}

export function mountWithErrorBoundary(fn, containerSelector = '.site-main') {
  return Promise.resolve()
    .then(fn)
    .catch((err) => {
      console.error(err);
      const container = resolveEl(containerSelector) || document.body;
      container.querySelector('.view-error-banner')?.remove();
      for (const el of container.querySelectorAll('.loading-state')) {
        el.className = 'empty-state';
        el.textContent = 'Datos no disponibles.';
      }
      const banner = document.createElement('div');
      banner.className = 'callout callout-warn view-error-banner';
      banner.setAttribute('role', 'alert');
      banner.style.marginBottom = '16px';
      banner.style.display = 'flex';
      banner.style.flexWrap = 'wrap';
      banner.style.alignItems = 'center';
      banner.style.justifyContent = 'space-between';
      banner.style.gap = '10px 16px';

      const msg = document.createElement('span');
      msg.textContent =
        'No se pudieron cargar las cifras de esta vista en este momento. Verifique su conexión o intente nuevamente.';

      const retry = document.createElement('button');
      retry.type = 'button';
      retry.className = 'btn';
      retry.textContent = 'Reintentar';
      retry.addEventListener('click', () => {
        banner.remove();
        mountWithErrorBoundary(fn, containerSelector);
      });

      banner.append(msg, retry);
      container.prepend(banner);
    });
}

const LABEL_OFFSETS = {
  Chuquisaca: [4, 4],
  Cochabamba: [0, 2],
  Oruro: [-2, 2],
  'La Paz': [-6, 12],
  Potosí: [-4, 6],
  Tarija: [2, 2],
  Beni: [0, 4],
  Pando: [0, 2],
  'Santa Cruz': [0, 0],
};

function lookupDeptoVal(valuesByDepto, depto) {
  if (!valuesByDepto) return null;
  if (valuesByDepto instanceof Map) return toNum(valuesByDepto.get(depto));
  if (typeof valuesByDepto === 'object') return toNum(valuesByDepto[depto]);
  return null;
}

export function renderBoliviaChoropleth(container, options = {}) {
  const host = resolveEl(container);
  const {
    geojson,
    valuesByDepto = {},
    formatValue = (v) => fmtInt(v),
    legendLabel = 'Valor departamental',
    selectedDepto = null,
    onSelect = null,
    colorRange = ['#EBF2F6', '#1D4E6E'],
    emptyLabel = 'Sin dato',
  } = options;

  const wrap = document.createElement('div');
  wrap.className = 'choropleth-wrap';

  if (!geojson || !Array.isArray(geojson.features) || geojson.features.length === 0) {
    wrap.textContent = 'Mapa no disponible.';
    if (host) {
      host.innerHTML = '';
      host.appendChild(wrap);
    }
    return wrap;
  }

  const stage = document.createElement('div');
  stage.className = 'choropleth-stage';

  const tooltip = document.createElement('div');
  tooltip.className = 'choropleth-tooltip';
  tooltip.hidden = true;
  tooltip.setAttribute('aria-live', 'polite');

  const values = geojson.features
    .map((f) => lookupDeptoVal(valuesByDepto, f.properties?.departamento))
    .filter((v) => v !== null);

  const minVal = values.length ? d3.min(values) : 0;
  const maxVal = values.length ? d3.max(values) : 1;
  const domainMax = maxVal === minVal ? minVal + 1 : maxVal;

  const colorScale = d3
    .scaleSequential()
    .domain([minVal, domainMax])
    .interpolator(d3.interpolateRgb(colorRange[0], colorRange[1]));

  // Rewind RFC 7946 counter-clockwise rings so d3-geo projects Bolivia instead of the globe complement
  function rewindFeature(feature) {
    const geom = feature.geometry;
    if (!geom) return feature;
    const clone = {
      type: feature.type,
      properties: feature.properties,
      geometry: { type: geom.type, coordinates: structuredClone(geom.coordinates) },
    };
    const area = d3.geoArea(clone);
    if (area > 2 * Math.PI) {
      if (clone.geometry.type === 'Polygon') {
        clone.geometry.coordinates = clone.geometry.coordinates.map((ring) => ring.reverse());
      } else if (clone.geometry.type === 'MultiPolygon') {
        clone.geometry.coordinates = clone.geometry.coordinates.map((poly) =>
          poly.map((ring) => ring.reverse()),
        );
      }
    }
    return clone;
  }

  const rewoundGeojson = {
    type: 'FeatureCollection',
    features: geojson.features.map(rewindFeature),
  };

  const width = 460;
  const height = 470;
  const projection = d3.geoMercator().fitExtent(
    [
      [20, 18],
      [width - 20, height - 18],
    ],
    rewoundGeojson,
  );
  const pathGen = d3.geoPath(projection);

  const svg = d3
    .create('svg')
    .attr('class', 'choropleth-svg')
    .attr('viewBox', `0 0 ${width} ${height}`)
    .attr('role', 'group')
    .attr('aria-label', 'Mapa departamental de Bolivia');

  const mapGroup = svg.append('g').attr('class', 'choropleth-departments');

  function showTooltip(feature, val) {
    const depto = feature.properties?.departamento || '';
    const formatted = val !== null ? formatValue(val) : emptyLabel;
    tooltip.innerHTML = '';
    const strong = document.createElement('strong');
    strong.textContent = depto;
    const span = document.createElement('span');
    span.textContent = formatted;
    tooltip.append(strong, span);
    tooltip.hidden = false;
  }

  for (const feature of rewoundGeojson.features) {
    const depto = feature.properties?.departamento || '';
    const val = lookupDeptoVal(valuesByDepto, depto);
    const fill = val !== null ? colorScale(val) : '#ECEAE4';
    const isSelected = selectedDepto && selectedDepto === depto;

    const path = mapGroup
      .append('path')
      .datum(feature)
      .attr('d', pathGen)
      .attr('fill', fill)
      .attr('class', `choropleth-path${isSelected ? ' is-selected' : ''}`)
      .attr('data-departamento', depto)
      .attr('role', 'button')
      .attr('tabindex', '0')
      .attr('aria-label', `${depto}: ${val !== null ? formatValue(val) : emptyLabel}`)
      .attr('aria-pressed', isSelected ? 'true' : 'false');

    path
      .on('mouseenter', () => showTooltip(feature, val))
      .on('focus', () => showTooltip(feature, val))
      .on('mouseleave', () => {
        tooltip.hidden = true;
      })
      .on('blur', () => {
        tooltip.hidden = true;
      })
      .on('click', () => {
        if (onSelect) onSelect(depto);
      })
      .on('keydown', (event) => {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          if (onSelect) onSelect(depto);
        }
      });
  }

  const labelGroup = svg.append('g').attr('aria-hidden', 'true');
  for (const feature of rewoundGeojson.features) {
    const depto = feature.properties?.departamento || '';
    const centroid = feature.properties?.centroid
      ? projection(feature.properties.centroid)
      : pathGen.centroid(feature);
    if (!centroid || Number.isNaN(centroid[0])) continue;
    const [dx, dy] = LABEL_OFFSETS[depto] || [0, 0];
    labelGroup
      .append('text')
      .attr('class', 'choropleth-label')
      .attr('x', centroid[0] + dx)
      .attr('y', centroid[1] + dy)
      .text(depto);
  }

  stage.appendChild(svg.node());
  stage.appendChild(tooltip);
  wrap.appendChild(stage);

  const legend = document.createElement('div');
  legend.className = 'choropleth-legend';
  const legendTitle = document.createElement('span');
  legendTitle.textContent = legendLabel;
  const bar = document.createElement('div');
  bar.className = 'choropleth-legend-bar';
  bar.style.background = `linear-gradient(to right, ${colorRange[0]}, ${colorRange[1]})`;
  const ticks = document.createElement('div');
  ticks.className = 'choropleth-legend-ticks';
  const minSpan = document.createElement('span');
  minSpan.textContent = values.length ? formatValue(minVal) : emptyLabel;
  const maxSpan = document.createElement('span');
  maxSpan.textContent = values.length ? formatValue(maxVal) : emptyLabel;
  ticks.append(minSpan, maxSpan);
  legend.append(legendTitle, bar, ticks);
  wrap.appendChild(legend);

  if (host) {
    host.innerHTML = '';
    host.appendChild(wrap);
  }
  return wrap;
}

export const esCollator = new Intl.Collator('es', { numeric: true, sensitivity: 'base' });

export function renderEditorialTable(container, options = {}) {
  const host = resolveEl(container);
  if (!host) return null;

  const {
    caption = 'Tabla de datos',
    columns = [],
    rows = [],
    initialSortKey = null,
    initialSortDir = 'ascending',
    sortKey = undefined,
    sortDir = undefined,
    onSortChange = null,
    highlightRow = null,
    stickyFirstCol = false,
    tableClassName = '',
    onRowClick = null,
    rowClassName = null,
    emptyText = 'No hay registros para mostrar.',
  } = options;

  host.innerHTML = '';

  if (!rows.length) {
    const empty = document.createElement('div');
    empty.className = 'empty-state';
    empty.textContent = emptyText;
    host.appendChild(empty);
    return empty;
  }

  const captionId = `tbl-cap-${Math.random().toString(36).slice(2, 9)}`;
  const region = document.createElement('div');
  region.className = 'table-scroll';
  region.setAttribute('tabindex', '0');
  region.setAttribute('role', 'region');
  region.setAttribute('aria-labelledby', captionId);

  const table = document.createElement('table');
  table.className = `editorial-table${stickyFirstCol ? ' is-sticky-col' : ''}${tableClassName ? ` ${tableClassName}` : ''}`;

  const cap = document.createElement('caption');
  cap.id = captionId;
  cap.textContent = caption;
  table.appendChild(cap);

  const status = document.createElement('div');
  status.className = 'visually-hidden';
  status.setAttribute('role', 'status');

  const thead = document.createElement('thead');
  const headRow = document.createElement('tr');

  const tbody = document.createElement('tbody');

  let currentSortKey = sortKey !== undefined ? sortKey : initialSortKey;
  let currentSortDir = sortDir !== undefined ? sortDir : initialSortDir;

  function sortBodyRows(colKey, colType, dir) {
    const factor = dir === 'ascending' ? 1 : -1;
    const colIndex = columns.findIndex((c) => c.key === colKey);
    if (colIndex < 0) return;

    const entries = [...tbody.rows].map((tr) => {
      const raw = tr.cells[colIndex]?.dataset?.value ?? tr.cells[colIndex]?.textContent ?? '';
      return { tr, raw };
    });

    entries.sort((a, b) => {
      if (colType === 'number') {
        const na = toNum(a.raw);
        const nb = toNum(b.raw);
        if (na === null && nb === null) return 0;
        if (na === null) return 1;
        if (nb === null) return -1;
        return factor * (na - nb);
      }
      return factor * esCollator.compare(String(a.raw), String(b.raw));
    });

    for (const { tr } of entries) {
      if (typeof tbody.moveBefore === 'function') {
        tbody.moveBefore(tr, null);
      } else {
        tbody.appendChild(tr);
      }
    }
  }

  for (const col of columns) {
    const th = document.createElement('th');
    th.scope = 'col';
    if (col.numeric) th.classList.add('is-num');
    if (col.nowrap) th.classList.add('is-nowrap');
    if (col.sortable !== false) {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'sort-btn';
      btn.setAttribute('aria-description', 'Ordenable');
      const labelSpan = document.createElement('span');
      labelSpan.textContent = col.label;
      const icon = document.createElement('span');
      icon.className = 'sort-indicator';
      icon.setAttribute('aria-hidden', 'true');
      btn.append(labelSpan, icon);
      if (currentSortKey === col.key) {
        th.setAttribute('aria-sort', currentSortDir);
      }
      btn.addEventListener('click', () => {
        const nextDir =
          currentSortKey === col.key && currentSortDir === 'ascending'
            ? 'descending'
            : 'ascending';
        currentSortKey = col.key;
        currentSortDir = nextDir;
        if (onSortChange) {
          onSortChange(col.key, nextDir);
          return;
        }
        for (const h of headRow.cells) h.removeAttribute('aria-sort');
        th.setAttribute('aria-sort', nextDir);
        sortBodyRows(col.key, col.numeric ? 'number' : 'string', nextDir);
        status.textContent = `Ordenado por ${col.label}, ${nextDir === 'ascending' ? 'ascendente' : 'descendente'}`;
      });
      th.appendChild(btn);
    } else {
      th.textContent = col.label;
    }
    headRow.appendChild(th);
  }
  thead.appendChild(headRow);
  table.appendChild(thead);

  for (const row of rows) {
    const tr = document.createElement('tr');
    if (highlightRow && highlightRow(row)) tr.classList.add('is-highlighted');
    if (rowClassName) {
      const cls = rowClassName(row);
      if (cls) tr.classList.add(cls);
    }
    if (onRowClick) {
      tr.style.cursor = 'pointer';
      tr.addEventListener('click', (event) => {
        if (event.target.closest('a, button')) return;
        onRowClick(row);
      });
    }
    for (const col of columns) {
      const td = document.createElement('td');
      if (col.numeric) td.classList.add('is-num');
      if (col.nowrap) td.classList.add('is-nowrap');
      const rawVal = row[col.key];
      if (rawVal !== null && rawVal !== undefined) {
        td.dataset.value = String(rawVal);
      }
      if (col.render) {
        const rendered = col.render(rawVal, row);
        if (rendered instanceof Node) td.appendChild(rendered);
        else td.textContent = rendered === null || rendered === undefined ? '—' : String(rendered);
      } else if (col.format) {
        td.textContent = col.format(rawVal, row);
      } else if (rawVal === null || rawVal === undefined || rawVal === '') {
        td.textContent = '—';
      } else {
        td.textContent = String(rawVal);
      }
      tr.appendChild(td);
    }
    tbody.appendChild(tr);
  }

  table.appendChild(tbody);

  if (currentSortKey && !onSortChange) {
    const sortCol = columns.find((c) => c.key === currentSortKey);
    if (sortCol) {
      sortBodyRows(sortCol.key, sortCol.numeric ? 'number' : 'string', currentSortDir);
    }
  }

  region.appendChild(table);
  host.append(region, status);
  return region;
}

export function initTabs(root) {
  const container = resolveEl(root);
  if (!container) return;
  const tabs = [...container.querySelectorAll('[role="tab"]')];
  const panels = [...container.querySelectorAll('[role="tabpanel"]')];

  function activate(targetTab) {
    for (const tab of tabs) {
      const selected = tab === targetTab;
      tab.setAttribute('aria-selected', selected ? 'true' : 'false');
      tab.setAttribute('tabindex', selected ? '0' : '-1');
    }
    for (const panel of panels) {
      const match = panel.getAttribute('aria-labelledby') === targetTab.id;
      if (match) {
        panel.removeAttribute('hidden');
        panel.setAttribute('tabindex', '0');
      } else {
        panel.setAttribute('hidden', '');
        panel.removeAttribute('tabindex');
      }
    }
    targetTab.scrollIntoView({ block: 'nearest', inline: 'nearest' });
  }

  for (const tab of tabs) {
    tab.addEventListener('click', () => activate(tab));
    tab.addEventListener('keydown', (event) => {
      const idx = tabs.indexOf(tab);
      if (event.key === 'ArrowRight') {
        event.preventDefault();
        const next = tabs[(idx + 1) % tabs.length];
        next.focus();
        activate(next);
      } else if (event.key === 'ArrowLeft') {
        event.preventDefault();
        const prev = tabs[(idx - 1 + tabs.length) % tabs.length];
        prev.focus();
        activate(prev);
      } else if (event.key === 'Home') {
        event.preventDefault();
        tabs[0].focus();
        activate(tabs[0]);
      } else if (event.key === 'End') {
        event.preventDefault();
        tabs[tabs.length - 1].focus();
        activate(tabs[tabs.length - 1]);
      }
    });
  }
}

export { Plot, d3 };
