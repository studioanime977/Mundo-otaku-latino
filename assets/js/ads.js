(() => {
  'use strict';

  // ═══════════════════════════════════════════════════════════════
  //  MONETAG ADS — Mundo Otaku Latino
  //  6 zonas activas + Service Worker Push Notifications
  // ═══════════════════════════════════════════════════════════════

  const ENABLE_ADS = true;

  // --- ZONAS MONETAG ---
  const ZONES = {
    inPagePush:    '10450196',  // In-Page Push (Joyful)
    vignette:      '10450191',  // Vignette Banner (Golden)
    // pushNotifications: '10450175'  // Push Notifications — handled by sw.js
    vignetteMulti: '10450174',  // Vignette Banner (Pungent MULTI)
    inPageMulti:   '10450173',  // In-Page Push (Pungent MULTI)
    popunder:      '10450172',  // OnClick Popunder (Pungent MULTI)
    extra:         '201113',    // Extra tag zone
  };

  // --- SCRIPT URLs MONETAG ---
  const SCRIPTS = {
    tag:     'https://nap5k.com/tag.min.js',
    vignette:'https://n6wxm.com/vignette.min.js',
    extra:   'https://quge5.com/88/tag.min.js',
  };

  // --- SEGURIDAD: OCULTAR ANUNCIOS A BOTS ---
  function isBot() {
    return /googlebot|bingbot|yandex|duckduckbot|slurp|bot/i.test(navigator.userAgent);
  }

  // --- PAGES WHERE ADS SHOULD NOT RUN ---
  function shouldRunAds() {
    const p = window.location.pathname.toLowerCase();
    if (p === '/' || (p.endsWith('/') && p.length <= 1)) return false;
    const noAds = ['politica-de-privacidad', 'aviso-legal', 'contacto', 'sitemap.xml', 'robots.txt'];
    return !noAds.some(x => p.endsWith(x) || p.includes('/' + x));
  }

  // --- INJECT A MONETAG SCRIPT ---
  function injectScript(url, zone, attrs = {}) {
    try {
      const s = document.createElement('script');
      s.dataset.zone = zone;
      s.src = url;
      if (attrs.async) s.async = true;
      if (attrs.cfasync === false) s.setAttribute('data-cfasync', 'false');
      (document.documentElement.appendChild.bind(document.documentElement))(s);
    } catch (e) {
      console.error('[Ads] Error injecting:', url, e);
    }
  }

  // --- INJECT VIA MONETAG STANDARD PATTERN (for tag.min.js) ---
  function injectTag(zone) {
    try {
      (function (s) {
        s.dataset.zone = zone;
        s.src = SCRIPTS.tag;
      })(
        [document.documentElement, document.body]
          .filter(Boolean)
          .pop()
          .appendChild(document.createElement('script'))
      );
    } catch (e) {
      console.error('[Ads] Tag injection error zone', zone, e);
    }
  }

  // --- INJECT VIA MONETAG VIGNETTE PATTERN ---
  function injectVignette(zone) {
    try {
      (function (s) {
        s.dataset.zone = zone;
        s.src = SCRIPTS.vignette;
      })(
        [document.documentElement, document.body]
          .filter(Boolean)
          .pop()
          .appendChild(document.createElement('script'))
      );
    } catch (e) {
      console.error('[Ads] Vignette injection error zone', zone, e);
    }
  }

  // --- MAIN AD INIT ---
  function initAds() {
    if (!ENABLE_ADS || isBot() || !shouldRunAds()) {
      console.log('[Ads] Disabled for this page');
      return;
    }

    console.log('[Ads] Injecting Monetag zones...');

    // 1. In-Page Push (Joyful) — always
    injectTag(ZONES.inPagePush);

    // 2. Vignette Banner (Golden) — always
    injectVignette(ZONES.vignette);

    // 3. In-Page Push MULTI (Pungent)
    injectTag(ZONES.inPageMulti);

    // 4. Vignette MULTI (Pungent)
    injectVignette(ZONES.vignetteMulti);

    // 5. Popunder OnClick (Pungent)
    injectTag(ZONES.popunder);

    // 6. Extra tag
    injectScript(SCRIPTS.extra, ZONES.extra, { async: true, cfasync: false });

    console.log('[Ads] All 5 Monetag zones + extra injected ✓');
  }

  // --- MOBILE MENU FIX (kept from original) ---
  function fixMobileMenu() {
    const header = document.querySelector('.header');
    const navContainer = document.querySelector('.nav-container');
    const navMenu = document.querySelector('.nav-menu');
    if (!header || !navContainer || !navMenu) return;
    if (document.querySelector('.mobile-menu-toggle')) return;

    const btn = document.createElement('button');
    btn.className = 'mobile-menu-toggle';
    btn.innerHTML = '☰';
    btn.setAttribute('aria-label', 'Abrir menú');
    btn.style.cssText = 'background:transparent;border:none;color:#fff;font-size:24px;cursor:pointer;display:none;';

    const style = document.createElement('style');
    style.textContent = `@media(max-width:768px){.mobile-menu-toggle{display:block!important;position:absolute;top:15px;right:15px;z-index:1100}.nav-container{position:relative}.nav-menu.active{display:flex!important;flex-direction:column;width:100%;position:absolute;top:60px;left:0;background:rgba(0,0,0,.95);padding:20px;z-index:1000;border-bottom:2px solid #6a5af9}}`;
    document.head.appendChild(style);
    navContainer.appendChild(btn);

    btn.onclick = (e) => {
      e.stopPropagation();
      navMenu.classList.toggle('active');
      btn.innerHTML = navMenu.classList.contains('active') ? '✕' : '☰';
    };

    document.addEventListener('click', (e) => {
      if (navMenu.classList.contains('active') && !navContainer.contains(e.target)) {
        navMenu.classList.remove('active');
        btn.innerHTML = '☰';
      }
    });
  }

  // --- BOOT ---
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => { initAds(); fixMobileMenu(); });
  } else {
    initAds();
    fixMobileMenu();
  }
})();
