import fs from 'node:fs';
import path from 'node:path';
import { test, expect } from '@playwright/test';

const ROUTES = [
  { path: '/', title: 'Resumen' },
  { path: '/economia/', title: 'Economía' },
  { path: '/sectores/', title: 'Sectores' },
  { path: '/sociedad/', title: 'Sociedad' },
  { path: '/territorio/', title: 'Territorio' },
  { path: '/datos/', title: 'Datos' },
];

const SINGLE_WORD_RE = /^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+$/;

const FORBIDDEN_PATTERNS = [
  { name: 'ODKN', re: /\bODKN\b/i },
  { name: 'OKF', re: /\bOKF\b/i },
  { name: 'ODCS', re: /\bODCS\b/i },
  { name: 'Plane 0/2', re: /\bPlane\s*[02]\b/i },
  { name: 'Drift', re: /\bDrift\b/i },
  { name: 'XKOS', re: /\bXKOS\b/i },
  { name: 'Crosswalk', re: /\bCrosswalk\b/i },
  { name: 'DuckDB', re: /\bDuckDB\b/i },
  { name: 'SQL', re: /\bSQL\b/i },
  { name: 'Tier 1/2', re: /\bTier\s*[12]\b/i },
  { name: 'st/v1', re: /\bst\/v1\b/i },
  { name: 'ine-dpa', re: /\bine-dpa\b/i },
  { name: '1:0', re: /\b1:0\b/ },
  { name: 'SHA-256', re: /\bSHA-256\b/i },
  { name: 'RFC-4180', re: /\bRFC-4180\b/i },
  { name: 'cuarentena', re: /\bcuarentena\b/i },
  { name: 'revisar=si', re: /\brevisar\s*=\s*si\b/i },
  { name: 'es_agregado', re: /\bes_agregado\b/i },
  { name: 'oculta_en_fuente', re: /\boculta_en_fuente\b/i },
  { name: 'dato_faltante', re: /\bdato_faltante\b/i },
  { name: 'x-variables', re: /\bx-variables\b/i },
  { name: 'x-identidades', re: /\bx-identidades\b/i },
  { name: 'JSON', re: /\bJSON\b/i },
  { name: 'YAML', re: /\bYAML\b/i },
  { name: 'WASM', re: /\bWASM\b/i },
  { name: 'CLI', re: /\bCLI\b/i },
  { name: 'API', re: /\bAPI\b/i },
  { name: 'markdown', re: /\bmarkdown\b/i },
  { name: 'datapackage', re: /\bdatapackage\b/i },
  { name: 'descarga/', re: /descarga\//i },
  { name: 'codigo/', re: /codigo\//i },
  { name: 'markdown link', re: /\[[^\]]+\]\(/ },
  { name: 'broken markdown link', re: /\]\(/ },
  { name: 'Generado con', re: /Generado con/i },
  { name: 'Actualizado en la fuente', re: /Actualizado en la fuente/i },
  { name: 'raw anio', re: /\banio\b/i },
  { name: 'empty parens', re: /\(\s*\)/ },
  { name: 'cuadro code', re: /\bc\d{8}\b/i },
  { name: 'snake_case', re: /\b[a-z][a-z0-9]*_[a-z0-9_]+\b/i },
  { name: 'hash placeholder', re: /######/ },
];

const SCREENSHOT_DIR = path.resolve(process.cwd(), 'test-results');

function scrubAllowlistedText(rawText) {
  return String(rawText || '')
    .replace(/mauforonda\/dossier_udape/g, '')
    .replace(/\bCSV\b/g, '')
    .replace(/\bParquet\b/g, '');
}

function findJargonLeaks(rawText) {
  const cleaned = scrubAllowlistedText(rawText);
  const hits = [];
  for (const { name, re } of FORBIDDEN_PATTERNS) {
    const m = cleaned.match(re);
    if (m) hits.push(`${name}: "${m[0]}"`);
  }
  return hits;
}

function attachNetworkAndErrorGuards(page, baseURL) {
  const origin = new URL(baseURL).origin;
  const consoleErrors = [];
  const pageErrors = [];
  const externalRequests = [];

  page.on('console', (msg) => {
    if (msg.type() === 'error') consoleErrors.push(msg.text());
  });
  page.on('pageerror', (err) => {
    pageErrors.push(String(err));
  });
  page.on('request', (req) => {
    const url = req.url();
    if (url.startsWith('data:') || url.startsWith('blob:')) return;
    if (!url.startsWith(origin)) {
      externalRequests.push(url);
    }
  });

  return { consoleErrors, pageErrors, externalRequests };
}

async function assertSingleWordHeadings(page, label) {
  const items = await page.evaluate(() => {
    const out = [];
    for (const el of document.querySelectorAll('nav a, h1, h2, h3, [role="tab"]')) {
      const text = (el.textContent || '').trim();
      if (!text) continue;
      out.push({ tag: el.tagName, role: el.getAttribute('role') || '', text });
    }
    return out;
  });
  const violations = items.filter((item) => !SINGLE_WORD_RE.test(item.text));
  expect(
    violations,
    `Non-single-word headings/tabs/nav on ${label}: ${JSON.stringify(violations)}`,
  ).toEqual([]);
}

async function assertNoHorizontalOverflow(page, label) {
  const metrics = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
  }));
  expect(
    metrics.scrollWidth,
    `Horizontal overflow on ${label}: scrollWidth=${metrics.scrollWidth} > clientWidth=${metrics.clientWidth}`,
  ).toBeLessThanOrEqual(metrics.clientWidth + 1);
}

async function assertNoXAxisTickOverlap(page, label, minGapPx = 1) {
  const overlaps = await page.evaluate((minGap) => {
    const found = [];
    const charts = document.querySelectorAll('.chart-host');
    for (const host of charts) {
      if (host.closest('[hidden]')) continue;
      const svg = host.querySelector('svg');
      if (!svg) continue;
      const hostId = host.id || 'chart';
      const groups = svg.querySelectorAll('g[aria-label="x-axis tick label"]');
      for (const g of groups) {
        const boxes = [];
        for (const t of g.querySelectorAll('text')) {
          const text = (t.textContent || '').trim();
          if (!text) continue;
          const r = t.getBoundingClientRect();
          if (r.width === 0 || r.height === 0) continue;
          boxes.push({ text, left: r.left, right: r.right, top: r.top, bottom: r.bottom });
        }
        boxes.sort((a, b) => a.left - b.left);
        for (let i = 1; i < boxes.length; i += 1) {
          const prev = boxes[i - 1];
          const curr = boxes[i];
          const verticalOverlap = !(curr.top >= prev.bottom || curr.bottom <= prev.top);
          if (!verticalOverlap) continue;
          const gap = curr.left - prev.right;
          if (gap < minGap) {
            found.push({
              hostId,
              prev: prev.text,
              curr: curr.text,
              gap: Number(gap.toFixed(2)),
            });
          }
        }
      }
    }
    return found;
  }, minGapPx);
  expect(
    overlaps,
    `X-axis tick overlaps on ${label}: ${JSON.stringify(overlaps)}`,
  ).toEqual([]);
}

