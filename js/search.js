/* =========================================================================
   Project Moon Archive — search engine
   -------------------------------------------------------------------------
   Powers both the header autocomplete and pages/search.html.

   Public API (window.PMSearch):
     PMSearch.query(term, limit)  -> array of ranked result objects
     PMSearch.mountHeader(inputEl)    -> wires an autocomplete field
     PMSearch.renderSearchPage(root)  -> renders the full search page
     PMSearch.highlight(text, terms)  -> HTML string with <mark> spans
   ========================================================================= */
(function () {
  'use strict';

  var ARTICLES = window.PM_ARTICLES || [];
  var CATEGORIES = window.PM_CATEGORIES || [];

  var CAT_LABEL = {};
  CATEGORIES.forEach(function (c) { CAT_LABEL[c.id] = c.label; });

  /* ------------------------------ href paths --------------------------- */
  /* Article data stores root-relative hrefs ("pages/mechanisms.html"). Pages
     inside /pages/ need one extra level of ../, so resolve at click/build time
     instead of duplicating every entry. */
  var IN_PAGES = /\/pages\/[^/]*$/.test(window.location.pathname);

  function resolveHref(href) {
    if (!href) return href;
    if (/^(https?:|mailto:|tel:|#|\.\.\/|\/)/.test(href)) return href;
    if (IN_PAGES) return '../' + href;
    return href;
  }

  /* ------------------------------ normalise ---------------------------- */
  function norm(s) {
    return String(s || '')
      .toLowerCase()
      .replace(/[\u2018\u2019\u02bc]/g, "'")
      .replace(/[\u2010-\u2015]/g, '-')
      .replace(/\s+/g, ' ')
      .trim();
  }

  /* Strip diacritics so "ryoshu" finds "Ryōshū". */
  function fold(s) {
    var map = { 'ō': 'o', 'ū': 'u', 'ā': 'a', 'ē': 'e', 'ī': 'i', 'ç': 'c', 'ñ': 'n', 'ü': 'u', 'ö': 'o', 'é': 'e', 'è': 'e', 'à': 'a' };
    return norm(s).replace(/[ōūāēīçñüöéèà]/g, function (ch) { return map[ch] || ch; });
  }

  /* ------------------------------- scoring ----------------------------- */
  /* Field weights: a title hit always outranks a keyword hit. */
  var W_TITLE_EXACT = 1000;
  var W_TITLE_PREFIX = 700;
  var W_TITLE_WORD = 520;
  var W_TITLE_SUB = 320;
  var W_SUB = 150;
  var W_KEYWORD = 120;
  var W_BODY = 60;

  function wordStarts(haystack, needle) {
    var idx = haystack.indexOf(needle);
    if (idx === -1) return false;
    if (idx === 0) return true;
    return /[\s\-/·,;(]/.test(haystack.charAt(idx - 1));
  }

  /* Every query token must appear somewhere in the haystack. */
  function scoreArticle(article, tokens) {
    var title = fold(article.title);
    var sub = fold(article.sub);
    var summary = fold(article.s);
    var keys = fold(article.k);
    var all = title + ' ' + sub + ' ' + summary + ' ' + keys + ' ' + fold(CAT_LABEL[article.cat] || '');

    var total = 0;
    for (var i = 0; i < tokens.length; i++) {
      var t = tokens[i];
      if (all.indexOf(t) === -1) return 0;

      var best = 0;
      if (title === t) best = Math.max(best, W_TITLE_EXACT);
      else if (title.indexOf(t) === 0) best = Math.max(best, W_TITLE_PREFIX);
      else if (wordStarts(title, t)) best = Math.max(best, W_TITLE_WORD);
      else if (title.indexOf(t) !== -1) best = Math.max(best, W_TITLE_SUB);

      if (sub === t) best = Math.max(best, W_TITLE_SUB);
      else if (wordStarts(sub, t)) best = Math.max(best, W_SUB);
      else if (sub.indexOf(t) !== -1) best = Math.max(best, W_SUB * 0.7);

      if (keys.indexOf(t) !== -1) best = Math.max(best, W_KEYWORD + (wordStarts(keys, t) ? 30 : 0));
      if (summary.indexOf(t) !== -1) best = Math.max(best, W_BODY + (wordStarts(summary, t) ? 20 : 0));

      total += best;
    }

    /* Prefer shorter titles, and give the exact-prefix case a nudge. */
    var lengthPenalty = Math.max(0, title.length - tokens[0].length) * 0.9;
    total -= lengthPenalty;

    if (tokens.length > 1) total += 40 * tokens.length;
    return Math.max(total, 1);
  }

  /* ------------------------------ searching ---------------------------- */
  function query(term, limit) {
    var raw = norm(term);
    if (!raw) return [];

    var tokens = fold(raw).split(' ').filter(Boolean);
    if (!tokens.length) return [];

    var scored = [];
    for (var i = 0; i < ARTICLES.length; i++) {
      var a = ARTICLES[i];
      var s = scoreArticle(a, tokens);
      if (s > 0) scored.push({ article: a, score: s });
    }

    /* Fallback: subsequence match on the title (e.g. "lbc" -> "Lobotomy Corporation"). */
    var needle = tokens.join('');
    if (!scored.length && needle.length >= 2) {
      for (var j = 0; j < ARTICLES.length; j++) {
        var title = fold(ARTICLES[j].title).replace(/[^a-z0-9]/g, '');
        var pi = 0;
        for (var ci = 0; ci < title.length && pi < needle.length; ci++) {
          if (title.charAt(ci) === needle.charAt(pi)) pi++;
        }
        if (pi === needle.length) scored.push({ article: ARTICLES[j], score: 20 });
      }
    }

    scored.sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      return a.article.title.localeCompare(b.article.title);
    });

    var cap = typeof limit === 'number' ? limit : 40;
    return scored.slice(0, cap).map(function (row) {
      return { article: row.article, score: row.score };
    });
  }

  /* ----------------------------- highlighting -------------------------- */
  function escapeHtml(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function escapeRegExp(s) {
    return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  function highlight(text, terms) {
    var safe = escapeHtml(text);
    if (!terms || !terms.length) return safe;
    var pattern = terms.filter(Boolean).sort(function (a, b) { return b.length - a.length; }).map(escapeRegExp).join('|');
    if (!pattern) return safe;
    try {
      return safe.replace(new RegExp('(' + pattern + ')', 'gi'), '<mark>$1</mark>');
    } catch (e) {
      return safe;
    }
  }

  /* ------------------------------- snippet ----------------------------- */
  function snippet(article, terms) {
    var text = article.s || '';
    if (!terms || !terms.length) return escapeHtml(text);
    var lower = fold(text);
    var idx = -1;
    for (var i = 0; i < terms.length; i++) {
      var at = lower.indexOf(terms[i]);
      if (at !== -1 && (idx === -1 || at < idx)) idx = at;
    }
    if (idx <= 60) return highlight(text, terms);
    var start = Math.max(0, idx - 40);
    var cut = text.slice(start, start + 170).trim();
    return '&hellip; ' + highlight(cut, terms) + ' &hellip;';
  }

  /* ------------------------ header autocomplete ------------------------ */
  function mountHeader(root) {
    if (!root) return;
    var input = root.querySelector('input[type="search"]');
    var panel = root.querySelector('.search__panel');
    if (!input || !panel) return;

    var state = { index: -1, rows: [] };
    var lastTerm = '';

    function close() {
      root.classList.remove('is-open');
      input.setAttribute('aria-expanded', 'false');
      state.index = -1;
    }

    function open() {
      root.classList.add('is-open');
      input.setAttribute('aria-expanded', 'true');
    }

    function activeRow() {
      return panel.querySelector('[data-sr-index="' + state.index + '"]');
    }

    function move(delta) {
      if (!state.rows.length) return;
      var next = state.index + delta;
      if (next < 0) next = state.rows.length - 1;
      if (next >= state.rows.length) next = 0;
      state.index = next;
      var prev = panel.querySelector('.sr-item.is-active');
      if (prev) prev.classList.remove('is-active');
      var row = activeRow();
      if (row) {
        row.classList.add('is-active');
        if (row.scrollIntoView) row.scrollIntoView({ block: 'nearest' });
      }
    }

    function render(term) {
      var tokens = fold(term).split(' ').filter(Boolean);
      var results = query(term, 8);

      if (!norm(term)) {
        panel.innerHTML =
          '<div class="sr-label">Start typing to search the archive</div>' +
          '<div class="sr-empty"><strong>Search characters, mechanics and lore</strong>' +
          '<span>Try “Dante”, “Fixer”, “E.G.O” or “Enkephalin”.</span></div>' +
          '<div class="sr-foot"><span><kbd>↑</kbd> <kbd>↓</kbd> navigate · <kbd>↵</kbd> open</span>' +
          '<a href="' + root.dataset.searchHref + '">All results</a></div>';
        state.rows = [];
        state.index = -1;
        return;
      }

      if (!results.length) {
        panel.innerHTML =
          '<div class="sr-label">No matches</div>' +
          '<div class="sr-empty"><strong>Nothing found for “' + escapeHtml(term.trim()) + '”</strong>' +
          '<span>Check the spelling, try a shorter word, or browse the category index.</span></div>' +
          '<div class="sr-foot"><a href="' + root.dataset.charactersHref + '">Browse characters</a>' +
          '<a href="' + root.dataset.searchHref + '?q=' + encodeURIComponent(term.trim()) + '">Open full search</a></div>';
        state.rows = [];
        state.index = -1;
        return;
      }

      var html = '<div class="sr-label">' + results.length + ' result' + (results.length === 1 ? '' : 's') + '</div>';
      results.forEach(function (row, i) {
        var a = row.article;
        var cat = CAT_LABEL[a.cat] || a.cat;
        html +=
          '<a class="sr-item" href="' + resolveHref(a.href) + '" data-sr-index="' + i + '" data-sr-href="' + resolveHref(a.href) + '">' +
            '<span class="sr-item__mark" aria-hidden="true">' + escapeHtml((a.title.charAt(0) || '·').toUpperCase()) + '</span>' +
            '<span class="sr-item__body">' +
              '<span class="sr-item__title">' + highlight(a.title, tokens) + '</span>' +
              '<span class="sr-item__meta">' + escapeHtml(cat) + ' · ' + escapeHtml(a.sub) + '</span>' +
            '</span>' +
            '<span class="sr-item__arrow" aria-hidden="true">→</span>' +
          '</a>';
      });
      html +=
        '<div class="sr-foot"><span><kbd>↑</kbd> <kbd>↓</kbd> navigate · <kbd>↵</kbd> open · <kbd>esc</kbd> close</span>' +
        '<a href="' + root.dataset.searchHref + '?q=' + encodeURIComponent(term.trim()) + '">All results</a></div>';

      panel.innerHTML = html;
      state.rows = results;
      state.index = -1;

      Array.prototype.forEach.call(panel.querySelectorAll('.sr-item'), function (el, i) {
        el.addEventListener('mouseenter', function () {
          var prev = panel.querySelector('.sr-item.is-active');
          if (prev) prev.classList.remove('is-active');
          state.index = i;
          el.classList.add('is-active');
        });
      });
    }

    input.addEventListener('input', function () {
      var term = input.value;
      lastTerm = term;
      open();
      render(term);
    });

    input.addEventListener('focus', function () {
      open();
      if (input.value !== lastTerm || !panel.dataset.rendered) render(input.value);
      panel.dataset.rendered = '1';
    });

    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        open();
        move(1);
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        open();
        move(-1);
      } else if (e.key === 'Enter') {
        if (state.index >= 0 && state.rows[state.index]) {
          e.preventDefault();
          window.location.href = resolveHref(state.rows[state.index].article.href);
        } else if (input.value.trim()) {
          e.preventDefault();
          window.location.href = root.dataset.searchHref + '?q=' + encodeURIComponent(input.value.trim());
        }
      } else if (e.key === 'Escape') {
        close();
        input.blur();
      } else if (e.key === 'Tab') {
        close();
      }
    });

    /* Clicking a row is handled by the anchor itself; just close on navigate. */
    panel.addEventListener('mousedown', function (e) {
      var item = e.target.closest ? e.target.closest('.sr-item') : null;
      if (item) close();
    });

    document.addEventListener('click', function (e) {
      if (!root.contains(e.target)) close();
    });

    /* Global shortcuts: "/" focuses search, Ctrl/Cmd+K too. */
    document.addEventListener('keydown', function (e) {
      var tag = (e.target.tagName || '').toLowerCase();
      var typing = tag === 'input' || tag === 'textarea' || e.target.isContentEditable;
      if ((e.key === 'k' || e.key === 'K') && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        input.focus();
        input.select && input.select();
      } else if (e.key === '/' && !typing) {
        e.preventDefault();
        input.focus();
      }
    });

    root.addEventListener('submit', function (e) {
      e.preventDefault();
      if (input.value.trim()) {
        window.location.href = root.dataset.searchHref + '?q=' + encodeURIComponent(input.value.trim());
      }
    });

    if (root.tagName === 'FORM') {
      root.addEventListener('submit', function (e) {
        e.preventDefault();
        if (!input.value.trim()) { input.focus(); return; }
        window.location.href = root.dataset.searchHref + '?q=' + encodeURIComponent(input.value.trim());
      });
    }
  }

  /* ------------------------- full search page -------------------------- */
  function renderSearchPage(root) {
    if (!root) return;
    var form = root.querySelector('#search-page-form');
    var input = root.querySelector('#search-page-input');
    var summary = root.querySelector('#search-summary');
    var results = root.querySelector('#search-results');
    if (!form || !input || !results) return;

    var params = new URLSearchParams(window.location.search);
    var initial = params.get('q') || '';

    function run(term, pushState) {
      var trimmed = (term || '').trim();
      var tokens = fold(trimmed).split(' ').filter(Boolean);
      var rows = trimmed ? query(trimmed, 100) : [];

      if (pushState) {
        var url = window.location.pathname + (trimmed ? '?q=' + encodeURIComponent(trimmed) : '');
        window.history.replaceState({ q: trimmed }, '', url);
      }

      if (summary) {
        if (!trimmed) {
          summary.innerHTML = 'Type a term to search <strong>' + ARTICLES.length + '</strong> indexed articles across characters, games, mechanics, lore, abnormalities and organizations.';
        } else if (!rows.length) {
          summary.innerHTML = 'No articles matched <strong>“' + escapeHtml(trimmed) + '”</strong>.';
        } else {
          summary.innerHTML = '<strong>' + rows.length + '</strong> article' + (rows.length === 1 ? '' : 's') + ' matched <strong>“' + escapeHtml(trimmed) + '”</strong>, ranked by relevance.';
        }
      }

      if (!trimmed) {
        results.innerHTML = '';
        return;
      }

      if (!rows.length) {
        results.innerHTML =
          '<div class="filter-empty" style="margin-top:1.2rem">' +
            '<p style="margin:0 0 0.5rem"><strong>Nothing found for “' + escapeHtml(trimmed) + '”.</strong></p>' +
            '<p style="margin:0 0 0.9rem;font-size:0.85rem">Try a shorter term, check the spelling, or start from a category.</p>' +
            '<a class="btn btn--ghost btn--sm" href="../index.html">Return home</a>' +
          '</div>';
        return;
      }

      var html = '<ul class="result-list">';
      rows.forEach(function (row) {
        var a = row.article;
        html +=
          '<li class="result-item"><a class="result-link" href="' + resolveHref(a.href) + '">' +
            '<span class="result-title">' + highlight(a.title, tokens) + '</span>' +
            '<span class="result-snippet">' + snippet(a, tokens) + '</span>' +
            '<span class="result-meta">' +
              '<span class="chip chip--muted">' + escapeHtml(CAT_LABEL[a.cat] || a.cat) + '</span>' +
              '<span class="chip">' + escapeHtml(a.sub) + '</span>' +
            '</span>' +
          '</a></li>';
      });
      html += '</ul>';
      results.innerHTML = html;
    }

    input.value = initial;
    run(initial, false);

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      run(input.value, true);
    });
    input.addEventListener('input', function () { run(input.value, true); });
  }

  window.PMSearch = {
    query: query,
    resolveHref: resolveHref,
    highlight: highlight,
    escapeHtml: escapeHtml,
    fold: fold,
    mountHeader: mountHeader,
    renderSearchPage: renderSearchPage,
    categories: CATEGORIES,
    label: CAT_LABEL
  };
})();
