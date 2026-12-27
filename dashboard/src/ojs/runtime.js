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

const _chartVars = new WeakMap();

export function defineChart(main, name, target, fn, deps = []) {
  const el = resolveEl(target);
  if (!el) return null;
  let modMap = _chartVars.get(main);
  if (!modMap) {
    modMap = new Map();
    _chartVars.set(main, modMap);
  }
  const prev = modMap.get(name);
  if (prev) {
    prev.variable.delete();
    prev.host.remove();
    modMap.delete(name);
  }
  el.innerHTML = '';
  const host = document.createElement('div');
  host.className = 'chart-mount';
  el.appendChild(host);
  const variable = main.variable(Inspector.into(host)()).define(name, deps, fn);
  modMap.set(name, { variable, host });
  return variable;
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

export function fmtCompactEs(v) {
  const n = toNum(v);
  if (n === null) return '—';
  if (n === 0) return '0';
  const abs = Math.abs(n);
  if (abs >= 1e6) {
    const val = n / 1e6;
    const digits = abs >= 1e7 || Number.isInteger(val) ? 0 : 1;
    return `${fmtDec(val, digits)}M`;
  }
  if (abs >= 1000) {
    const val = n / 1000;
    const digits = abs >= 1e4 || Math.abs(val - Math.round(val)) < 1e-6 ? 0 : 1;
    return `${fmtDec(val, digits)}k`;
  }
  return fmtInt(n);
}

function estimateTickLabelWidth(label) {
  return String(label ?? '').length * 8 + 6;
}

function greedyFilterTicks(candidates, xPx, formatTick, minGapPx, minSpacingPx = 0) {
  const kept = [];
  let lastX = -Infinity;
  let lastW = 0;
  for (const val of candidates) {
    const x = xPx(val);
    const w = estimateTickLabelWidth(formatTick(val));
    if (kept.length === 0) {
      kept.push(val);
      lastX = x;
      lastW = w;
      continue;
    }
    const minDist = Math.max(minSpacingPx, (lastW + w) / 2 + minGapPx);
    if (x - lastX >= minDist) {
      kept.push(val);
      lastX = x;
      lastW = w;
    }
  }
  return kept;
}

export function computeYearTicks(
  years,
  plotWidth,
  { minSpacingPx = 50, includeLast = true } = {},
) {
  const unique = [...new Set((years || []).map((y) => Number(y)).filter((y) => Number.isFinite(y)))]
    .map((y) => Math.round(y))
    .sort((a, b) => a - b);
  if (unique.length <= 1) return unique;

  const minY = unique[0];
  const maxY = unique[unique.length - 1];
  const span = Math.max(1, maxY - minY);
  const effWidth = Math.max(80, Number(plotWidth) || 240);
  const xPx = (y) => ((y - minY) / span) * effWidth;
  const maxTicks = Math.max(2, Math.floor(effWidth / minSpacingPx));

  // For short sparse series (e.g. census years [1976, 1992, 2001, 2012, 2024]), filter exact years directly
  if (unique.length <= 6) {
    const kept = greedyFilterTicks(unique, xPx, (y) => String(y), 12, minSpacingPx);
    if (includeLast && kept[kept.length - 1] !== maxY) {
      const lastDist = kept.length ? xPx(maxY) - xPx(kept[kept.length - 1]) : Infinity;
      if (lastDist >= minSpacingPx) kept.push(maxY);
      else if (kept.length >= 2 && xPx(maxY) - xPx(kept[kept.length - 2]) >= minSpacingPx) {
        kept[kept.length - 1] = maxY;
      } else if (kept.length === 1) {
        kept.push(maxY);
      }
    }
    return kept;
  }

  const steps = [1, 2, 5, 10, 20, 25, 50, 100];
  let candidates = [];
  for (const step of steps) {
    const arr = [];
    const first = Math.ceil(minY / step) * step;
    for (let y = first; y <= maxY; y += step) arr.push(y);
    if (arr.length <= maxTicks) {
      candidates = arr;
      break;
    }
  }
  if (!candidates.length) candidates = [minY, maxY];

  let kept = greedyFilterTicks(candidates, xPx, (y) => String(y), 12, minSpacingPx);
  if (!kept.length) kept = [minY];

  if (includeLast && kept[kept.length - 1] !== maxY) {
    const last = kept[kept.length - 1];
    if (xPx(maxY) - xPx(last) >= minSpacingPx) {
      kept.push(maxY);
    } else if (kept.length >= 2 && xPx(maxY) - xPx(kept[kept.length - 2]) >= minSpacingPx) {
      kept[kept.length - 1] = maxY;
    } else if (kept.length === 1 && effWidth >= minSpacingPx) {
      kept.push(maxY);
    }
  }

  // Final pairwise safety pass (never return overlapping adjacent years)
  return greedyFilterTicks(kept, xPx, (y) => String(y), 12, minSpacingPx);
}

export function computeNumericXTicks(
  minVal,
  maxVal,
  plotWidth,
  formatTick = (d) => fmtInt(d),
  { minGapPx = 14, maxTicks = 6, includeZero = false } = {},
) {
  const lo = toNum(minVal);
  const hi = toNum(maxVal);
  if (lo === null || hi === null || hi <= lo) return lo === null ? [] : [lo];

  const effWidth = Math.max(80, Number(plotWidth) || 240);
  const span = hi - lo;
  const xPx = (v) => ((v - lo) / span) * effWidth;
  const fits = (arr) => {
    for (let i = 1; i < arr.length; i += 1) {
      const wA = estimateTickLabelWidth(formatTick(arr[i - 1]));
      const wB = estimateTickLabelWidth(formatTick(arr[i]));
      if (xPx(arr[i]) - xPx(arr[i - 1]) - (wA + wB) / 2 < minGapPx) return false;
    }
    return true;
  };

  const upperN = Math.min(maxTicks, Math.max(2, Math.floor(effWidth / 44)));
  for (let n = upperN; n >= 2; n -= 1) {
    let ticks = d3.ticks(lo, hi, n).filter((t) => t >= lo - 1e-9 && t <= hi + 1e-9);
    if (includeZero && lo < 0 && hi > 0 && !ticks.includes(0)) {
      ticks = [...ticks, 0].sort((a, b) => a - b);
    }
    if (ticks.length >= 2 && fits(ticks)) return ticks;
  }

  const fallback =
    includeZero && lo < 0 && hi > 0 ? [lo, 0, hi] : [lo, hi];
  const filtered = greedyFilterTicks(fallback, xPx, formatTick, minGapPx);
  return filtered.length ? filtered : [lo];
}

export function computeDateTicks(
  minDate,
  maxDate,
  plotWidth,
  { minSpacingPx = 62, maxTicks = 8, formatTick = (d) => String(d.getFullYear()) } = {},
) {
  const d0 = minDate instanceof Date ? minDate : new Date(minDate);
  const d1 = maxDate instanceof Date ? maxDate : new Date(maxDate);
  const t0 = d0.getTime();
  const t1 = d1.getTime();
  if (!Number.isFinite(t0) || !Number.isFinite(t1)) return [];
  if (t1 <= t0) return [d0];

  const effWidth = Math.max(80, Number(plotWidth) || 240);
  const maxCount = Math.max(2, Math.min(maxTicks, Math.floor(effWidth / minSpacingPx)));
  const candidates = d3.scaleTime().domain([d0, d1]).ticks(maxCount);
  const span = t1 - t0;
  const xPx = (d) => ((d.getTime() - t0) / span) * effWidth;
  return greedyFilterTicks(candidates, xPx, formatTick, 14, minSpacingPx);
}

export function renderSubareaCards(containerId, subareas, areaKey) {
  const host = typeof containerId === 'string' ? document.getElementById(containerId) : containerId;
  if (!host) return;
  const base = getBaseUrl();
  host.innerHTML = '';

  for (const sub of subareas || []) {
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
    for (const item of sub.destacados || []) {
      const li = document.createElement('li');
      li.className = 'series-link-item';
      const a = document.createElement('a');
      a.className = 'series-link-title';
      a.href = `${base}datos/?cuadro=${encodeURIComponent(item.slug)}`;
      a.textContent = item.titulo;
      const meta = document.createElement('span');
      meta.className = 'series-link-meta';
      meta.textContent = [item.periodo, item.unidad, item.territorio].filter(Boolean).join(' · ');
      li.append(a, meta);
      ul.appendChild(li);
    }
    card.appendChild(ul);
    host.appendChild(card);
  }
}

export function initScrollHints(scroller) {
  const el = resolveEl(scroller);
  if (!el || typeof IntersectionObserver === 'undefined') return;
  if (typeof CSS !== 'undefined' && CSS.supports?.('animation-timeline', 'scroll()')) return;
  const first = el.firstElementChild;
  const last = el.lastElementChild;
  if (!first || !last) return;
  const observer = new IntersectionObserver(
    (entries) => {
      for (const { target, intersectionRatio } of entries) {
        if (target === first) el.classList.toggle('more-start', intersectionRatio < 1);
        if (target === last) el.classList.toggle('more-end', intersectionRatio < 1);
      }
    },
    { root: el, threshold: 1, rootMargin: '1px' },
  );
  observer.observe(first);
  observer.observe(last);
}

const CHOROPLETH_PALETTES = {
  seq_blue: ['#EBF2F6', '#1D4E6E'],
  seq_danger: ['#F9ECEA', '#B84A39'],
};

export function renderBoliviaChoropleth(container, options = {}) {
  const host = resolveEl(container);
  const {
    geojson,
    valuesByDepto = {},
    formatValue = (v) => fmtInt(v),
    legendLabel = 'Valor departamental',
    selectedDepto = null,
    onSelect = null,
    onSelectDepto = null,
    palette = null,
    colorRange = null,
    domain = null,
    emptyLabel = 'Sin dato',
  } = options;

  const resolvedRange =
    (palette && CHOROPLETH_PALETTES[palette]) || colorRange || CHOROPLETH_PALETTES.seq_blue;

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

  const lookupFeatureVal = (props) => {
    const byName = lookupDeptoVal(valuesByDepto, props?.departamento);
    if (byName !== null) return byName;
    return lookupDeptoVal(valuesByDepto, props?.codigo_ine);
  };

  const values = geojson.features
    .map((f) => lookupFeatureVal(f.properties))
    .filter((v) => v !== null);
  const hasEmpty = values.length < geojson.features.length;

  const rawMin = Array.isArray(domain) && toNum(domain[0]) !== null
    ? toNum(domain[0])
    : values.length
      ? d3.min(values)
      : 0;
  const rawMax = Array.isArray(domain) && toNum(domain[1]) !== null
    ? toNum(domain[1])
    : values.length
      ? d3.max(values)
      : 1;
  const domainMin = rawMin;
  const domainMax = rawMax <= rawMin ? rawMin + 1 : rawMax;

  const colorScale = d3
    .scaleSequential()
    .domain([domainMin, domainMax])
    .clamp(true)
    .interpolator(d3.interpolateRgb(resolvedRange[0], resolvedRange[1]));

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

  function emitSelect(depto, codigo) {
    if (onSelectDepto) onSelectDepto(codigo);
    if (onSelect) onSelect(depto, codigo);
  }

  for (const feature of rewoundGeojson.features) {
    const depto = feature.properties?.departamento || '';
    const codigo = feature.properties?.codigo_ine || '';
    const val = lookupFeatureVal(feature.properties);
    const fill = val !== null ? colorScale(val) : '#ECEAE4';
    const isSelected = Boolean(
      selectedDepto && (selectedDepto === depto || selectedDepto === codigo),
    );

    const path = mapGroup
      .append('path')
      .datum(feature)
      .attr('d', pathGen)
      .attr('fill', fill)
      .attr('class', `choropleth-path${isSelected ? ' is-selected' : ''}`)
      .attr('data-departamento', depto)
      .attr('data-codigo', codigo)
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
      .on('click', () => emitSelect(depto, codigo))
      .on('keydown', (event) => {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          emitSelect(depto, codigo);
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
  const legendTop = document.createElement('div');
  legendTop.className = 'choropleth-legend-header';
  const legendTitle = document.createElement('span');
  legendTitle.textContent = legendLabel;
  legendTop.appendChild(legendTitle);
  if (hasEmpty) {
    const emptyBadge = document.createElement('span');
    emptyBadge.className = 'choropleth-empty-key';
    const sw = document.createElement('span');
    sw.className = 'choropleth-empty-swatch';
    const tx = document.createElement('span');
    tx.textContent = emptyLabel;
    emptyBadge.append(sw, tx);
    legendTop.appendChild(emptyBadge);
  }
  const bar = document.createElement('div');
  bar.className = 'choropleth-legend-bar';
  bar.style.background = `linear-gradient(to right, ${resolvedRange[0]}, ${resolvedRange[1]})`;
  const ticks = document.createElement('div');
  ticks.className = 'choropleth-legend-ticks';
  const minSpan = document.createElement('span');
  minSpan.textContent = values.length || domain ? formatValue(domainMin) : emptyLabel;
  const maxSpan = document.createElement('span');
  maxSpan.textContent = values.length || domain ? formatValue(rawMax) : emptyLabel;
  ticks.append(minSpan, maxSpan);
  legend.append(legendTop, bar, ticks);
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
      tr.classList.add('is-clickable');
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
  const tablist = container.querySelector('[role="tablist"]');
  if (tablist) initScrollHints(tablist);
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
    targetTab.scrollIntoView({ block: 'nearest', inline: 'nearest', container: 'nearest' });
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
