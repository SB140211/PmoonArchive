/* =========================================================================
   Project Moon Archive — shared behaviour
   -------------------------------------------------------------------------
   One script for every page: navigation, sidebar accordions, table of
   contents, scroll spy, character index filters, the character template and
   the footer year. Page-specific modules live in search.js.
   ========================================================================= */
(function () {
  'use strict';

  var $ = function (sel, ctx) { return (ctx || document).querySelector(sel); };
  var $$ = function (sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); };

  /* --------------------------- mobile nav ------------------------------ */
  function initNavToggle() {
    var toggle = $('.nav-toggle');
    var nav = $('.primary-nav');
    if (!toggle || !nav) return;

    toggle.addEventListener('click', function () {
      var open = document.body.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open) {
        var first = nav.querySelector('a');
        if (first) first.focus();
      }
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.body.classList.contains('nav-open')) {
        document.body.classList.remove('nav-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });

    window.addEventListener('resize', function () {
      if (window.innerWidth > 900 && document.body.classList.contains('nav-open')) {
        document.body.classList.remove('nav-open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* ------------------------ active navigation -------------------------- */
  function initActiveNav() {
    var file = window.location.pathname.split('/').pop() || 'index.html';

    $$('.primary-nav a, .side-link, .footer-col a').forEach(function (link) {
      var href = link.getAttribute('href') || '';
      if (!href || href.indexOf('#') === 0) return;
      var target = href.split('#')[0].split('/').pop();
      var samePage = target === file;
      var sameHash = href.indexOf('#') !== -1;

      if (samePage && !sameHash) {
        link.setAttribute('aria-current', 'page');
      } else if (samePage && sameHash) {
        link.classList.add('is-active-link');
      }
    });

    /* Hash links in the sidebar highlight while their target is in view. */
    var hashLinks = $$('.side-link[href*="#"]').filter(function (l) {
      return (l.getAttribute('href') || '').split('#')[0].split('/').pop() === file;
    });
    if (!hashLinks.length || !('IntersectionObserver' in window)) return;

    var byId = {};
    hashLinks.forEach(function (link) {
      var id = link.getAttribute('href').split('#')[1];
      byId[id] = link;
    });

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var link = byId[entry.target.id];
        if (!link) return;
        if (entry.isIntersecting) {
          hashLinks.forEach(function (l) { l.classList.remove('is-active'); });
          link.classList.add('is-active');
        }
      });
    }, { rootMargin: '-15% 0px -70% 0px', threshold: 0 });

    Object.keys(byId).forEach(function (id) {
      var target = document.getElementById(id);
      if (target) observer.observe(target);
    });
  }

  /* ------------------------- sidebar accordion ------------------------- */
  function initSidebar() {
    $$('.side-group__label').forEach(function (btn) {
      var panel = document.getElementById(btn.getAttribute('aria-controls'));
      if (!panel) return;

      btn.addEventListener('click', function () {
        var expanded = btn.getAttribute('aria-expanded') === 'true';
        btn.setAttribute('aria-expanded', expanded ? 'false' : 'true');
        if (expanded) {
          panel.hidden = true;
        } else {
          panel.hidden = false;
        }
      });
    });

    /* Desktop: hide/show the whole sidebar, remembered across pages. */
    var SIDEBAR_KEY = 'pm-archive:sidebar-hidden';
    var collapseBtn = $('.sidebar__collapse');
    var revealBtn = $('.sidebar-reveal');
    var sidebar = $('.sidebar');

    function applySidebarState(hidden) {
      document.body.classList.toggle('is-sidebar-collapsed', hidden);
      if (revealBtn) revealBtn.hidden = !hidden;
      if (collapseBtn) collapseBtn.setAttribute('aria-expanded', hidden ? 'false' : 'true');
      try { localStorage.setItem(SIDEBAR_KEY, hidden ? '1' : '0'); } catch (e) { /* private mode */ }
    }

    var stored = null;
    try { stored = localStorage.getItem(SIDEBAR_KEY); } catch (e) { stored = null; }
    if (stored === '1') applySidebarState(true);

    if (collapseBtn) {
      collapseBtn.addEventListener('click', function () {
        applySidebarState(true);
        if (revealBtn) revealBtn.focus();
      });
    }

    if (revealBtn) {
      revealBtn.addEventListener('click', function () {
        applySidebarState(false);
        if (collapseBtn) collapseBtn.focus();
      });
    }

    /* Escape restores the sidebar when it is the only thing hidden. */
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.body.classList.contains('is-sidebar-collapsed')) {
        applySidebarState(false);
      }
    });

    /* Mobile: collapse the whole sidebar into a disclosure. */
    var toggle = $('.sidebar__toggle');
    if (sidebar && toggle) {
      toggle.addEventListener('click', function () {
        var open = sidebar.classList.toggle('is-open');
        toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      window.addEventListener('resize', function () {
        if (window.innerWidth > 900 && sidebar.classList.contains('is-open')) {
          sidebar.classList.remove('is-open');
          toggle.setAttribute('aria-expanded', 'false');
        }
      });
    }
  }

  /* ----------------------- mobile search field ------------------------- */
  function initMobileSearch() {
    var search = $('.search');
    if (!search) return;
    var input = search.querySelector('input[type="search"]');
    if (!input) return;

    search.addEventListener('click', function (e) {
      if (window.innerWidth > 640) return;
      if (search.classList.contains('is-expanded')) return;
      e.preventDefault();
      search.classList.add('is-expanded');
      input.focus();
    });

    document.addEventListener('click', function (e) {
      if (window.innerWidth > 640) return;
      if (!search.contains(e.target) && !input.value.trim()) {
        search.classList.remove('is-expanded');
      }
    });
  }

  /* --------------------------- table of contents ----------------------- */
  function slugify(text, used) {
    var base = text.toLowerCase()
      .replace(/[^\w\s-]/g, '')
      .replace(/\s+/g, '-')
      .replace(/-+/g, '-')
      .replace(/^-|-$/g, '') || 'section';
    var slug = base;
    var n = 2;
    while (used[slug]) { slug = base + '-' + n; n++; }
    used[slug] = true;
    return slug;
  }

  function initToc() {
    var tocRoot = $('[data-toc]');
    var prose = $('.prose');
    if (!tocRoot || !prose) return;

    var list = tocRoot.querySelector('.toc__list');
    if (!list) return;

    var headings = $$('h2, h3', prose).filter(function (h) {
      return !h.closest('.references') && !h.closest('.related') && !h.closest('.page-nav');
    });
    if (!headings.length) { tocRoot.remove(); return; }

    var used = {};
    headings.forEach(function (h) {
      if (!h.id) h.id = slugify(h.textContent, used);
    });

    /* Rebuild the list so the TOC can never drift from the article. */
    list.innerHTML = '';
    var h2Count = 0;

    headings.forEach(function (h) {
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = '#' + h.id;

      if (h.tagName === 'H2') {
        h2Count++;
        var num = h.querySelector('.h2-num');
        a.textContent = h.textContent.replace(num ? num.textContent : '', '').trim();
        h.dataset.tocIndex = String(h2Count).padStart(2, '0');
      } else {
        li.className = 'toc__sub';
        a.textContent = h.textContent.trim();
      }
      li.appendChild(a);
      list.appendChild(li);
      h.dataset.tocLink = '#' + h.id;
    });

    /* Numbering is rendered through the <span class="h2-num"> in the markup. */
    $$('h2', prose).forEach(function (h) {
      if (h.closest('.references') || h.closest('.related') || h.closest('.page-nav')) return;
      var span = h.querySelector('.h2-num');
      if (!span && h.dataset.tocIndex) {
        span = document.createElement('span');
        span.className = 'h2-num';
        span.textContent = h.dataset.tocIndex;
        h.insertBefore(span, h.firstChild);
      }
    });

    /* Show / hide. */
    var toggle = tocRoot.querySelector('.toc__toggle');
    if (toggle) {
      toggle.addEventListener('click', function () {
        var hidden = list.hidden;
        list.hidden = !hidden;
        toggle.textContent = hidden ? 'Hide' : 'Show';
        toggle.setAttribute('aria-expanded', hidden ? 'true' : 'false');
      });
    }

    /* Smooth scroll that respects the sticky header. */
    list.addEventListener('click', function (e) {
      var link = e.target.closest('a');
      if (!link) return;
      var id = link.getAttribute('href').slice(1);
      var target = document.getElementById(id);
      if (!target) return;
      e.preventDefault();
      var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      var top = target.getBoundingClientRect().top + window.pageYOffset - 96;
      window.scrollTo({ top: top, behavior: reduced ? 'auto' : 'smooth' });
      history.replaceState(null, '', '#' + id);
      $$('a', list).forEach(function (a) { a.classList.remove('is-active'); });
      link.classList.add('is-active');
    });

    /* Scroll spy for the TOC. */
    var links = $$('a', list);
    var map = {};
    links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });

    if ('IntersectionObserver' in window) {
      var spy = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          links.forEach(function (a) { a.classList.remove('is-active'); });
          var active = map[entry.target.id];
          if (active) active.classList.add('is-active');
        });
      }, { rootMargin: '-12% 0px -72% 0px', threshold: 0 });

      headings.forEach(function (h) { spy.observe(h); });
    }
  }

  /* ----------------------------- back to top --------------------------- */
  function initToTop() {
    var btn = $('.to-top');
    if (!btn) return;

    var update = function () {
      btn.classList.toggle('is-visible', window.pageYOffset > 620);
    };
    window.addEventListener('scroll', update, { passive: true });
    update();

    btn.addEventListener('click', function () {
      var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      window.scrollTo({ top: 0, behavior: reduced ? 'auto' : 'smooth' });
    });
  }

  /* -------------------------- reveal on scroll ------------------------- */
  function initReveal() {
    var items = $$('.reveal');
    if (!items.length) return;

    if (!('IntersectionObserver' in window) ||
        window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      items.forEach(function (el) { el.classList.add('is-in'); });
      return;
    }

    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });

    items.forEach(function (el, i) {
      el.style.transitionDelay = Math.min(i % 6, 5) * 45 + 'ms';
      io.observe(el);
    });
  }

  /* --------------------------- footer year ----------------------------- */
  function initYear() {
    $$('[data-year]').forEach(function (el) {
      el.textContent = String(new Date().getFullYear());
    });
  }

  /* =======================================================================
     Character index page (pages/characters.html)
     ======================================================================= */
  function initCharacterIndex() {
    var grid = $('#character-grid');
    if (!grid) return;

    var chars = window.PM_CHARACTERS || {};
    var order = window.PM_CHARACTER_ORDER || Object.keys(chars);
    var countEl = $('#index-count');
    var emptyEl = $('#index-empty');
    var alphaBar = $('#alpha-bar');

    var state = { game: 'all', letter: 'all' };

    var GAME_LABEL = {
      'lobotomy-corporation': 'Lobotomy Corporation',
      'library-of-ruina': 'Library of Ruina',
      'limbus-company': 'Limbus Company'
    };

    var entries = order.filter(function (id) { return chars[id]; }).map(function (id) {
      var c = chars[id];
      return {
        id: id,
        name: c.name,
        subtitle: c.subtitle,
        games: c.games || [],
        tags: c.tags || [],
        image: c.image,
        rank: order.indexOf(id)
      };
    });

    function matches(entry) {
      if (state.game !== 'all' && entry.games.indexOf(state.game) === -1) return false;
      if (state.letter !== 'all') {
        var first = entry.name.charAt(0).toUpperCase();
        if (state.letter === '#') {
          if (/[A-Z]/.test(first)) return false;
        } else if (first !== state.letter) {
          return false;
        }
      }
      return true;
    }

    function render() {
      var visible = entries.filter(matches);
      grid.innerHTML = visible.map(function (entry, i) {
        var num = String(entry.rank + 1).padStart(2, '0');
        var tags = entry.tags.slice(0, 3).map(function (t) {
          return '<span class="chip chip--muted">' + PMSearch.escapeHtml(t) + '</span>';
        }).join('');
        var thumb = entry.image
          ? '<span class="idx-card__thumb"><img src="../' + PMSearch.escapeHtml(entry.image) + '" alt="Story sprite of ' + PMSearch.escapeHtml(entry.name) + '" loading="lazy" decoding="async"></span>'
          : '';
        return '' +
          '<a class="idx-card" href="character.html?id=' + entry.id + '">' +
            thumb +
            '<span class="idx-card__main">' +
              '<span class="idx-card__top">' +
                '<span class="idx-card__num">ENTRY ' + num + '</span>' +
                '<span class="chip chip--gold">' + PMSearch.escapeHtml(GAME_LABEL[entry.games[0]] || 'Series') + '</span>' +
              '</span>' +
              '<h3 class="idx-card__name">' + PMSearch.escapeHtml(entry.name) + '</h3>' +
              '<p class="idx-card__role">' + PMSearch.escapeHtml(entry.subtitle) + '</p>' +
              '<span class="idx-card__tags">' + tags + '</span>' +
            '</span>' +
          '</a>';
      }).join('');

      if (countEl) {
        countEl.textContent = visible.length === entries.length
          ? entries.length + ' entries'
          : visible.length + ' of ' + entries.length + ' entries';
      }
      if (emptyEl) emptyEl.hidden = visible.length > 0;
    }

    $$('.filter-btn[data-game]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        state.game = btn.dataset.game;
        $$('.filter-btn[data-game]').forEach(function (b) {
          b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
        });
        render();
      });
    });

    if (alphaBar) {
      var letters = ['all'].concat('ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split(''));
      alphaBar.innerHTML = letters.map(function (L) {
        var label = L === 'all' ? 'All' : L;
        var pressed = L === 'all' ? 'true' : 'false';
        return '<button type="button" data-letter="' + L + '" aria-pressed="' + pressed + '">' + label + '</button>';
      }).join('');
      alphaBar.addEventListener('click', function (e) {
        var btn = e.target.closest('button[data-letter]');
        if (!btn) return;
        state.letter = btn.dataset.letter;
        $$('button', alphaBar).forEach(function (b) {
          b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
        });
        render();
      });
    }

    /* Deep link: characters.html#sinners filters to Limbus Company. */
    var hash = window.location.hash;
    if (hash === '#sinners') {
      var limbusBtn = $('.filter-btn[data-game="limbus-company"]');
      if (limbusBtn) limbusBtn.click();
    } else if (hash === '#sephirot' || hash === '#patrons') {
      var ruinaBtn = $('.filter-btn[data-game="library-of-ruina"]');
      if (ruinaBtn) ruinaBtn.click();
    } else {
      render();
    }
  }

  /* =======================================================================
     Single character article (pages/character.html?id=…)
     ======================================================================= */
  function initCharacterPage() {
    var mount = $('#character-article');
    if (!mount) return;

    var chars = window.PM_CHARACTERS || {};
    var params = new URLSearchParams(window.location.search);
    var id = (params.get('id') || 'dante').toLowerCase();

    if (!chars[id]) {
      var fallback = $('#character-missing');
      mount.innerHTML = '';
      if (fallback) {
        fallback.hidden = false;
        var list = $('#character-suggestions');
        if (list) {
          list.innerHTML = (window.PM_CHARACTER_ORDER || []).filter(function (k) { return chars[k]; }).map(function (k) {
            return '<li><a href="character.html?id=' + k + '">' + PMSearch.escapeHtml(chars[k].name) + '</a> — ' +
              PMSearch.escapeHtml(chars[k].subtitle) + '</li>';
          }).join('');
        }
      }
      document.title = 'Character not found · Project Moon Archive';
      return;
    }

    var c = chars[id];
    var esc = PMSearch.escapeHtml;
    var gamesLabel = { 'lobotomy-corporation': 'Lobotomy Corporation', 'library-of-ruina': 'Library of Ruina', 'limbus-company': 'Limbus Company' };

    document.title = c.name + ' · Project Moon Archive';

    /* breadcrumb + title */
    var crumb = $('#crumb-name');
    if (crumb) crumb.textContent = c.name;

    var gameTags = (c.games || []).map(function (g) {
      return '<span class="chip chip--burgundy">' + esc(gamesLabel[g] || g) + '</span>';
    }).join(' ');

    var meta = [
      '<span class="article-meta__item">Updated <time datetime="' + esc(c.updated) + '">' + esc(formatDate(c.updated)) + '</time></span>',
      '<span class="article-meta__item">' + (c.sections.length + 2) + ' sections</span>',
      '<span class="article-meta__item">' + (c.sources ? c.sources.length : 0) + ' sources</span>'
    ].join('');

    var body = c.sections.map(function (s, i) {
      return '<h2 id="' + s.id + '"><span class="h2-num">' + String(i + 1).padStart(2, '0') + '</span>' + esc(s.title) + '</h2>\n' + s.html;
    }).join('\n');

    var related = (c.related || []).map(function (rid) {
      var target = (window.PM_ARTICLES || []).filter(function (a) { return a.id === rid; })[0];
      var other = chars[rid];
      var title = other ? other.name : (target ? target.title : rid);
      var cat = other ? 'Character' : (target ? (PMSearch.label[target.cat] || target.cat) : 'Article');
      var href = other
        ? 'character.html?id=' + rid
        : (target ? target.href.replace(/^pages\//, '') : '#');
      return '' +
        '<a class="related-card" href="' + href + '">' +
          '<span class="related-card__mark" aria-hidden="true">' + esc(title.charAt(0).toUpperCase()) + '</span>' +
          '<span class="related-card__body">' +
            '<span class="related-card__title">' + esc(title) + '</span>' +
            '<span class="related-card__cat">' + esc(cat) + '</span>' +
          '</span>' +
        '</a>';
    }).join('');

    var sources = (c.sources || []).map(function (src) {
      return '<li><a href="' + esc(src.url) + '" target="_blank" rel="noopener noreferrer">' + src.label + '</a>' +
        ' <span class="ref-kind">— ' + esc(src.kind) + '</span></li>';
    }).join('');

    var infoboxRows = (c.infobox || []).map(function (row) {
      return '<div class="infobox__row"><dt>' + esc(row[0]) + '</dt><dd>' + row[1] + '</dd></div>';
    }).join('');

    var tagHtml = (c.tags || []).map(function (t) {
      return '<span class="chip chip--muted">' + esc(t) + '</span>';
    }).join('');

    mount.innerHTML = '' +
      '<div class="page-notice">' +
        '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16.2v.1"/></svg>' +
        '<span><strong>Editorial note.</strong> Article text is compiled from the official game listings, Wikipedia summaries and community wikis listed under <a href="#references">Sources</a>. Story spoilers are confined to marked sections. Illustrations are official game art, downloaded from the community wiki mirrors credited below.</span>' +
      '</div>' +

      '<header class="article-head">' +
        '<p class="eyebrow">Character article</p>' +
        '<h1 class="article-title">' + esc(c.name) + '</h1>' +
        '<p class="article-sub">' + esc(c.subtitle) + '</p>' +
        '<div class="article-meta">' + meta + '</div>' +
      '</header>' +

      '<figure class="' + (c.wide ? 'article-figure article-figure--art' : 'article-figure article-figure--contain') + '">' +
        '<img src="../' + esc(c.wide || c.image) + '" alt="Official artwork of ' + esc(c.name) + ' from ' + esc(c.gameLabel || 'Project Moon') + '" loading="eager" decoding="async">' +
        '<figcaption>' + esc(c.imageCaption) + '</figcaption>' +
      '</figure>' +

      '<p class="lead">' + c.lead + '</p>' +

      '<nav class="toc" aria-labelledby="toc-heading" data-toc>' +
        '<div class="toc__head"><h2 id="toc-heading">Contents</h2>' +
        '<button type="button" class="toc__toggle" aria-expanded="true" aria-controls="toc-list">Hide</button></div>' +
        '<ol class="toc__list" id="toc-list"></ol>' +
      '</nav>' +

      '<div class="prose">' + body +
        '<div class="references" id="references">' +
          '<h2>Sources and references</h2>' +
          '<p class="ref-intro">Primary sources are preferred: official store pages and the games themselves. Community wikis are used only to corroborate details that the primary material states less precisely, and are labelled as secondary.</p>' +
          '<ol class="ref-list">' + sources + '</ol>' +
          '<div class="callout callout--source"><strong class="callout__title">How to read these sources</strong>' +
          '<p>Anything unverifiable has been left out rather than guessed. Where the games withhold a detail until late in the story, this article marks it as a spoiler instead of stating it in the summary.</p></div>' +
        '</div>' +

        '<section class="related" aria-labelledby="related-heading">' +
          '<h2 id="related-heading">Related articles</h2>' +
          '<div class="related__grid">' + related + '</div>' +
        '</section>' +

        '<nav class="page-nav" aria-label="Article navigation">' +
          '<a href="characters.html"><span>Back to</span><b>Character index</b></a>' +
          '<a class="is-next" href="lore.html"><span>Continue to</span><b>Story &amp; lore</b></a>' +
        '</nav>' +
      '</div>' +

      /* right rail content is appended into the existing rail */
      '<template id="character-infobox">' +
        '<div class="infobox">' +
          '<div class="infobox__head"><span class="infobox__eyebrow">Character</span>' +
          '<h2 class="infobox__title">' + esc(c.name) + '</h2></div>' +
          '<div class="infobox__stage">' +
            '<img src="../' + esc(c.image) + '" alt="Story sprite of ' + esc(c.name) + '" loading="lazy" decoding="async">' +
          '</div>' +
          '<p class="infobox__caption">Story sprite &middot; official game art</p>' +
          '<dl class="infobox__data">' + infoboxRows + '</dl>' +
          '<div class="infobox__tags">' + tagHtml + '</div>' +
        '</div>' +
      '</template>' +
      '<template id="character-games">' + gameTags + '</template>';

    var rail = $('#rail-mount');
    var tpl = $('#character-infobox');
    if (rail && tpl) rail.insertBefore(tpl.content.cloneNode(true), rail.firstChild);

    var gameMount = $('#rail-games');
    var gameTpl = $('#character-games');
    if (gameMount && gameTpl) gameMount.innerHTML = gameTpl.content ? gameTpl.content.textContent : c.games.length ? '' : '';
    if (gameMount) {
      gameMount.innerHTML = (c.games || []).map(function (g) {
        return '<li><a href="games.html#' + (g === 'lobotomy-corporation' ? 'lobotomy' : g === 'library-of-ruina' ? 'ruina' : 'limbus') + '">' + esc(gamesLabel[g] || g) + '</a></li>';
      }).join('');
    }

    var railRelated = $('#rail-related');
    if (railRelated) {
      railRelated.innerHTML = (c.related || []).slice(0, 5).map(function (rid) {
        var other = chars[rid];
        var target = (window.PM_ARTICLES || []).filter(function (a) { return a.id === rid; })[0];
        var title = other ? other.name : (target ? target.title : rid);
        var href = other
          ? 'character.html?id=' + rid
          : (target && target.href ? target.href.replace(/^pages\//, '') : '#');
        return '<li><a href="' + href + '">' + esc(title) + '</a></li>';
      }).join('');
    }

    var updatedEl = $('#rail-updated');
    if (updatedEl) {
      updatedEl.textContent = formatDate(c.updated);
    }
  }

  function formatDate(iso) {
    var months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    var parts = String(iso).split('-');
    if (parts.length !== 3) return iso;
    var d = new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]));
    return d.getDate() + ' ' + months[d.getMonth()] + ' ' + d.getFullYear();
  }

  /* ----------------------------- bootstrap ----------------------------- */
  function boot() {
    initNavToggle();
    initActiveNav();
    initSidebar();
    initMobileSearch();
    initYear();
    initToTop();
    initReveal();
    initCharacterIndex();
    initCharacterPage();
    initToc();

    if (window.PMSearch) {
      window.PMSearch.mountHeader($('.search'));
      window.PMSearch.renderSearchPage($('#search-page'));
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