async function assertYAxisLabelClearance(page, chartIds, label, minGapPx = 4) {
  const result = await page.evaluate(
    ({ ids, minGap }) => {
      const checked = [];
      const failures = [];
      for (const id of ids) {
        const svg = document.querySelector(`#${id} svg`);
        if (!svg) {
          failures.push({ id, reason: 'missing svg' });
          continue;
        }
        const yLabel =
          svg.querySelector('g[aria-label="y-axis label"] text') ||
          [...svg.querySelectorAll('text')].find((t) => (t.textContent || '').trim().startsWith('↑'));
        const ticks = [...svg.querySelectorAll('g[aria-label="y-axis tick label"] text')].filter(
          (t) => (t.textContent || '').trim() && t.getBoundingClientRect().height > 0,
        );
        if (!yLabel || !ticks.length) {
          failures.push({ id, reason: 'missing yLabel or ticks', hasLabel: Boolean(yLabel), tickCount: ticks.length });
          continue;
        }
        const yRect = yLabel.getBoundingClientRect();
        const topTick = ticks.reduce((best, cur) =>
          cur.getBoundingClientRect().top < best.getBoundingClientRect().top ? cur : best,
        );
        const topRect = topTick.getBoundingClientRect();
        const gap = topRect.top - yRect.bottom;
        checked.push({ id, gap: Number(gap.toFixed(2)) });
        if (gap < minGap) {
          failures.push({
            id,
            yLabel: (yLabel.textContent || '').trim(),
            topTick: (topTick.textContent || '').trim(),
            gap: Number(gap.toFixed(2)),
          });
        }
      }
      return { checked, failures };
    },
    { ids: chartIds, minGap: minGapPx },
  );
  expect(result.checked.length, `Y-axis clearance checked count on ${label}`).toBe(chartIds.length);
  expect(
    result.failures,
    `Y-axis label clearance failures on ${label}: ${JSON.stringify(result.failures)}`,
  ).toEqual([]);
}

async function assertYAxisTicksNotClipped(page, selector, label, minLeftPadPx = 2) {
  const result = await page.evaluate(
    ({ sel, minPad }) => {
      const svg = document.querySelector(`${sel} svg`);
      if (!svg) return { count: 0, failures: [{ reason: 'missing svg' }] };
      const svgRect = svg.getBoundingClientRect();
      const texts = [...svg.querySelectorAll('g[aria-label="y-axis tick label"] text')].filter(
        (t) => (t.textContent || '').trim() && t.getBoundingClientRect().width > 0,
      );
      const failures = [];
      for (const t of texts) {
        const r = t.getBoundingClientRect();
        const clearance = r.left - svgRect.left;
        if (clearance < minPad) {
          failures.push({
            text: (t.textContent || '').trim(),
            clearance: Number(clearance.toFixed(2)),
          });
        }
      }
      return { count: texts.length, failures };
    },
    { sel: selector, minPad: minLeftPadPx },
  );
  expect(result.count, `Y-axis ticks count on ${label}`).toBeGreaterThan(0);
  expect(
    result.failures,
    `Y-axis tick left-edge clipping on ${label}: ${JSON.stringify(result.failures)}`,
  ).toEqual([]);
}

async function assertSubareasEditorial(page, containerSelector, areaLabel) {
  const audit = await page.evaluate((sel) => {
    const cards = [...document.querySelectorAll(`${sel} .card`)];
    const results = [];
    for (const card of cards) {
      const name = card.querySelector('h3')?.textContent?.trim() || '';
      const titles = [...card.querySelectorAll('.series-link-title')].map((el) =>
        (el.textContent || '').trim(),
      );
      const metas = [...card.querySelectorAll('.series-link-meta')].map((el) =>
        (el.textContent || '').trim(),
      );
      results.push({ name, titles, metas });
    }
    return results;
  }, containerSelector);

  expect(audit.length, `Subáreas count on ${areaLabel}`).toBeGreaterThan(0);
  const allCaps = [];
  const missingMeta = [];
  const duplicateMap = {};
  for (const card of audit) {
    for (const t of card.titles) {
      const letters = t.replace(/[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ]/g, '');
      const upper = letters.replace(/[^A-ZÁÉÍÓÚÜÑ]/g, '');
      if (letters.length >= 10 && upper.length / letters.length >= 0.7) {
        allCaps.push({ subarea: card.name, title: t });
      }
    }
    for (const m of card.metas) {
      if ((m.match(/ · /g) || []).length < 2) {
        missingMeta.push({ subarea: card.name, meta: m });
      }
    }
    const counts = new Map();
    for (const t of card.titles) counts.set(t, (counts.get(t) || 0) + 1);
    const dups = [...counts.entries()].filter(([, n]) => n > 1);
    if (dups.length) duplicateMap[card.name] = dups;
  }

  expect(allCaps, `ALL-CAPS subarea titles on ${areaLabel}`).toEqual([]);
  expect(missingMeta, `Subarea items missing 'Periodo · Unidad · Territorio' on ${areaLabel}`).toEqual([]);
  // Verify no duplicate exact titles remain in subareas with >=5 distinct titles
  for (const requiredUnique of ['Agropecuario', 'Hidrocarburos', 'Transporte', 'Turismo', 'Pobreza', 'Monetario']) {
    expect(duplicateMap[requiredUnique], `Unexpected duplicate titles in ${requiredUnique}`).toBeUndefined();
  }
}

async function readDownloadBuffer(download) {
  const stream = await download.createReadStream();
  const chunks = [];
  for await (const chunk of stream) chunks.push(chunk);
  return Buffer.concat(chunks);
}

test.beforeAll(() => {
  fs.mkdirSync(SCREENSHOT_DIR, { recursive: true });
});

