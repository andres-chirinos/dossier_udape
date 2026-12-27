function normalizeQuery(text) {
  return String(text || '')
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .trim();
}

function getBaseUrl() {
  const raw = document.body?.dataset?.base || '/';
  return raw.endsWith('/') ? raw : `${raw}/`;
}

function resolveRouteHref(relativeHref) {
  const base = getBaseUrl();
  const clean = String(relativeHref || '').replace(/^\/+/, '');
  return `${base}${clean}`;
}

function isEditableTarget(el) {
  if (!el) return false;
  const tag = el.tagName?.toLowerCase();
  return tag === 'input' || tag === 'textarea' || tag === 'select' || el.isContentEditable;
}

export function initSearchDialog() {
  const dialog = document.getElementById('editorial-search-dialog');
  if (!dialog) return;

  const input = document.getElementById('editorial-search-input');
  const resultsEl = document.getElementById('editorial-search-results');
  const statusEl = document.getElementById('editorial-search-status');
  const openButtons = document.querySelectorAll('[data-search-open]');
  const closeButtons = dialog.querySelectorAll('[data-search-close]');

  let indexData = null;
  let loadPromise = null;
  let activeIndex = -1;
  let visibleItems = [];

  async function loadIndex() {
    if (indexData) return indexData;
    if (!loadPromise) {
      const url = `${getBaseUrl()}data/search-index.json`;
      loadPromise = fetch(url)
        .then((res) => {
          if (!res.ok) throw new Error(`No se pudo cargar el índice (${res.status})`);
          return res.json();
        })
        .then((items) => {
          indexData = Array.isArray(items)
            ? items.map((item) => ({
                ...item,
                _label: normalizeQuery(item.label),
                _detail: normalizeQuery(item.detail),
                _kind: normalizeQuery(item.kind),
                _keywords: normalizeQuery(item.keywords || ''),
              }))
            : [];
          return indexData;
        })
        .catch(() => {
          indexData = [];
          return indexData;
        });
    }
    return loadPromise;
  }

  function scoreEntry(entry, tokens, fullQuery) {
    const haystack = `${entry._label} ${entry._detail} ${entry._kind} ${entry._keywords}`;
    for (const token of tokens) {
      if (!haystack.includes(token)) return -1;
    }
    let score = 0;
    if (entry._label === fullQuery) score += 120;
    else if (entry._label.startsWith(fullQuery)) score += 70;
    else if (entry._label.includes(fullQuery)) score += 40;
    if (entry._kind.startsWith(fullQuery)) score += 25;
    if (entry._detail.includes(fullQuery)) score += 15;
    if (entry._keywords.includes(fullQuery)) score += 10;
    if (entry.kind === 'Sección' || entry.kind === 'Departamento') score += 8;
    return score;
  }

  function filterEntries(query) {
    if (!indexData) return [];
    const norm = normalizeQuery(query);
    if (!norm) {
      const defaults = [];
      for (const kind of ['Sección', 'Departamento', 'Estándar', 'Contable']) {
        const subset = indexData.filter((e) => e.kind === kind).slice(0, kind === 'Sección' ? 6 : 4);
        defaults.push(...subset);
      }
      return defaults.slice(0, 18);
    }
    const tokens = norm.split(/\s+/).filter(Boolean);
    const scored = [];
    for (const entry of indexData) {
      const s = scoreEntry(entry, tokens, norm);
      if (s >= 0) scored.push({ entry, s });
    }
    scored.sort((a, b) => b.s - a.s || a.entry.label.localeCompare(b.entry.label, 'es'));
    return scored.slice(0, 30).map((item) => item.entry);
  }

  function setActiveIndex(nextIdx) {
    const links = resultsEl.querySelectorAll('.search-result-link');
    if (links.length === 0) {
      activeIndex = -1;
      return;
    }
    activeIndex = Math.max(0, Math.min(links.length - 1, nextIdx));
    links.forEach((el, i) => {
      const isCurrent = i === activeIndex;
      el.classList.toggle('is-active', isCurrent);
      el.parentElement?.setAttribute('aria-selected', isCurrent ? 'true' : 'false');
      if (isCurrent) {
        el.scrollIntoView({ block: 'nearest' });
      }
    });
  }

  function renderResults(query) {
    visibleItems = filterEntries(query);
    resultsEl.innerHTML = '';
    activeIndex = -1;

    if (!indexData) {
      statusEl.textContent = 'Cargando índice...';
      return;
    }

    if (visibleItems.length === 0) {
      const li = document.createElement('li');
      li.className = 'search-empty';
      li.setAttribute('role', 'presentation');
      li.textContent = 'Sin coincidencias para esa búsqueda.';
      resultsEl.appendChild(li);
      statusEl.textContent = '0 resultados';
      return;
    }

    const fragment = document.createDocumentFragment();
    visibleItems.forEach((entry, i) => {
      const li = document.createElement('li');
      li.className = 'search-result-item';
      li.setAttribute('role', 'option');
      li.setAttribute('aria-selected', 'false');

      const a = document.createElement('a');
      a.className = 'search-result-link';
      a.href = resolveRouteHref(entry.href);
      a.dataset.resultIndex = String(i);
      a.addEventListener('click', () => {
        dialog.close();
      });

      const copy = document.createElement('span');
      copy.className = 'search-result-copy';

      const labelEl = document.createElement('span');
      labelEl.className = 'search-result-label';
      labelEl.textContent = entry.label;

      const detailEl = document.createElement('span');
      detailEl.className = 'search-result-detail';
      detailEl.textContent = entry.detail;

      copy.append(labelEl, detailEl);

      const badge = document.createElement('span');
      badge.className = 'search-result-kind';
      badge.textContent = entry.kind;

      a.append(copy, badge);
      li.appendChild(a);
      fragment.appendChild(li);
    });

    resultsEl.appendChild(fragment);
    setActiveIndex(0);

    const hasQuery = normalizeQuery(query).length > 0;
    statusEl.textContent = hasQuery
      ? `${visibleItems.length} ${visibleItems.length === 1 ? 'resultado' : 'resultados'}`
      : `${indexData.length} elementos disponibles`;
  }

  async function openDialog() {
    if (!dialog.open) {
      dialog.showModal();
    }
    if (input) {
      input.focus();
      input.select();
    }
    await loadIndex();
    renderResults(input ? input.value : '');
  }

  function closeDialog() {
    if (dialog.open) {
      dialog.close();
    }
  }

  openButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      openDialog();
    });
  });

  closeButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      closeDialog();
    });
  });

  // Fallback for browsers lacking declarative <dialog closedby="any">
  if (!('closedBy' in HTMLDialogElement.prototype)) {
    dialog.addEventListener('click', (event) => {
      if (event.target !== dialog) return;
      const rect = dialog.getBoundingClientRect();
      const inside =
        rect.top <= event.clientY &&
        event.clientY <= rect.top + rect.height &&
        rect.left <= event.clientX &&
        event.clientX <= rect.left + rect.width;
      if (!inside) closeDialog();
    });
  }

  if (input) {
    input.addEventListener('input', () => {
      renderResults(input.value);
    });

    input.addEventListener('keydown', (event) => {
      if (event.key === 'ArrowDown') {
        event.preventDefault();
        setActiveIndex(activeIndex + 1);
      } else if (event.key === 'ArrowUp') {
        event.preventDefault();
        setActiveIndex(activeIndex - 1);
      } else if (event.key === 'Enter' && activeIndex >= 0 && visibleItems[activeIndex]) {
        event.preventDefault();
        const targetHref = resolveRouteHref(visibleItems[activeIndex].href);
        closeDialog();
        window.location.assign(targetHref);
      } else if (event.key === 'Escape') {
        event.preventDefault();
        closeDialog();
      }
    });
  }

  document.addEventListener('keydown', (event) => {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      if (dialog.open) closeDialog();
      else openDialog();
      return;
    }

    if (
      event.key === '/' &&
      !event.metaKey &&
      !event.ctrlKey &&
      !event.altKey &&
      !dialog.open &&
      !isEditableTarget(document.activeElement)
    ) {
      event.preventDefault();
      openDialog();
    }
  });
}
