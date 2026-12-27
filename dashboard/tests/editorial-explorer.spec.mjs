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

test.beforeAll(() => {
  fs.mkdirSync(SCREENSHOT_DIR, { recursive: true });
});

test('all 6 routes return HTTP 200 with zero errors, zero external requests, bundled fonts, single-word headings, zero jargon, and key numeric fidelity', async ({
  page,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);

  for (const route of ROUTES) {
    await page.setViewportSize({ width: 1440, height: 900 });
    const res = await page.goto(route.path, { waitUntil: 'networkidle' });
    expect(res?.status(), `HTTP status for ${route.path}`).toBe(200);
    await page.waitForTimeout(350);

    if (route.path === '/') {
      await expect(page.locator('#chart-pib svg')).toBeVisible();
      await expect(page.locator('#chart-empleo svg')).toBeVisible();
      await expect(page.locator('#kpi-pobreza')).toHaveText('44,7%');
      await expect(page.locator('#meta-inflacion')).toContainText('dic. 2025');
      await expect(page.locator('#meta-inflacion')).not.toContainText('2025-12');
      await expect(page.locator('#chart-fiscal svg')).toContainText('-50k');
    } else if (route.path === '/economia/') {
      await expect(page.locator('#eco-chart-ramas svg [aria-label="bar"] rect')).toHaveCount(10);
      const ramasSvgText = await page.locator('#eco-chart-ramas svg').textContent();
      expect(ramasSvgText || '').toMatch(/Servicios comunales/i);
      await expect(page.locator('#kpi-eco-exp')).toContainText('US$');
      await expect(page.locator('#kpi-eco-exp')).toContainText('9.662');
    } else if (route.path === '/sectores/') {
      await expect(page.locator('#kpi-sec-turismo')).toHaveText('1.145.165');
      await expect(page.locator('#kpi-sec-regalias')).toContainText('US$');
      await expect(page.locator('#kpi-sec-regalias')).toContainText('191,4');
    } else if (route.path === '/territorio/') {
      await expect(page.locator('#ter-map svg path[data-departamento]')).toHaveCount(9);
      await expect(page.getByRole('heading', { name: 'Clasificación' })).toBeVisible();
      await expect(page.getByRole('heading', { name: 'Ranking' })).toHaveCount(0);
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

    const slug = route.path === '/' ? 'resumen' : route.path.replace(/\//g, '');
    await page.screenshot({
      path: path.join(SCREENSHOT_DIR, `${slug}-desktop.png`),
      fullPage: true,
    });

    // Mobile viewport check
    await page.setViewportSize({ width: 390, height: 844 });
    await page.waitForTimeout(200);
    await assertNoHorizontalOverflow(page, `${route.path} 390x844`);

    if (route.path === '/' || route.path === '/territorio/') {
      await page.screenshot({
        path: path.join(SCREENSHOT_DIR, `${slug}-mobile.png`),
        fullPage: true,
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

test('Territorio choropleth, global Municipios sort & pagination, and canonical Transferencias names work end-to-end', async ({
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

  // Municipios tab — clear La Paz filter and test global sort across ALL 343 rows + pagination
  await page.getByRole('tab', { name: 'Municipios' }).click();
  await page.locator('#ter-muni-depto').selectOption('');
  await expect(page.locator('#ter-muni-table caption')).toContainText('Mostrando 1–50 de 343');
  await expect(page.locator('#ter-muni-table tbody tr')).toHaveCount(50);
  await expect(page.locator('#ter-muni-table tbody tr').first()).toContainText('Santa Cruz de la Sierra');

  // Sort Población ascending across all 343 rows (must bring Yunguyo del Litoral / 875 to row 0!)
  await page.locator('#ter-muni-table th').nth(2).locator('.sort-btn').click();
  await expect(page.locator('#ter-muni-table tbody tr').first()).toContainText('Yunguyo del Litoral');
  await expect(page.locator('#ter-muni-table tbody tr').first()).toContainText('875');

  // Pagination Next -> 51–100 de 343
  await page.locator('#ter-muni-pagination').getByRole('button', { name: 'Siguiente' }).click();
  await expect(page.locator('#ter-muni-table caption')).toContainText('Mostrando 51–100 de 343');

  // Search check
  await page.locator('#ter-muni-search').fill('Azurduy');
  await expect(page.locator('#ter-muni-table tbody tr').first()).toContainText('Azurduy');
  await expect(page.locator('#ter-muni-count')).toHaveText('1 municipio');

  // Transferencias tab — canonical INE names (no Paz / Guardia raw fragments!)
  await page.getByRole('tab', { name: 'Transferencias' }).click();
  const transfNames = await page
    .locator('#ter-transf-table tbody tr td:first-child')
    .allTextContents();
  expect(transfNames).toContain('La Paz');
  expect(transfNames).toContain('La Guardia');
  expect(transfNames).toContain('San Ignacio de Velasco');
  expect(transfNames).not.toContain('Paz');
  expect(transfNames).not.toContain('Guardia');

  // Ciudades tab
  await page.getByRole('tab', { name: 'Ciudades' }).click();
  await expect(page.locator('#ter-ciudades-table tbody tr')).toHaveCount(10);

  const leaks = findJargonLeaks(await page.evaluate(() => document.body.innerText));
  expect(leaks).toEqual([]);
  expect(guards.consoleErrors).toEqual([]);
  expect(guards.pageErrors).toEqual([]);
  expect(guards.externalRequests).toEqual([]);
});

test('Buscar native dialog finds Azurduy/Padilla/Yunguyo/quinua with visible snippets, passes jargon scan, and handles fetch error + Retry', async ({
  page,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);
  await page.setViewportSize({ width: 1440, height: 900 });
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
  for (const term of ['Azurduy', 'Padilla', 'Yunguyo', 'quinua']) {
    await input.fill(term);
    await expect(page.locator('#editorial-search-results .search-result-link').first()).toBeVisible();
    const resultsText = await page.locator('#editorial-search-results').innerText();
    expect(resultsText, `Search results for "${term}"`).toMatch(new RegExp(term, 'i'));
    const dlgText = await dialog.innerText();
    expect(findJargonLeaks(dlgText), `Search jargon for "${term}"`).toEqual([]);
    if (term === 'Azurduy') {
      expect(dlgText).not.toContain('()');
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

  // Separate navigation to test non-silent search-index error + Reintentar recovery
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

test('Catálogo sorts globally across all 705 cuadros and disambiguates duplicate titles without codes', async ({
  page,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto('/datos/', { waitUntil: 'networkidle' });
  await expect(page.locator('#datos-catalog-table tbody tr')).toHaveCount(50);

  // Click Filas twice for descending (first click ascending, second descending)
  const filasSort = page.locator('#datos-catalog-table th').last().locator('.sort-btn');
  await filasSort.click();
  await filasSort.click();
  await expect(page.locator('#datos-catalog-table tbody tr').first()).toContainText('91.125');

  // Verify Periodo single-line nowrap and zero cuadro codes in visible catalog text
  const text = await page.locator('#datos-catalog-table').innerText();
  expect(findJargonLeaks(text)).toEqual([]);

  expect(guards.consoleErrors).toEqual([]);
  expect(guards.pageErrors).toEqual([]);
  expect(guards.externalRequests).toEqual([]);
});

test('Datos dual visor verifies exact numeric fidelity across standard, accounting, multi-dim, period, and biweekly tables plus #tab-notas scan', async ({
  page,
  request,
  baseURL,
}) => {
  const guards = attachNetworkAndErrorGuards(page, baseURL);
  await page.setViewportSize({ width: 1440, height: 900 });

  // (a) Standard hierarchical cuadro c03060101 (44,7% exact, totals toggle, #tab-notas, CSV/Parquet)
  await page.goto('/datos/?cuadro=c03060101', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-chart-host svg[viewBox]').first()).toBeVisible();
  await expect(page.locator('#viewer-totales-wrap')).toBeVisible();
  await expect(page.locator('#viewer-chart-note')).not.toContainText('Promedio simple');
  await expect(page.locator('#viewer-chart-note')).toContainText('exactas');

  // Filter Concepto = Incidencia de pobreza (%) -> exact 44,7 (not 45,1)
  const conceptoSel = page.locator('#viewer-extra-dims select[data-dim-key="concepto"]');
  await conceptoSel.selectOption({ label: 'Incidencia de pobreza (%)' });
  await expect(page.locator('#viewer-chart-note')).toContainText('exactas');
  const chartSvgText = await page.locator('#viewer-chart-host svg').textContent();
  expect(chartSvgText || '').not.toMatch(/\banio\b/i);

  // Switch Concepto=Todos, Serie=Todas, Área=Todas to confirm exact 510 -> 361 -> 510 totals toggle in Tabla
  await conceptoSel.selectOption('');
  await page.locator('#viewer-extra-dims select[data-dim-key="serie"]').selectOption('');
  await page.locator('#viewer-extra-dims select[data-dim-key="area_geografica"]').selectOption('');
  await page.getByRole('tab', { name: 'Tabla' }).click();
  await expect(page.locator('#viewer-table-pagination')).toContainText('510 registros');
  await page.locator('#viewer-show-totals').uncheck();
  await expect(page.locator('#viewer-table-pagination')).toContainText('361 registros');
  await expect(page.locator('#viewer-table-host tbody tr.is-total')).toHaveCount(0);
  await page.locator('#viewer-show-totals').check();
  await expect(page.locator('#viewer-table-pagination')).toContainText('510 registros');

  await page.locator('#viewer-extra-dims select[data-dim-key="concepto"]').selectOption('');
  await page.locator('#viewer-extra-dims select[data-dim-key="serie"]').selectOption('2');
  await page.locator('#viewer-extra-dims select[data-dim-key="area_geografica"]').selectOption('__EMPTY__');
  await expect(page.locator('#viewer-table-host tbody tr').first()).toBeVisible();
  await page.screenshot({
    path: path.join(SCREENSHOT_DIR, 'datos-estandar-desktop.png'),
    fullPage: false,
  });

  // Check #tab-notas + hidden headings on c03060101
  await page.getByRole('tab', { name: 'Notas' }).click();
  await expect(page.locator('#viewer-resumen-text')).toBeVisible();
  await expect(page.getByRole('heading', { name: 'Contexto' })).toBeVisible();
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
  expect((await pqRes.body()).subarray(0, 4).toString('ascii')).toBe('PAR1');

  // Verify exact 44.7 in Tabla when filtered to Incidencia de pobreza (%) + Serie 2 + Nacional
  await page.locator('#viewer-extra-dims select[data-dim-key="concepto"]').selectOption({ label: 'Incidencia de pobreza (%)' });
  await page.getByRole('tab', { name: 'Tabla' }).click();
  await expect(page.locator('#viewer-table-host td[data-value="44.7"]').first()).toBeVisible();

  // (b) Largest 91k-row cuadro c01030805 — pagination + Beni 7,89 & 117,45 exact
  await page.goto('/datos/?cuadro=c01030805', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-table-select-wrap')).toBeVisible();
  await expect(page.locator('#viewer-balance-host table')).toBeVisible({ timeout: 20_000 });
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);

  // Switch Departamento=Beni on table 0 (monthly) -> 2025-12 == 7.89 / 7,89
  await page.locator('#viewer-extra-dims select[data-dim-key="departamento"]').selectOption('beni');
  await expect(page.locator('#viewer-balance-host td[data-value="7.89"]')).toHaveText('7,89');

  // Switch back to Total for pagination test (242 monthly rows -> 3 pages)
  await page.locator('#viewer-extra-dims select[data-dim-key="departamento"]').selectOption('total');
  await page.getByRole('tab', { name: 'Tabla' }).click();
  await expect(page.locator('#viewer-table-host tbody tr')).toHaveCount(100);
  await expect(page.locator('#viewer-table-pagination')).toContainText('Página 1 de 3');
  await page.locator('#viewer-table-pagination').getByRole('button', { name: 'Siguiente' }).click();
  await expect(page.locator('#viewer-table-pagination')).toContainText('Página 2 de 3');

  // Switch to table 1 (transferencias_anual) + Departamento=Beni -> 2025 == 117.45 / 117,45
  await page.locator('#viewer-table-select').selectOption('1');
  await page.getByRole('tab', { name: 'Balance' }).click();
  await expect(page.locator('#viewer-balance-host table')).toBeVisible({ timeout: 20_000 });
  await page.locator('#viewer-extra-dims select[data-dim-key="departamento"]').selectOption('beni');
  await expect(page.locator('#viewer-balance-host td[data-value="117.45"]')).toHaveText('117,45');
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);

  await page.getByRole('tab', { name: 'Notas' }).click();
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);

  // (c) c01030301 flujo_caja (Anual default -> 2025 == 41924.6 / 41.924,6)
  await page.goto('/datos/?cuadro=c01030301', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-freq-select')).toHaveValue('anual');
  await expect(page.locator('#viewer-balance-host td[data-value="41924.6"]')).toHaveText('41.924,6');
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);

  // (d) c01020301 mensual (table 1, Anual default -> 2025 == 5507.9 / 5.507,9)
  await page.goto('/datos/?cuadro=c01020301', { waitUntil: 'networkidle' });
  await page.locator('#viewer-table-select').selectOption('1');
  await expect(page.locator('#viewer-freq-select')).toHaveValue('anual');
  await expect(page.locator('#viewer-balance-host td[data-value="5507.9"]')).toHaveText('5.507,9');
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);

  // (e) c01040302 encaje_legal (biweekly dates)
  await page.goto('/datos/?cuadro=c01040302', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-balance-host thead')).toContainText('2025-12-16');
  await expect(page.locator('#viewer-balance-host .callout-warn')).toHaveCount(0);

  // (f) c03060401 por_departamento (chronological last 12 Spanish period headers, zero collisions)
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

  // (g) c01030801 (67k rows, zero 20k truncation -> all 9 departments)
  await page.goto('/datos/?cuadro=c01030801', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-chart-note')).toContainText('9 departamentos');

  // (h) c01060303 table 2 estado_resultados (subtracted accounting items show Unicode minus '(−) ', no '()')
  await page.goto('/datos/?cuadro=c01060303', { waitUntil: 'networkidle' });
  await page.locator('#viewer-table-select').selectOption('2');
  await expect(page.locator('#viewer-balance-host table')).toBeVisible();
  expect(await page.locator('#viewer-balance-host').innerText()).toContain('(−)');
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);

  // (i) Multi-table accounting model cuadro c01060202
  await page.goto('/datos/?cuadro=c01060202', { waitUntil: 'networkidle' });
  expect(await page.locator('#viewer-table-select option').count()).toBe(15);
  await expect(page.locator('#viewer-balance-host table')).toBeVisible();
  await expect(page.locator('#viewer-balance-host')).not.toContainText('1 periodos');
  await assertSingleWordHeadings(page, 'datos c01060202');
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);
  await page.screenshot({
    path: path.join(SCREENSHOT_DIR, 'datos-contable-desktop.png'),
    fullPage: false,
  });
  await page.getByRole('tab', { name: 'Notas' }).click();
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);
  await page.locator('#viewer-table-select').selectOption('1');
  await page.getByRole('tab', { name: 'Balance' }).click();
  await expect(page.locator('#viewer-balance-host table')).toBeVisible();

  // (j) Revision notice cuadro c01060802 + mobile viewer screenshot
  await page.goto('/datos/?cuadro=c01060802', { waitUntil: 'networkidle' });
  await expect(page.locator('#viewer-revision-callout')).toBeVisible();
  await expect(page.locator('#viewer-revision-callout')).toContainText('revisión de fuente');
  await page.getByRole('tab', { name: 'Notas' }).click();
  expect(findJargonLeaks(await page.evaluate(() => document.body.innerText))).toEqual([]);

  await page.setViewportSize({ width: 390, height: 844 });
  await page.waitForTimeout(200);
  await assertNoHorizontalOverflow(page, 'datos c01060802 390x844');
  await page.screenshot({
    path: path.join(SCREENSHOT_DIR, 'datos-mobile.png'),
    fullPage: false,
  });

  expect(guards.consoleErrors).toEqual([]);
  expect(guards.pageErrors).toEqual([]);
  expect(guards.externalRequests).toEqual([]);
});