test('all 6 routes pass HTTP 200, fonts, single-word headings, jargon scan, curated charts, deduplicated subareas, mobile polish, and non-overlapping X-axis ticks at 1440x900 and 390x844', async ({
  page,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);

  for (const route of ROUTES) {
    await page.setViewportSize({ width: 1440, height: 900 });
    const res = await page.goto(route.path, { waitUntil: 'networkidle' });
    expect(res?.status(), `HTTP status for ${route.path}`).toBe(200);
    await page.waitForTimeout(450);

    if (route.path === '/') {
      await expect(page.locator('#chart-pib svg')).toBeVisible();
      await expect(page.locator('#chart-empleo svg')).toBeVisible();
      await expect(page.locator('#kpi-pobreza')).toHaveText('44,7%');
      await expect(page.locator('#meta-inflacion')).toContainText('dic. 2025');
      await expect(page.locator('#meta-inflacion')).not.toContainText('2025-12');
      await expect(page.locator('#chart-fiscal svg')).toContainText('-50k');
      const h2s = await page.locator('h2.card-title').allTextContents();
      expect(h2s.map((s) => s.trim())).toEqual([
        'Crecimiento',
        'Inflación',
        'Fiscal',
        'Exportaciones',
        'Pobreza',
        'Empleo',
      ]);
    } else if (route.path === '/economia/') {
      const h2s = await page.locator('h2.card-title').allTextContents();
      expect(h2s.map((s) => s.trim())).toEqual(['Actividades', 'Deuda', 'Tributos', 'Finanzas']);
      await expect(page.locator('#eco-chart-actividades svg [aria-label="bar"] rect')).toHaveCount(16);
      await expect(page.locator('#eco-chart-deuda svg [aria-label="rect"] rect').first()).toBeVisible();
      await expect(page.locator('#eco-chart-deuda svg [aria-label="line"] path').first()).toBeVisible();
      await expect(page.locator('#eco-chart-tributos svg')).toBeVisible();
      await expect(page.locator('#eco-chart-finanzas svg')).toBeVisible();
      await assertSubareasEditorial(page, '#economia-subareas', 'Economía');
      const ecoText = await page.evaluate(() => document.body.innerText);
      expect(ecoText).not.toContain('PASIVOS DEL SISTEMA BANCARIO');
    } else if (route.path === '/sectores/') {
      const h2s = await page.locator('h2.card-title').allTextContents();
      expect(h2s.map((s) => s.trim())).toEqual([
        'Hidrocarburos',
        'Minería',
        'Evaporíticos',
        'Agropecuario',
      ]);
      await expect(page.locator('#sec-chart-regalias svg')).toBeVisible();
      await expect(page.locator('#sec-chart-mineria svg')).toBeVisible();
      await expect(page.locator('#sec-chart-litio svg')).toBeVisible();
      await expect(page.locator('#sec-chart-agro svg')).toBeVisible();
      await expect(page.locator('#kpi-sec-regalias')).toContainText('191,4');
      await expect(page.locator('#kpi-sec-mineria')).toContainText('US$ 7.855 M');
      await assertSubareasEditorial(page, '#sectores-subareas', 'Sectores');
    } else if (route.path === '/sociedad/') {
      const h2s = await page.locator('h2.card-title').allTextContents();
      expect(h2s.map((s) => s.trim())).toEqual([
        'Desigualdad',
        'Salarios',
        'Educación',
        'Vacunación',
      ]);
      await expect(page.locator('#soc-chart-desigualdad svg')).toBeVisible();
      await expect(page.locator('#soc-chart-salarios svg')).toBeVisible();
      await expect(page.locator('#soc-chart-educacion svg')).toBeVisible();
      await expect(page.locator('#soc-chart-vacunacion svg')).toBeVisible();
      await assertSubareasEditorial(page, '#sociedad-subareas', 'Sociedad');
    } else if (route.path === '/territorio/') {
      await expect(page.locator('#ter-nota-pib')).toHaveCount(0);
      await expect(page.locator('#ter-map svg path[data-departamento]')).toHaveCount(9);
      await expect(page.getByRole('heading', { name: 'Clasificación' })).toBeVisible();
      await expect(page.getByRole('heading', { name: 'Evolución' })).toBeVisible();
      await expect(page.getByRole('heading', { name: 'Ranking' })).toHaveCount(0);
      await expect(page.locator('#ter-ambito-tabs [role="tab"]')).toHaveCount(6);
      const terText = await page.evaluate(() => document.body.innerText);
      expect(terText).not.toMatch(/no (existe|se publica) pib departamental|ausencia de pib/i);
    } else if (route.path === '/datos/') {
      await expect(page.locator('#datos-catalog-table tbody tr').first()).toBeVisible();
      await expect(page.locator('#kpi-dat-filtrados')).toHaveText('705');
      await expect(page.locator('#kpi-dat-filas')).toHaveText('1.543.766');
      await expect(page.locator('#kpi-dat-subareas')).toHaveText('25');
      await expect(page.locator('#kpi-dat-cobertura')).toHaveText('1957–2030');
      await expect(page.locator('#kpi-dat-cobertura-delta')).toContainText('Observado hasta 2026');
    }

    const fonts = await page.evaluate(async () => {
      await document.fonts.ready;
      return [...document.fonts].filter((f) => f.status === 'loaded').map((f) => f.family);
    });
    expect(
      fonts.some((f) => f.toLowerCase().includes('source serif 4')),
      `Source Serif 4 loaded on ${route.path}`,
    ).toBe(true);
    expect(
      fonts.some((f) => f.toLowerCase().includes('inter')),
      `Inter loaded on ${route.path}`,
    ).toBe(true);

    const activeHref = await page.locator('nav a[aria-current="page"]').textContent();
    expect(activeHref?.trim()).toBe(route.title);

    await assertSingleWordHeadings(page, `${route.path} desktop`);
    const bodyText = await page.evaluate(() => document.body.innerText);
    const leaks = findJargonLeaks(bodyText);
    expect(leaks, `Jargon leaks on ${route.path}: ${leaks.join(', ')}`).toEqual([]);

    await assertNoHorizontalOverflow(page, `${route.path} 1440x900`);
    await assertNoXAxisTickOverlap(page, `${route.path} 1440x900`, 1);
    if (route.path === '/') {
      await assertYAxisLabelClearance(
        page,
        ['chart-pib', 'chart-inflacion', 'chart-fiscal', 'chart-externo', 'chart-pobreza', 'chart-empleo'],
        '/ 1440x900',
        4,
      );
    }

    const slug = route.path === '/' ? 'resumen' : route.path.replace(/\//g, '');
    await page.screenshot({
      path: path.join(SCREENSHOT_DIR, `${slug}-desktop.png`),
      fullPage: true,
    });

    // Mobile viewport check
    await page.setViewportSize({ width: 390, height: 844 });
    await page.waitForTimeout(350);
    await assertNoHorizontalOverflow(page, `${route.path} 390x844`);
    await assertNoXAxisTickOverlap(page, `${route.path} 390x844`, 1);
    if (route.path === '/') {
      await assertYAxisLabelClearance(
        page,
        ['chart-pib', 'chart-inflacion', 'chart-fiscal', 'chart-externo', 'chart-pobreza', 'chart-empleo'],
        '/ 390x844',
        4,
      );
    }

    if (route.path === '/territorio/') {
      const mobileTer = await page.evaluate(() => {
        const ambitoStyle = window.getComputedStyle(document.getElementById('ter-ambito-tabs'));
        const tabsEl = document.querySelector('#ter-tabs .tablist');
        const tabsStyle = window.getComputedStyle(tabsEl);
        const rows = [...document.querySelectorAll('#ter-depto-table tbody tr')];
        const borderTops = rows.slice(1).map((tr) => window.getComputedStyle(tr.cells[0]).borderTopWidth);
        return {
          ambitoScrollbar: ambitoStyle.scrollbarWidth,
          tabsScrollbar: tabsStyle.scrollbarWidth,
          borderTops,
          rowCount: rows.length,
        };
      });
      expect(mobileTer.ambitoScrollbar).toBe('none');
      expect(mobileTer.tabsScrollbar).toBe('none');
      expect(mobileTer.rowCount).toBe(9);
      expect(mobileTer.borderTops).toEqual(['1px', '1px', '1px', '1px', '1px', '1px', '1px', '1px']);
    }

    if (['/', '/economia/', '/sectores/', '/sociedad/', '/territorio/'].includes(route.path)) {
      await page.screenshot({
        path: path.join(SCREENSHOT_DIR, `${slug}-mobile.png`),
        fullPage: true,
      });
    }

    if (route.path === '/' || route.path === '/economia/') {
      await page.setViewportSize({ width: 360, height: 740 });
      await page.waitForTimeout(300);
      await assertNoHorizontalOverflow(page, `${route.path} 360x740`);
      if (route.path === '/') {
        await assertYAxisLabelClearance(
          page,
          ['chart-pib', 'chart-inflacion', 'chart-fiscal', 'chart-externo', 'chart-pobreza', 'chart-empleo'],
          '/ 360x740',
          4,
        );
      } else if (route.path === '/economia/') {
        await assertYAxisTicksNotClipped(page, '#eco-chart-actividades', '/economia/ 360x740', 2);
      }
    }
  }

  expect(guards.consoleErrors, 'Console errors').toEqual([]);
  expect(guards.pageErrors, 'Page errors').toEqual([]);
  expect(guards.externalRequests, 'External requests').toEqual([]);
});

test('/conocimiento/ returns HTTP 404', async ({ request }) => {
  const res = await request.get('/conocimiento/');
  expect(res.status()).toBe(404);
});

test('Territorio 6-ámbito atlas, year slider, La Paz cross-filtering, trend evolution, Municipios sort/pagination, and canonical Transferencias work end-to-end', async ({
  page,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/territorio/', { waitUntil: 'networkidle' });
  await page.waitForTimeout(300);

  await expect(page.locator('#ter-nota-pib')).toHaveCount(0);
  const paths = page.locator('#ter-map svg path[data-departamento]');
  await expect(paths).toHaveCount(9);

  // Verify all 6 ámbitos have >= 2 indicator chips totaling 25 indicators
  const ambitoTabIds = await page
    .locator('#ter-ambito-tabs [role="tab"]')
    .evaluateAll((els) => els.map((e) => e.id));
  expect(ambitoTabIds).toHaveLength(6);

  // Keyboard roving-tabindex focus retention (Ámbito tabs + Indicador chips)
  await page.locator('#ter-ambito-fiscal').focus();
  await page.keyboard.press('ArrowRight');
  await expect(page.locator('#ter-ambito-demografia')).toBeFocused();
  await expect(page.locator('#ter-ambito-demografia')).toHaveAttribute('aria-selected', 'true');
  const densidadChip = page.locator('#ter-chip-densidad');
  await densidadChip.focus();
  await page.keyboard.press('Enter');
  await expect(densidadChip).toBeFocused();
  await expect(densidadChip).toHaveAttribute('aria-pressed', 'true');

  let totalChips = 0;
  for (const id of ambitoTabIds) {
    await page.locator(`#${id}`).click();
    const chipCount = await page.locator('#ter-metric-chips .chip').count();
    expect(chipCount, `Indicator count in ${id}`).toBeGreaterThanOrEqual(2);
    totalChips += chipCount;
  }
  expect(totalChips).toBe(25);

  // Fiscal -> Regalías (6/9 bars + "No percibe")
  await page.locator('#ter-ambito-tabs').getByRole('tab', { name: 'Fiscal' }).click();
  await page.locator('#ter-metric-chips').getByRole('button', { name: 'Regalías' }).click();
  await expect(page.locator('#ter-bar-chart svg [aria-label="bar"] rect')).toHaveCount(6);
  await expect(page.locator('#ter-map .choropleth-legend')).toContainText('No percibe');

  // Educación -> Abandono (gap break across missing 2020)
  await page.locator('#ter-ambito-tabs').getByRole('tab', { name: 'Educación' }).click();
  await page.locator('#ter-metric-chips').getByRole('button', { name: 'Abandono' }).click();
  await page.waitForTimeout(200);
  const gapInfo = await page.evaluate(() => {
    const linePaths = [...document.querySelectorAll('#ter-trend-chart svg g[aria-label="line"] path')];
    const mCounts = linePaths.reduce((acc, p) => acc + ((p.getAttribute('d') || '').match(/M/g) || []).length, 0);
    return { pathCount: linePaths.length, mCounts };
  });
  expect(gapInfo.mCounts, 'Abandono line should break across 2020').toBeGreaterThanOrEqual(2);
  await assertNoXAxisTickOverlap(page, 'territorio Abandono desktop', 1);

  // Vivienda -> Carencias year slider mutates map fill colors & year output
  await page.locator('#ter-ambito-tabs').getByRole('tab', { name: 'Vivienda' }).click();
  await page.locator('#ter-metric-chips').getByRole('button', { name: 'Carencias' }).click();
  const yrBefore = await page.locator('#ter-year-output').textContent();
  const fillsBefore = await page
    .locator('#ter-map svg path[data-departamento]')
    .evaluateAll((els) => els.map((e) => e.getAttribute('fill')));
  await page.locator('#ter-year-slider').evaluate((el) => {
    el.value = '0';
    el.dispatchEvent(new Event('input', { bubbles: true }));
  });
  const yrAfter = await page.locator('#ter-year-output').textContent();
  const fillsAfter = await page
    .locator('#ter-map svg path[data-departamento]')
    .evaluateAll((els) => els.map((e) => e.getAttribute('fill')));
  expect(yrAfter).not.toBe(yrBefore);
  expect(fillsAfter).not.toEqual(fillsBefore);

  // Demografía -> Población + keyboard select La Paz (02) cross-filtering
  await page.locator('#ter-ambito-tabs').getByRole('tab', { name: 'Demografía' }).click();
  await page.locator('#ter-metric-chips').getByRole('button', { name: 'Población' }).click();
  await page.waitForTimeout(200);
  const lp = page.locator('#ter-map svg path[data-departamento="La Paz"]');
  await lp.focus();
  await page.keyboard.press('Enter');
  await expect(lp).toHaveAttribute('aria-pressed', 'true');
  await expect(page.locator('#ter-selected-bar')).toBeVisible();
  await expect(page.locator('#ter-selected-info')).toContainText('La Paz');
  await expect(page.locator('#ter-trend-reset')).toBeVisible();
  await expect(page.locator('#ter-trend-meta')).toContainText('La Paz');
  expect(page.url()).toContain('depto=02');
  await assertNoXAxisTickOverlap(page, 'territorio La Paz desktop', 1);

  await page.screenshot({
    path: path.join(SCREENSHOT_DIR, 'territorio-lapaz-desktop.png'),
    fullPage: false,
  });

  // Verify Municipios, Transferencias, and Ciudades filtered to La Paz
  await page.getByRole('tab', { name: 'Municipios' }).click();
  await expect(page.locator('#ter-muni-count')).toHaveText('87 municipios');
  await page.getByRole('tab', { name: 'Transferencias' }).click();
  await expect(page.locator('#ter-transf-table tbody tr')).toHaveCount(87);
  await page.getByRole('tab', { name: 'Ciudades' }).click();
  await expect(page.locator('#ter-ciudades-table tbody tr')).toHaveCount(2);
  const lpCities = await page.locator('#ter-ciudades-table tbody tr td:first-child').allTextContents();
  expect(lpCities.sort()).toEqual(['El Alto', 'La Paz']);

  // Reset to Nacional -> 343 / 336 / 10
  await page.locator('#ter-reset-depto').click();
  await expect(page.locator('#ter-selected-bar')).toBeHidden();
  await expect(page.locator('#ter-ciudades-table tbody tr')).toHaveCount(10);
  await page.getByRole('tab', { name: 'Transferencias' }).click();
  await expect(page.locator('#ter-transf-table tbody tr')).toHaveCount(336);
  const transfNames = await page
    .locator('#ter-transf-table tbody tr td:first-child')
    .allTextContents();
  expect(transfNames).toContain('La Paz');
  expect(transfNames).toContain('La Guardia');
  expect(transfNames).toContain('San Ignacio de Velasco');
  expect(transfNames).not.toContain('Paz');
  expect(transfNames).not.toContain('Guardia');

  // Municipios global sort across ALL 343 rows + pagination + search
  await page.getByRole('tab', { name: 'Municipios' }).click();
  await expect(page.locator('#ter-muni-table caption')).toContainText('Mostrando 1–50 de 343');
  await expect(page.locator('#ter-muni-table tbody tr').first()).toContainText('Santa Cruz de la Sierra');
  await page.locator('#ter-muni-table th').nth(2).locator('.sort-btn').click();
  await expect(page.locator('#ter-muni-table tbody tr').first()).toContainText('Yunguyo del Litoral');
  await expect(page.locator('#ter-muni-table tbody tr').first()).toContainText('875');
  await page.locator('#ter-muni-pagination').getByRole('button', { name: 'Siguiente' }).click();
  await expect(page.locator('#ter-muni-table caption')).toContainText('Mostrando 51–100 de 343');
  await page.locator('#ter-muni-search').fill('Azurduy');
  await expect(page.locator('#ter-muni-table tbody tr').first()).toContainText('Azurduy');
  await expect(page.locator('#ter-muni-count')).toHaveText('1 municipio');

  const leaks = findJargonLeaks(await page.evaluate(() => document.body.innerText));
  expect(leaks).toEqual([]);
  expect(guards.consoleErrors).toEqual([]);
  expect(guards.pageErrors).toEqual([]);
  expect(guards.externalRequests).toEqual([]);
});

test('Buscar native dialog uses domain badges only (zero Estándar/Contable), finds canonical entities, passes jargon scan, and recovers from fetch error', async ({
  page,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/', { waitUntil: 'networkidle' });

  await page.keyboard.press('Control+k');
  const dialog = page.locator('#editorial-search-dialog');
  await expect(dialog).toBeVisible();

  const defaultText = await dialog.innerText();
  expect(defaultText).not.toMatch(/\b(Estándar|Contable)\b/i);
  const overscroll = await page.evaluate(() => ({
    dialog: window.getComputedStyle(document.getElementById('editorial-search-dialog')).overscrollBehavior,
    results: window.getComputedStyle(document.getElementById('editorial-search-results')).overscrollBehavior,
  }));
  expect(overscroll.dialog).toBe('contain');
  expect(overscroll.results).toBe('contain');

  const input = page.locator('#editorial-search-input');
  for (const term of ['Azurduy', 'Padilla', 'Yunguyo', 'quinua', 'Kereimba']) {
    await input.fill(term);
    await expect(page.locator('#editorial-search-results .search-result-link').first()).toBeVisible();
    const resultsText = await page.locator('#editorial-search-results').innerText();
    expect(resultsText, `Search results for "${term}"`).toMatch(new RegExp(term, 'i'));
    const dlgText = await dialog.innerText();
    expect(dlgText, `No Estándar/Contable badge for "${term}"`).not.toMatch(/\b(Estándar|Contable)\b/i);
    expect(findJargonLeaks(dlgText), `Search jargon for "${term}"`).toEqual([]);
    if (term === 'Azurduy') expect(dlgText).not.toContain('()');
    if (term === 'Kereimba') {
      expect(resultsText).toContain('(Autonomía Indígena Kereimba Iyaambae)');
      expect(resultsText).not.toContain('AIOC Kereimba');
    }
    if (term === 'quinua') {
      await page.screenshot({
        path: path.join(SCREENSHOT_DIR, 'buscar-dialog-desktop.png'),
        fullPage: false,
      });
    }
  }

  await page.keyboard.press('Escape');
  await expect(dialog).toBeHidden();
  expect(guards.consoleErrors).toEqual([]);
  expect(guards.pageErrors).toEqual([]);
  expect(guards.externalRequests).toEqual([]);

  // Fetch error + Reintentar recovery
  await page.route('**/data/search-index.json', (route) =>
    route.fulfill({ status: 500, contentType: 'text/plain', body: 'Error interno' }),
  );
  await page.goto('/', { waitUntil: 'networkidle' });
  await page.locator('[data-search-open]').first().click();
  await expect(dialog).toBeVisible();
  await expect(dialog).toContainText('No se pudo cargar el índice de búsqueda.');
  await expect(dialog).not.toContainText('Sin coincidencias');
  await page.unroute('**/data/search-index.json');
  await dialog.getByRole('button', { name: 'Reintentar' }).click();
  await page.locator('#editorial-search-input').fill('quinua');
  await expect(page.locator('#editorial-search-results')).toContainText(/quinua/i);
});

test('Catálogo removes Estándar/Contable/Tipo, exposes Frecuencia and Unidad, updates domain KPIs, and sorts globally across 705 cuadros', async ({
  page,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/datos/', { waitUntil: 'networkidle' });
  await expect(page.locator('#datos-catalog-table tbody tr')).toHaveCount(50);

  await expect(page.locator('#filter-tipo')).toHaveCount(0);
  const catalogHeaders = await page.locator('#datos-catalog-table thead th').allTextContents();
  expect(catalogHeaders.map((h) => h.replace(/[↕▲▼]/g, '').trim())).toEqual([
    'Título',
    'Área',
    'Subárea',
    'Territorio',
    'Frecuencia',
    'Periodo',
    'Filas',
  ]);
  expect(await page.locator('#datos-catalog-table tbody tr .cell-sub').first().isVisible()).toBe(true);
  const catalogText = await page.locator('#datos-catalog-view').innerText();
  expect(catalogText).not.toMatch(/\b(Estándar|Contable)\b/i);
  expect(findJargonLeaks(catalogText)).toEqual([]);

  // Filter by Área -> KPIs update; Limpiar restores
  await page.locator('#filter-area').selectOption('sectorial');
  await expect(page.locator('#kpi-dat-filtrados')).toHaveText('69');
  await expect(page.locator('#kpi-dat-subareas')).toHaveText('9');
  await page.locator('#filter-reset').click();
  await expect(page.locator('#kpi-dat-filtrados')).toHaveText('705');
  await expect(page.locator('#kpi-dat-filas')).toHaveText('1.543.766');
  await expect(page.locator('#kpi-dat-subareas')).toHaveText('25');

  // Sort globally by Filas descending -> 91.125
  const filasSort = page.locator('#datos-catalog-table th').last().locator('.sort-btn');
  await filasSort.click();
  await filasSort.click();
  await expect(page.locator('#datos-catalog-table tbody tr').first()).toContainText('91.125');

  expect(guards.consoleErrors).toEqual([]);
  expect(guards.pageErrors).toEqual([]);
  expect(guards.externalRequests).toEqual([]);
});

test('Datos integrated viewer verifies ?c= redirect, single-scroll layout, 3 downloads incl. CSV filtrado, empty-column hiding, Serie labels, hierarchy indentation, ###### fix, tick non-overlap, and all accounting regressions', async ({
  page,
  request,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);
  await page.setViewportSize({ width: 1440, height: 900 });

  // (a) ?c=c03060101 normalizes via history.replaceState to ?cuadro=c03060101
  await page.goto('/datos/?c=c03060101', { waitUntil: 'networkidle' });
  await expect.poll(() => page.url()).toContain('?cuadro=c03060101');
  expect(page.url()).not.toContain('?c=');

  // Integrated single-scroll sections: NO #viewer-tabs, NO role="tab", NO "Cargando balance..."
  await expect(page.locator('#viewer-tabs')).toHaveCount(0);
  await expect(page.locator('#datos-viewer-view [role="tab"]')).toHaveCount(0);
  await expect(page.locator('#viewer-section-grafico')).toBeVisible();
  await expect(page.locator('#viewer-section-balance')).toBeHidden();
  await expect(page.locator('#viewer-section-tabla')).toBeVisible();
  await expect(page.locator('#viewer-section-notas')).toBeVisible();
  await expect(page.locator('#heading-viewer-tabla')).toHaveText('Tabla');
  expect(await page.evaluate(() => document.body.textContent || '')).not.toContain('Cargando balance...');

  // Pills omit Estándar/Contable and show Unidad/Anual
  const metaText = await page.locator('#viewer-meta-row').innerText();
  expect(metaText).not.toMatch(/\b(Estándar|Contable)\b/i);
  expect(metaText).toContain('Anual');
  expect(metaText).toContain('Unidad según serie');

  // Serie translated in BOTH <select> and table cells, with ample desktop width (zero truncation)
  const serieSel = page.locator('#viewer-extra-dims select[data-dim-key="serie"]');
  await expect(serieSel.locator('option[value="2"]')).toHaveText(
    'Serie 2 (2016–2025, canasta 2015–2016)',
  );
  const serieMetrics = await serieSel.evaluate((el) => {
    const cs = window.getComputedStyle(el);
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    ctx.font = `${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
    const text = el.selectedOptions[0]?.textContent || '';
    const textWidth = ctx.measureText(text).width;
    return {
      text,
      clientWidth: el.clientWidth,
      textWidth: Number(textWidth.toFixed(1)),
      clearance: Number((el.clientWidth - textWidth).toFixed(1)),
    };
  });
  expect(
    serieMetrics.clearance,
    `Serie select clearance too tight: ${JSON.stringify(serieMetrics)}`,
  ).toBeGreaterThanOrEqual(32);
  await expect(page.locator('#viewer-table-host tbody tr').first()).toContainText(
    'Serie 2 (2016–2025, canasta 2015–2016)',
  );

  // Auto-hide empty — columns on c03060101 default (serie=2, area=__EMPTY__)
  const c03Headers = (await page.locator('#viewer-table-host thead th').allTextContents()).map((h) =>
    h.replace(/[↕▲▼]/g, '').trim(),
  );
  expect(c03Headers).toEqual(['Serie', 'Año', 'Concepto', 'Valor']);

  // Hierarchy indentation (>12px on nested nivel=2 rows) + bold 1px top-ruled total rows
  const flatHier = await page.evaluate(() => {
    const trs = [...document.querySelectorAll('#viewer-table-host tbody tr')];
    const pads = trs.map((tr) => parseFloat(window.getComputedStyle(tr.cells[2]).paddingInlineStart));
    const totalTr = document.querySelector('#viewer-table-host tbody tr.is-total td');
    return {
      maxPad: Math.max(...pads),
      minPad: Math.min(...pads),
      totalWeight: totalTr ? window.getComputedStyle(totalTr).fontWeight : '',
      totalBorderTop: totalTr ? window.getComputedStyle(totalTr).borderTopWidth : '',
    };
  });
  expect(flatHier.maxPad).toBeGreaterThan(12);
  expect(Number(flatHier.totalWeight)).toBeGreaterThanOrEqual(600);
  expect(flatHier.totalBorderTop).toBe('1px');

  // Tick non-overlap on viewer chart at desktop + mobile
  await assertNoXAxisTickOverlap(page, 'datos c03060101 1440x900', 1);

  // CSV filtrado live Blob download (70 rows, 4 visible non-empty cols, UTF-8 no BOM, LF only)
  const [download] = await Promise.all([
    page.waitForEvent('download'),
    page.locator('#viewer-dl-filtered').click(),
  ]);
  expect(download.suggestedFilename()).toBe('datos-filtrado.csv');
  const dlBuf = await readDownloadBuffer(download);
  expect(dlBuf.subarray(0, 3).equals(Buffer.from([0xef, 0xbb, 0xbf]))).toBe(false);
  const dlText = dlBuf.toString('utf8');
  expect(dlText.includes('\r')).toBe(false);
  expect(dlText.endsWith('\n')).toBe(true);
  const dlLines = dlText.trimEnd().split('\n');
  expect(dlLines[0]).toBe('Serie,Año,Concepto,Valor');
  expect(dlLines.length).toBe(71); // 1 header + 70 filtered rows

  // Full CSV + Parquet downloads
  const csvHref = await page.locator('#viewer-dl-csv').getAttribute('href');
  const pqHref = await page.locator('#viewer-dl-parquet').getAttribute('href');
  const csvRes = await request.get(csvHref);
  expect(csvRes.status()).toBe(200);
  expect((await csvRes.text()).includes('\r')).toBe(false);
  const pqRes = await request.get(pqHref);
  expect(pqRes.status()).toBe(200);
  expect((await pqRes.body()).subarray(0, 4).toString('ascii')).toBe('PAR1');

  // Filter Concepto = Incidencia de pobreza (%) + Área = Todas -> zero " · Rural" / leading "· "
  const conceptoSel = page.locator('#viewer-extra-dims select[data-dim-key="concepto"]');
  await conceptoSel.selectOption({ label: 'Incidencia de pobreza (%)' });
  await page.locator('#viewer-extra-dims select[data-dim-key="area_geografica"]').selectOption('');
  await expect(page.locator('#viewer-chart-note')).toContainText('exactas');
  const chartSvgText = await page.locator('#viewer-chart-host').innerText();
  expect(chartSvgText || '').not.toMatch(/\banio\b/i);
  expect(chartSvgText || '').not.toMatch(/^\s*·\s*Rural|\s+·\s+Rural/i);

  // Screenshot of c03060101 default (Serie 2, Nacional)
  await page.locator('#viewer-extra-dims select[data-dim-key="area_geografica"]').selectOption('__EMPTY__');
  await expect(page.locator('#viewer-table-host td[data-value="44.7"]').first()).toBeVisible();
  await conceptoSel.selectOption('');
  await page.waitForTimeout(150);
  await page.screenshot({
    path: path.join(SCREENSHOT_DIR, 'datos-estandar-desktop.png'),
    fullPage: true,
  });

  // Totals toggle 510 -> 361 -> 510
  await serieSel.selectOption('');
  await page.locator('#viewer-extra-dims select[data-dim-key="area_geografica"]').selectOption('');
  await expect(page.locator('#viewer-table-pagination')).toContainText('510 registros');
  await page.locator('#viewer-show-totals').uncheck();
  await expect(page.locator('#viewer-table-pagination')).toContainText('361 registros');
  await expect(page.locator('#viewer-table-host tbody tr.is-total')).toHaveCount(0);
  await page.locator('#viewer-show-totals').check();
  await expect(page.locator('#viewer-table-pagination')).toContainText('510 registros');

  await assertSingleWordHeadings(page, 'datos c03060101');
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);

  // (b) c01030806 maps '######' -> 'Sin especificar'
  await page.goto('/datos/?cuadro=c01030806', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-table-host')).toContainText('Sin especificar');
  expect(await page.locator('#datos-viewer-view').innerText()).not.toContain('######');

  // (c) Largest 91k-row cuadro c01030805 — Balance + Registros both visible + Beni 7,89 & 117,45
  await page.goto('/datos/?cuadro=c01030805', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-table-select-wrap')).toBeVisible();
  await expect(page.locator('#viewer-section-balance')).toBeVisible();
  await expect(page.locator('#heading-viewer-tabla')).toHaveText('Registros');
  await expect(page.locator('#viewer-balance-host table')).toBeVisible({ timeout: 20_000 });
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);

  await page.locator('#viewer-extra-dims select[data-dim-key="departamento"]').selectOption('beni');
  await expect(page.locator('#viewer-balance-host td[data-value="7.89"]')).toHaveText('7,89');

  await page.locator('#viewer-extra-dims select[data-dim-key="departamento"]').selectOption('total');
  await expect(page.locator('#viewer-table-host tbody tr')).toHaveCount(100);
  await expect(page.locator('#viewer-table-pagination')).toContainText('Página 1 de 3');
  await page.locator('#viewer-table-pagination').getByRole('button', { name: 'Siguiente' }).click();
  await expect(page.locator('#viewer-table-pagination')).toContainText('Página 2 de 3');

  await page.locator('#viewer-table-select').selectOption('1');
  await expect(page.locator('#viewer-balance-host table')).toBeVisible({ timeout: 20_000 });
  await page.locator('#viewer-extra-dims select[data-dim-key="departamento"]').selectOption('beni');
  await expect(page.locator('#viewer-balance-host td[data-value="117.45"]')).toHaveText('117,45');
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);

  // (d) c01030301 flujo_caja (41.924,6)
  await page.goto('/datos/?cuadro=c01030301', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-freq-select')).toHaveValue('anual');
  await expect(page.locator('#viewer-balance-host td[data-value="41924.6"]')).toHaveText('41.924,6');
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);

  // (e) c01020301 mensual (table 1 -> 5.507,9)
  await page.goto('/datos/?cuadro=c01020301', { waitUntil: 'networkidle' });
  await page.locator('#viewer-table-select').selectOption('1');
  await expect(page.locator('#viewer-freq-select')).toHaveValue('anual');
  await expect(page.locator('#viewer-balance-host td[data-value="5507.9"]')).toHaveText('5.507,9');
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);

  // (f) c01040302 encaje_legal (biweekly dates)
  await page.goto('/datos/?cuadro=c01040302', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-balance-host thead')).toContainText('2025-12-16');
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);

  // (g) c03060401 por_departamento (12 chronological headers)
  await page.goto('/datos/?cuadro=c03060401', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);
  const headers30604 = await page.locator('#viewer-balance-host thead th').allTextContents();
  expect(headers30604.slice(1)).toEqual([
    '2006 (Nov-Dic 2006)',
    '2007 (Nov-Dic 2007)',
    '2008 (Nov-Dic 2008)',
    '2009 (Nov-Dic 2009)',
    '2011 (Nov-Dic 2011)',
    '2012 (Oct-Nov 2012)',
    '2013 (Oct-Nov 2013)',
    '2014 (Oct-Nov 2014)',
    '2015 (Oct-Nov 2015)',
    '2016 (Nov-Dic 2016)',
    '2017 (Nov-Dic 2017)',
    '2018 (Nov-Dic 2018)',
  ]);

  // (h) c01030801 (9 departments)
  await page.goto('/datos/?cuadro=c01030801', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-chart-note')).toContainText('9 departamentos');

  // (i) c01060303 table 2 estado_resultados ((−) minus sign)
  await page.goto('/datos/?cuadro=c01060303', { waitUntil: 'networkidle' });
  await page.locator('#viewer-table-select').selectOption('2');
  await expect(page.locator('#viewer-balance-host table')).toBeVisible();
  expect(await page.locator('#viewer-balance-host').innerText()).toContain('(−)');
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);

  // (j) c01030101 Balance indentation & total/subtotal hierarchy
  await page.goto('/datos/?cuadro=c01030101', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-balance-host table')).toBeVisible();
  const c0103Hier = await page.evaluate(() => {
    const byName = (lbl) =>
      [...document.querySelectorAll('#viewer-balance-host tbody tr')].find(
        (tr) => tr.cells[0]?.textContent?.trim() === lbl,
      );
    const tot = byName('Ingresos totales');
    const corr = byName('Ingresos corrientes');
    const trib = byName('Ingresos tributarios');
    return {
      totClass: tot?.className || '',
      corrClass: corr?.className || '',
      totPad: tot ? parseFloat(getComputedStyle(tot.cells[0]).paddingInlineStart) : 0,
      corrPad: corr ? parseFloat(getComputedStyle(corr.cells[0]).paddingInlineStart) : 0,
      tribPad: trib ? parseFloat(getComputedStyle(trib.cells[0]).paddingInlineStart) : 0,
    };
  });
  expect(c0103Hier.totClass).toContain('is-total');
  expect(c0103Hier.corrClass).toContain('is-subtotal');
  expect(c0103Hier.corrPad).toBeGreaterThan(c0103Hier.totPad);
  expect(c0103Hier.tribPad).toBeGreaterThan(c0103Hier.corrPad);

  // (k) Multi-table accounting balance c01060202 (15 tables, Balance + Registros + CSV filtrado + ticks)
  await page.goto('/datos/?cuadro=c01060202', { waitUntil: 'networkidle' });
  expect(await page.locator('#viewer-table-select option').count()).toBe(15);
  await expect(page.locator('#viewer-balance-host table')).toBeVisible();
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);
  await expect(page.locator('#viewer-balance-host')).not.toContainText('1 periodos');
  await expect(page.locator('#viewer-section-grafico')).toBeVisible();
  await expect(page.locator('#viewer-section-balance')).toBeVisible();
  await expect(page.locator('#viewer-section-tabla')).toBeVisible();
  await expect(page.locator('#viewer-section-notas')).toBeVisible();

  const balHier = await page.evaluate(() => {
    const trs = [...document.querySelectorAll('#viewer-balance-host tbody tr')];
    const pads = trs.map((tr) => parseFloat(getComputedStyle(tr.cells[0]).paddingInlineStart));
    const tot = document.querySelector('#viewer-balance-host tbody tr.is-total td');
    const sub = document.querySelector('#viewer-balance-host tbody tr.is-subtotal td');
    return {
      maxPad: Math.max(...pads),
      totWeight: tot ? Number(getComputedStyle(tot).fontWeight) : 0,
      totBorder: tot ? getComputedStyle(tot).borderTopWidth : '',
      subWeight: sub ? Number(getComputedStyle(sub).fontWeight) : 0,
      subBorder: sub ? getComputedStyle(sub).borderTopWidth : '',
    };
  });
  expect(balHier.maxPad).toBeGreaterThan(20);
  expect(balHier.totWeight).toBeGreaterThanOrEqual(600);
  expect(balHier.totBorder).toBe('1px');
  expect(balHier.subWeight).toBeGreaterThanOrEqual(600);
  expect(balHier.subBorder).toBe('1px');

  const ahorroRow = page
    .locator('#viewer-balance-host tbody tr')
    .filter({ hasText: 'Obligaciones con el público por cuentas de ahorro' });
  await expect(ahorroRow).toHaveCount(1);
  const ahorroClass = (await ahorroRow.getAttribute('class')) || '';
  expect(ahorroClass).not.toContain('is-subtotal');
  expect(ahorroClass).not.toContain('is-total');

  await assertSingleWordHeadings(page, 'datos c01060202');
  await assertNoXAxisTickOverlap(page, 'datos c01060202 1440x900', 1);
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);

  const [balDl] = await Promise.all([
    page.waitForEvent('download'),
    page.locator('#viewer-dl-filtered').click(),
  ]);
  expect(balDl.suggestedFilename()).toBe('situacion_patrimonial_1998_1999-filtrado.csv');
  const balCsvText = (await readDownloadBuffer(balDl)).toString('utf8');
  expect(balCsvText.startsWith('Partida,')).toBe(true);
  expect(balCsvText.includes('\r')).toBe(false);

  await page.screenshot({
    path: path.join(SCREENSHOT_DIR, 'datos-contable-desktop.png'),
    fullPage: true,
  });

  await page.setViewportSize({ width: 390, height: 844 });
  await page.waitForTimeout(250);
  await assertNoXAxisTickOverlap(page, 'datos c01060202 390x844', 1);
  await assertNoHorizontalOverflow(page, 'datos c01060202 390x844');

  // (k2) Single-term identity child nesting regression: c01030203/operaciones
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/datos/?cuadro=c01030203', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-balance-host table')).toBeVisible();
  const c01030203Nest = await page.evaluate(() => {
    const trs = [...document.querySelectorAll('#viewer-balance-host tbody tr')];
    const byName = (lbl) => trs.find((tr) => tr.cells[0]?.textContent?.trim() === lbl);
    const top = byName('Superávit (déficit) global');
    const parent = byName('Transferencias de capital otorgadas');
    const child = byName('Transferencias de capital a el resto del gobierno central');
    return {
      topPad: top ? parseFloat(getComputedStyle(top.cells[0]).paddingInlineStart) : null,
      parentPad: parent ? parseFloat(getComputedStyle(parent.cells[0]).paddingInlineStart) : null,
      childPad: child ? parseFloat(getComputedStyle(child.cells[0]).paddingInlineStart) : null,
    };
  });
  expect(c01030203Nest.topPad).not.toBeNull();
  expect(c01030203Nest.parentPad).toBeGreaterThan(c01030203Nest.topPad);
  expect(c01030203Nest.childPad).toBeGreaterThan(c01030203Nest.parentPad);

  // (l) Revision notice cuadro c01060802 + mobile viewer screenshot
  await page.goto('/datos/?cuadro=c01060802', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-revision-callout')).toBeVisible();
  await expect(page.locator('#viewer-revision-callout')).toContainText('revisión de fuente');
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);

  await page.setViewportSize({ width: 390, height: 844 });
  await page.waitForTimeout(250);
  await assertNoHorizontalOverflow(page, 'datos c01060802 390x844');
  await assertNoXAxisTickOverlap(page, 'datos c01060802 390x844', 1);
  await page.screenshot({
    path: path.join(SCREENSHOT_DIR, 'datos-mobile.png'),
    fullPage: false,
  });

  expect(guards.consoleErrors).toEqual([]);
  expect(guards.pageErrors).toEqual([]);
  expect(guards.externalRequests).toEqual([]);
});
