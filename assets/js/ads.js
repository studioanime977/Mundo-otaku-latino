(() => {
  'use strict';

  // ═══════════════════════════════════════════════════════════════
  //  MONETAG ADS — Mundo Otaku Latino
  //  6 zonas activas + Service Worker Push Notifications
  // ═══════════════════════════════════════════════════════════════

  const ENABLE_ADS = true;

  // --- ZONAS MONETAG (TODAS DEL USUARIO) ---
  const ZONES = {
    inPagePush:    '10450196',  // In-Page Push (Joyful)
    vignette:      '10450191',  // Vignette Banner (Golden)
    popunder:      '10450172',  // OnClick Popunder (Pungent MULTI)
    inPageMulti:   '10450173',  // In-Page Push (Pungent MULTI)
    vignetteMulti: '10450174',  // Vignette Banner (Pungent MULTI)
    pushNotif:     '10450175',  // Push Notifications (Pungent MULTI)
  };

  // --- SDK OFICIAL MONETAG ---
  const MONETAG_SDK = 'https://libtl.com/sdk.js';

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

  // --- INJECT MONETAG ZONE ---
  function injectZone(zone) {
    try {
      (function (s) {
        s.dataset.zone = zone;
        s.src = MONETAG_SDK;
      })(
        [document.documentElement, document.body]
          .filter(Boolean)
          .pop()
          .appendChild(document.createElement('script'))
      );
    } catch (e) {
      console.error('[Ads] Zone injection error:', zone, e);
    }
  }

  // --- MAIN AD INIT ---
  function initAds() {
    if (!ENABLE_ADS || isBot() || !shouldRunAds()) {
      console.log('[Ads] Disabled for this page');
      return;
    }

    console.log('[Ads] Injecting Monetag zones...');

    // 1. In-Page Push (Joyful)
    injectZone(ZONES.inPagePush);

    // 2. Vignette Banner (Golden)
    injectZone(ZONES.vignette);

    // 3. Popunder OnClick (Pungent MULTI)
    injectZone(ZONES.popunder);

    // 4. In-Page Push MULTI (Pungent)
    injectZone(ZONES.inPageMulti);

    // 5. Vignette MULTI (Pungent)
    injectZone(ZONES.vignetteMulti);

    // 6. Push Notifications (Pungent MULTI)
    injectZone(ZONES.pushNotif);

    console.log('[Ads] All 6 Monetag zones injected ✓');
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
