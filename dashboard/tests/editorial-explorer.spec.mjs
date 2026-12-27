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
  { name: 'cuadro code', re: /\bc\d{8}\b/i },
  { name: 'snake_case', re: /\b[a-z]+_[a-z]+\b/ },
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
      const style = window.getComputedStyle(el);
      if (style.display === 'none' || style.visibility === 'hidden' || el.hidden) continue;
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

test.beforeAll(() => {
  fs.mkdirSync(SCREENSHOT_DIR, { recursive: true });
});

test('all 6 routes return HTTP 200 with zero errors, zero external requests, bundled fonts, single-word headings, and zero jargon (desktop & mobile)', async ({
  page,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);

  for (const route of ROUTES) {
    await page.setViewportSize({ width: 1440, height: 900 });
    const res = await page.goto(route.path, { waitUntil: 'networkidle' });
    expect(res?.status(), `HTTP status for ${route.path}`).toBe(200);
    await page.waitForTimeout(350);

    // Wait for charts/tables to render on data-heavy views
    if (route.path === '/') {
      await expect(page.locator('#chart-pib svg')).toBeVisible();
      await expect(page.locator('#chart-empleo svg')).toBeVisible();
    } else if (route.path === '/territorio/') {
      await expect(page.locator('#ter-map svg path[data-departamento]')).toHaveCount(9);
    } else if (route.path === '/datos/') {
      await expect(page.locator('#datos-catalog-table tbody tr').first()).toBeVisible();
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

    if (route.path === '/' || route.path === '/territorio/' || route.path === '/datos/') {
      const slug = route.path === '/' ? 'resumen' : route.path.replace(/\//g, '');
      await page.screenshot({
        path: path.join(SCREENSHOT_DIR, `${slug}-desktop.png`),
        fullPage: true,
      });
    }

    // Mobile viewport check
    await page.setViewportSize({ width: 390, height: 844 });
    await page.waitForTimeout(200);
    await assertNoHorizontalOverflow(page, `${route.path} 390x844`);

    if (route.path === '/' || route.path === '/territorio/') {
      const slug = route.path === '/' ? 'resumen' : route.path.replace(/\//g, '');
      await page.screenshot({
        path: path.join(SCREENSHOT_DIR, `${slug}-mobile.png`),
        fullPage: false,
      });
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

test('Territorio choropleth renders 9 accessible keyboard departments and supports municipal/city tabs', async ({
  page,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/territorio/', { waitUntil: 'networkidle' });

  const paths = page.locator('#ter-map svg path[data-departamento]');
  await expect(paths).toHaveCount(9);

  // Keyboard selection test on La Paz
  const lp = page.locator('#ter-map svg path[data-departamento="La Paz"]');
  await lp.focus();
  await page.keyboard.press('Enter');
  await expect(lp).toHaveAttribute('aria-pressed', 'true');
  await expect(page.locator('#ter-selected-info')).toBeVisible();

  // Switch metric chip
  await page.locator('#ter-metric-chips').getByRole('button', { name: 'Desarrollo' }).click();
  await expect(page.locator('#ter-map-source-link')).toHaveAttribute('href', /c03060502/);

  // Municipios tab & search (cross-filtered to La Paz by keyboard map selection)
  await page.getByRole('tab', { name: 'Municipios' }).click();
  await page.locator('#ter-muni-search').fill('El Alto');
  await expect(page.locator('#ter-muni-table tbody tr').first()).toContainText('El Alto');
  await page.locator('#ter-muni-depto').selectOption('');
  await page.locator('#ter-muni-search').fill('Azurduy');
  await expect(page.locator('#ter-muni-table tbody tr').first()).toContainText('Azurduy');

  // Ciudades tab
  await page.getByRole('tab', { name: 'Ciudades' }).click();
  await expect(page.locator('#ter-ciudades-table tbody tr')).toHaveCount(10);

  const leaks = findJargonLeaks(await page.evaluate(() => document.body.innerText));
  expect(leaks).toEqual([]);
  expect(guards.consoleErrors).toEqual([]);
  expect(guards.pageErrors).toEqual([]);
  expect(guards.externalRequests).toEqual([]);
});

test('Buscar native dialog opens via keyboard, has overscroll-behavior: contain, finds municipality & series, passes jargon scan, and closes on Escape', async ({
  page,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);
  await page.goto('/', { waitUntil: 'networkidle' });

  await page.keyboard.press('Control+k');
  const dialog = page.locator('#editorial-search-dialog');
  await expect(dialog).toBeVisible();

  const overscroll = await page.evaluate(() => ({
    dialog: window.getComputedStyle(document.getElementById('editorial-search-dialog')).overscrollBehavior,
    results: window.getComputedStyle(document.getElementById('editorial-search-results')).overscrollBehavior,
  }));
  expect(overscroll.dialog).toBe('contain');
  expect(overscroll.results).toBe('contain');

  const input = page.locator('#editorial-search-input');
  await input.fill('Azurduy');
  await expect(page.locator('#editorial-search-results .search-result-link').first()).toBeVisible();
  const azText = await dialog.innerText();
  expect(findJargonLeaks(azText)).toEqual([]);

  await input.fill('quinua');
  await expect(page.locator('#editorial-search-results .search-result-link').first()).toBeVisible();
  const qText = await dialog.innerText();
  expect(findJargonLeaks(qText)).toEqual([]);

  await page.keyboard.press('Escape');
  await expect(dialog).toBeHidden();

  expect(guards.consoleErrors).toEqual([]);
  expect(guards.pageErrors).toEqual([]);
  expect(guards.externalRequests).toEqual([]);
});

test('Datos dual visor handles standard (c03060101), largest 91k-row (c01030805), multi-table accounting (c01060202), revision notice (c01060802), and dual CSV/Parquet downloads', async ({
  page,
  request,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);

  // (a) Standard hierarchical cuadro c03060101
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/datos/?cuadro=c03060101', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-chart-host svg[viewBox]').first()).toBeVisible();
  await expect(page.locator('#viewer-totales-wrap')).toBeVisible();
  await assertSingleWordHeadings(page, 'datos c03060101');
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);

  // Verify live CSV + Parquet downloads
  const csvHref = await page.locator('#viewer-dl-csv').getAttribute('href');
  const pqHref = await page.locator('#viewer-dl-parquet').getAttribute('href');
  const csvRes = await request.get(csvHref);
  expect(csvRes.status()).toBe(200);
  const csvText = await csvRes.text();
  expect(csvText.length).toBeGreaterThan(100);
  expect(csvText.includes('\r')).toBe(false);

  const pqRes = await request.get(pqHref);
  expect(pqRes.status()).toBe(200);
  const pqBuf = await pqRes.body();
  expect(pqBuf.subarray(0, 4).toString('ascii')).toBe('PAR1');

  // Toggle totals off & inspect Tabla tab
  await page.getByRole('tab', { name: 'Tabla' }).click();
  await expect(page.locator('#viewer-table-host tbody tr').first()).toBeVisible();
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);
  await page.screenshot({
    path: path.join(SCREENSHOT_DIR, 'datos-estandar-desktop.png'),
    fullPage: false,
  });

  // (b) Largest 91k-row cuadro c01030805 — verify pagination speed & clean text
  await page.goto('/datos/?cuadro=c01030805', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-table-select-wrap')).toBeVisible();
  await expect(page.locator('#viewer-balance-host table')).toBeVisible({ timeout: 20_000 });
  await page.getByRole('tab', { name: 'Tabla' }).click();
  await expect(page.locator('#viewer-table-host tbody tr')).toHaveCount(100);
  await expect(page.locator('#viewer-table-pagination')).toContainText('Página 1 de');
  await page.locator('#viewer-table-pagination').getByRole('button', { name: 'Siguiente' }).click();
  await expect(page.locator('#viewer-table-pagination')).toContainText('Página 2 de');
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);
  await assertNoHorizontalOverflow(page, 'datos c01030805 1440x900');

  // (c) Multi-table accounting model cuadro c01060202
  await page.goto('/datos/?cuadro=c01060202', { waitUntil: 'networkidle' });
  const optCount = await page.locator('#viewer-table-select option').count();
  expect(optCount).toBe(15);
  await expect(page.locator('#viewer-balance-host table')).toBeVisible();
  await assertSingleWordHeadings(page, 'datos c01060202');
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);
  await page.screenshot({
    path: path.join(SCREENSHOT_DIR, 'datos-contable-desktop.png'),
    fullPage: false,
  });

  // Switch table inside multi-table selector
  await page.locator('#viewer-table-select').selectOption('1');
  await expect(page.locator('#viewer-balance-host table')).toBeVisible();

  // (d) Revision notice cuadro c01060802
  await page.goto('/datos/?cuadro=c01060802', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-revision-callout')).toBeVisible();
  await expect(page.locator('#viewer-revision-callout')).toContainText('revisión de fuente');
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);

  // Mobile overflow check on opened viewer
  await page.setViewportSize({ width: 390, height: 844 });
  await page.waitForTimeout(200);
  await assertNoHorizontalOverflow(page, 'datos c01060802 390x844');

  expect(guards.consoleErrors).toEqual([]);
  expect(guards.pageErrors).toEqual([]);
  expect(guards.externalRequests).toEqual([]);
});
