/**
 * main.js — Mundo Otaku Latino
 * Global: hamburger menu, navbar scroll, shared utilities
 */
(function () {
  'use strict';

  /* ── HAMBURGER MENU ────────────────────────────────────────── */
  // Support both ID conventions: menuBtn/navMenu (anime pages) and menu-btn/nav-menu (index/catalogo)
  var menuBtn = document.getElementById('menuBtn') || document.getElementById('menu-btn');
  var navMenu = document.getElementById('navMenu') || document.getElementById('nav-menu');

  if (menuBtn && navMenu) {
    menuBtn.addEventListener('click', function () {
      var isOpen = navMenu.classList.toggle('active');
      menuBtn.setAttribute('aria-expanded', String(isOpen));
      document.body.classList.toggle('no-scroll', isOpen);
    });

    // Close menu when a link is clicked
    navMenu.querySelectorAll('.navbar__link').forEach(function (link) {
      link.addEventListener('click', function () {
        navMenu.classList.remove('active');
        menuBtn.setAttribute('aria-expanded', 'false');
        document.body.classList.remove('no-scroll');
      });
    });

    // Close menu on Escape key
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && navMenu.classList.contains('active')) {
        navMenu.classList.remove('active');
        menuBtn.setAttribute('aria-expanded', 'false');
        document.body.classList.remove('no-scroll');
        menuBtn.focus();
      }
    });
  }

  /* ── NAVBAR SCROLL EFFECT ──────────────────────────────────── */
  var navbar = document.getElementById('navbar');
  if (navbar) {
    var scrollThreshold = 50;
    var ticking = false;

    function onScroll() {
      if (!ticking) {
        window.requestAnimationFrame(function () {
          if (window.scrollY > scrollThreshold) {
            navbar.classList.add('scrolled');
          } else {
            navbar.classList.remove('scrolled');
          }
          ticking = false;
        });
        ticking = true;
      }
    }

    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll(); // initial check
  }

  /* ── SMOOTH REVEAL ON SCROLL (optional) ────────────────────── */
  var revealEls = document.querySelectorAll('.reveal');
  if (revealEls.length > 0 && 'IntersectionObserver' in window) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('revealed');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });

    revealEls.forEach(function (el) { observer.observe(el); });
  }

})();
