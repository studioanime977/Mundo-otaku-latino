/**
 * PLAYER ENHANCEMENTS v1.1
 * Netflix-style navigation + Direct download button (via exe.io)
 * Hooks into existing: episodes[], currentEpisode, loadEpisode(), server-selector.js
 */
(() => {
  const SVG = {
    arrowLeft: `<svg viewBox="0 0 24 24" fill="currentColor"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></svg>`,
    arrowRight: `<svg viewBox="0 0 24 24" fill="currentColor"><path d="M10 6L8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"/></svg>`,
    download: `<svg viewBox="0 0 24 24" fill="currentColor"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>`,
  };

  // exe.io API — same as download pages
  const EXE_API = 'https://exe.io/st?api=110e7b6cbdf7a5aa354afb395e889c7aba3411c6&url=';

  function wrapWithExeIo(url) {
    if (!url || url === '#' || url === 'about:blank') return null;
    // Pass raw URL like download pages do (no encoding)
    return EXE_API + url;
  }

  // Wait for DOM
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  function init() {
    // Check if episodes data exists
    if (typeof episodes === 'undefined' || !Array.isArray(episodes) || episodes.length === 0) {
      return;
    }

    const frameWrap = document.querySelector('.player-frame-wrap');
    if (!frameWrap) return;

    // ── HIDE MEGA SERVER (prevent link theft) ──────────────
    document.querySelectorAll('.server-card').forEach(card => {
      const label = (card.getAttribute('aria-label') || '').toLowerCase();
      const img = card.querySelector('img');
      const imgSrc = img ? img.src.toLowerCase() : '';
      if (label.includes('mega') || imgSrc.includes('mega')) {
        card.style.display = 'none';
      }
    });

    // State
    let currentEpIndex = 0;
    let currentLang = null;
    let currentServerUrl = null;

    // ── NETFLIX NAV ──────────────────────────────────────────
    const navHTML = `
      <nav class="netflix-nav" aria-label="Navegación de episodios">
        <a class="netflix-nav__btn netflix-nav__btn--prev netflix-nav__disabled" id="nav-prev" href="#" role="button">
          <span class="netflix-nav__arrow">${SVG.arrowLeft}</span>
          <div class="netflix-nav__info">
            <span class="netflix-nav__label">Anterior</span>
            <span class="netflix-nav__title" id="nav-prev-title">—</span>
          </div>
        </a>
        <a class="netflix-nav__btn netflix-nav__btn--next netflix-nav__disabled" id="nav-next" href="#" role="button">
          <span class="netflix-nav__arrow">${SVG.arrowRight}</span>
          <div class="netflix-nav__info">
            <span class="netflix-nav__label">Siguiente</span>
            <span class="netflix-nav__title" id="nav-next-title">—</span>
          </div>
        </a>
      </nav>
    `;

    // ── DOWNLOAD BAR ────────────────────────────────────────
    const downloadHTML = `
      <div class="player-download-bar" id="player-download-bar">
        <a class="player-download-btn" id="player-download-btn" href="#" target="_blank" rel="noopener" style="display:none;">
          ${SVG.download}
          <span>Descargar Episodio</span>
        </a>
        <span class="player-download-info" id="player-download-info">Selecciona idioma y servidor para habilitar descarga</span>
      </div>
    `;

    // Inject after frameWrap
    frameWrap.insertAdjacentHTML('afterend', downloadHTML);
    frameWrap.insertAdjacentHTML('afterend', navHTML);

    // DOM refs
    const navPrev = document.getElementById('nav-prev');
    const navNext = document.getElementById('nav-next');
    const navPrevTitle = document.getElementById('nav-prev-title');
    const navNextTitle = document.getElementById('nav-next-title');
    const dlBtn = document.getElementById('player-download-btn');
    const dlInfo = document.getElementById('player-download-info');

    // ── HELPER: Get episode URL for a specific episode + server type ──
    function getEpisodeUrl(ep, serverType) {
      if (!ep) return null;
      // Try standard properties
      const props = {
        mixdrop: ['op1', 'op2', 'mx', 'mixdrop'],
        streamtape: ['st', 'st2', 'streamtape'],
        mega: ['mega', 'mg'],
        terabox: ['tera', 'terabox'],
        mediafire: ['mf', 'mediafire'],
        fembed: ['fembed', 'fd'],
        vidcloud: ['vc', 'vidcloud'],
      };
      const candidates = props[serverType] || [];
      for (const prop of candidates) {
        const url = ep[prop];
        if (url && url !== '#' && url !== '' && !url.includes('example.com')) {
          return normalizeUrl(url);
        }
      }
      return null;
    }

    function normalizeUrl(url) {
      if (!url) return null;
      url = url.trim();
      if (url === '#' || url === '' || url === 'about:blank') return null;
      // If it's just an ID (no protocol), build MixDrop or StreamTape URL
      if (!url.startsWith('http')) {
        // Check if it looks like a MixDrop code
        if (/^[a-z0-9]{8,}$/i.test(url)) {
          return `https://mixdrop.to/e/${url}`;
        }
        // StreamTape codes are also alphanumeric
        if (/^[A-Za-z0-9]{10,}$/.test(url)) {
          return `https://streamtape.com/e/${url}`;
        }
      }
      return url;
    }

    // ── HELPER: Detect active server from DOM ────────────────
    function getActiveServerType() {
      const activeCard = document.querySelector('.server-card.active');
      if (!activeCard) return null;
      const serverName = (activeCard.getAttribute('aria-label') || '').toLowerCase();
      if (serverName.includes('mix') || serverName.includes('mx')) return 'mixdrop';
      if (serverName.includes('stream') || serverName.includes('tape')) return 'streamtape';
      if (serverName.includes('mega')) return 'mega';
      if (serverName.includes('tera')) return 'terabox';
      if (serverName.includes('media')) return 'mediafire';
      if (serverName.includes('fembed') || serverName.includes('fd')) return 'fembed';
      if (serverName.includes('vid') || serverName.includes('vc')) return 'vidcloud';
      // Fallback: check data attributes
      const img = activeCard.querySelector('img');
      if (img) {
        const src = img.src.toLowerCase();
        if (src.includes('mix')) return 'mixdrop';
        if (src.includes('tape') || src.includes('stream')) return 'streamtape';
        if (src.includes('mega')) return 'mega';
        if (src.includes('tera')) return 'terabox';
      }
      return null;
    }

    // ── UPDATE NAV STATE ─────────────────────────────────────
    function updateNetflixNav() {
      currentEpIndex = episodes.findIndex(ep => ep.num === currentEpisode.num);
      if (currentEpIndex === -1) currentEpIndex = 0;

      // Previous
      if (currentEpIndex > 0) {
        const prev = episodes[currentEpIndex - 1];
        navPrev.classList.remove('netflix-nav__disabled');
        navPrevTitle.textContent = `Ep ${prev.num}${prev.title ? ': ' + prev.title : ''}`;
        navPrev.onclick = (e) => { e.preventDefault(); loadEpisode(prev); };
      } else {
        navPrev.classList.add('netflix-nav__disabled');
        navPrevTitle.textContent = '—';
        navPrev.onclick = null;
      }

      // Next
      if (currentEpIndex < episodes.length - 1) {
        const next = episodes[currentEpIndex + 1];
        navNext.classList.remove('netflix-nav__disabled');
        navNextTitle.textContent = `Ep ${next.num}${next.title ? ': ' + next.title : ''}`;
        navNext.onclick = (e) => { e.preventDefault(); loadEpisode(next); };
      } else {
        navNext.classList.add('netflix-nav__disabled');
        navNextTitle.textContent = '—';
        navNext.onclick = null;
      }
    }

    // ── UPDATE DOWNLOAD BUTTON ───────────────────────────────
    function updateDownloadButton() {
      const serverType = getActiveServerType();
      if (!serverType || !currentLang) {
        dlBtn.style.display = 'none';
        dlInfo.textContent = 'Selecciona idioma y servidor para habilitar descarga';
        dlInfo.style.display = '';
        return;
      }

      // Try all possible URL sources
      let url = getEpisodeUrl(currentEpisode, serverType);

      // Also check the active card's data attributes
      if (!url) {
        const activeCard = document.querySelector('.server-card.active');
        if (activeCard) {
          const rawUrl = currentLang === 'lat' ? activeCard.dataset.urlLat : activeCard.dataset.urlSub;
          const fallback = currentLang === 'lat' ? activeCard.dataset.fallbackLat : activeCard.dataset.fallbackSub;
          url = normalizeUrl(rawUrl) || normalizeUrl(fallback);
        }
      }

      if (url) {
        // Wrap with exe.io for monetization (same as download pages)
        const exeUrl = wrapWithExeIo(url);
        if (exeUrl) {
          dlBtn.href = exeUrl;
          dlBtn.style.display = '';
          dlInfo.style.display = 'none';
          currentServerUrl = url;
        } else {
          dlBtn.style.display = 'none';
          dlInfo.style.display = '';
          dlInfo.textContent = `Episodio ${currentEpisode.num} no disponible en ${serverType}`;
        }
      } else {
        dlBtn.style.display = 'none';
        dlInfo.style.display = '';
        dlInfo.textContent = `Episodio ${currentEpisode.num} no disponible en ${serverType}`;
      }
    }

    // ── HOOK INTO loadEpisode ────────────────────────────────
    const origLoadEpisode = window.loadEpisode;
    if (typeof origLoadEpisode === 'function') {
      window.loadEpisode = function(ep) {
        origLoadEpisode.call(window, ep);
        currentEpisode = ep;
        updateNetflixNav();
        updateDownloadButton();
      };
    }

    // ── HOOK INTO server-selector (lang + server clicks) ─────
    // Watch for language button clicks
    document.querySelectorAll('.lang-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        currentLang = btn.dataset.language;
        // Delay to let server-selector update DOM
        setTimeout(updateDownloadButton, 150);
      });
    });

    // Watch for server card clicks
    document.querySelectorAll('.server-card').forEach(card => {
      card.addEventListener('click', () => {
        setTimeout(updateDownloadButton, 150);
      });
    });

    // ── INITIAL STATE ────────────────────────────────────────
    if (typeof currentEpisode !== 'undefined' && currentEpisode) {
      updateNetflixNav();
      updateDownloadButton();
    }

    // Listen for keyboard shortcuts (prev/next with arrow keys)
    document.addEventListener('keydown', (e) => {
      if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') return;
      if (e.key === 'ArrowLeft' && currentEpIndex > 0) {
        loadEpisode(episodes[currentEpIndex - 1]);
      } else if (e.key === 'ArrowRight' && currentEpIndex < episodes.length - 1) {
        loadEpisode(episodes[currentEpIndex + 1]);
      }
    });
  }
})();
