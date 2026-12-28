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
  let loadError = null;
  let activeIndex = -1;
  let visibleItems = [];

  async function loadIndex() {
    if (indexData) return indexData;
    if (!loadPromise) {
      loadError = null;
      const url = `${getBaseUrl()}data/search-index.json`;
      loadPromise = fetch(url)
        .then((res) => {
          if (!res.ok) throw new Error(`No se pudo cargar el índice (${res.status})`);
          return res.json();
        })
        .then((items) => {
          if (!Array.isArray(items)) {
            throw new Error('Formato inesperado en el índice de búsqueda.');
          }
          indexData = items.map((item) => ({
            ...item,
            _label: normalizeQuery(item.label),
            _detail: normalizeQuery(item.detail),
            _kind: normalizeQuery(item.kind),
            _keywords: normalizeQuery(item.keywords || ''),
          }));
          return indexData;
        })
        .catch((err) => {
          loadError = err instanceof Error ? err.message : 'Error al cargar el índice';
          indexData = null;
          loadPromise = null;
          return null;
        });
    }
    return loadPromise;
  }

  function findKeywordSnippet(entry, query) {
    const norm = normalizeQuery(query);
    if (!norm) return '';
    const tokens = norm.split(/\s+/).filter(Boolean);
    if (!tokens.length) return '';
    const labelDetail = `${entry._label} ${entry._detail}`;
    if (tokens.every((t) => labelDetail.includes(t))) return '';
    const rawKw = String(entry.keywords || '').trim();
    if (!rawKw) return '';
    const words = rawKw.split(/\s+/);
    const matchIdx = words.findIndex((w) => {
      const nw = normalizeQuery(w);
      return tokens.some((t) => nw.includes(t));
    });
    if (matchIdx < 0) return '';
    const start = Math.max(0, matchIdx - 2);
    const end = Math.min(words.length, matchIdx + 4);
    const snippet = words.slice(start, end).join(' ');
    const prefix = start > 0 ? '…' : '';
    const suffix = end < words.length ? '…' : '';
    return `${prefix}${snippet}${suffix}`;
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
      const quotas = [
        ['Sección', 6],
        ['Departamento', 3],
        ['Anual', 4],
        ['Mensual', 3],
        ['Trimestral', 2],
      ];
      for (const [kind, limit] of quotas) {
        defaults.push(...indexData.filter((e) => e.kind === kind).slice(0, limit));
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
      input?.removeAttribute('aria-activedescendant');
      return;
    }
    activeIndex = Math.max(0, Math.min(links.length - 1, nextIdx));
    links.forEach((el, i) => {
      const isCurrent = i === activeIndex;
      el.classList.toggle('is-active', isCurrent);
      const li = el.parentElement;
      li?.setAttribute('aria-selected', isCurrent ? 'true' : 'false');
      if (isCurrent) {
        if (li?.id) input?.setAttribute('aria-activedescendant', li.id);
        el.scrollIntoView({ block: 'nearest' });
      }
    });
  }

  function renderResults(query) {
    visibleItems = filterEntries(query);
    resultsEl.innerHTML = '';
    activeIndex = -1;
    input?.removeAttribute('aria-activedescendant');

    if (!indexData) {
      if (loadError) {
        const li = document.createElement('li');
        li.className = 'search-empty';
        li.setAttribute('role', 'presentation');
        const msg = document.createElement('span');
        msg.textContent = 'No se pudo cargar el índice de búsqueda. ';
        const retryBtn = document.createElement('button');
        retryBtn.type = 'button';
        retryBtn.className = 'btn';
        retryBtn.textContent = 'Reintentar';
        retryBtn.addEventListener('click', async () => {
          statusEl.textContent = 'Cargando índice...';
          await loadIndex();
          renderResults(input ? input.value : query);
        });
        li.append(msg, retryBtn);
        resultsEl.appendChild(li);
        statusEl.textContent = 'Error al cargar el índice';
        input?.setAttribute('aria-expanded', 'false');
        return;
      }
      statusEl.textContent = 'Cargando índice...';
      input?.setAttribute('aria-expanded', 'false');
      return;
    }

    if (visibleItems.length === 0) {
      const li = document.createElement('li');
      li.className = 'search-empty';
      li.setAttribute('role', 'presentation');
      li.textContent = 'Sin coincidencias para esa búsqueda.';
      resultsEl.appendChild(li);
      statusEl.textContent = '0 resultados';
      input?.setAttribute('aria-expanded', 'true');
      return;
    }

    const fragment = document.createDocumentFragment();
    visibleItems.forEach((entry, i) => {
      const li = document.createElement('li');
      li.id = `search-opt-${i}`;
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
      const kwSnippet = findKeywordSnippet(entry, query);
      detailEl.textContent = kwSnippet ? `${entry.detail} · Coincide: ${kwSnippet}` : entry.detail;

      copy.append(labelEl, detailEl);

      const badge = document.createElement('span');
      badge.className = 'search-result-kind';
      badge.textContent = entry.kind;

      a.append(copy, badge);
      li.appendChild(a);
      fragment.appendChild(li);
    });

    resultsEl.appendChild(fragment);
    input?.setAttribute('aria-expanded', 'true');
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
    if (!indexData && loadError) {
      statusEl.textContent = 'Cargando índice...';
    }
    await loadIndex();
    renderResults(input ? input.value : '');
  }

  function closeDialog() {
    input?.setAttribute('aria-expanded', 'false');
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
      if (!indexData && !loadPromise) {
        statusEl.textContent = 'Cargando índice...';
        loadIndex().then(() => renderResults(input.value));
        return;
      }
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
