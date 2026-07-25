// Data de anime
const data = [
  { place: 'Serie', title: 'ATTACK', title2: 'ON TITAN', description: 'Explora todas las temporadas y especiales.', image: '../../img/Attack on Titan S1.webp', href: '../anime/attack-on-titan/attack-on-titan.html' },
  { place: 'Serie', title: 'BOKU', title2: 'NO HERO', description: 'Temporadas completas disponibles.', image: '../../img/BokunoHeroAcademia S1.webp', href: '../anime/boku-no-hero-academia/boku-no-hero-academia.html' },
  { place: 'Serie', title: 'BORUTO', title2: 'NEXT GENERATIONS', description: 'Sub Español (MEGA).', image: '../../img/Boruto Next Generations.webp', href: '../anime/boruto/boruto.html' },
  { place: 'Serie', title: 'BUNGO', title2: 'STRAY DOGS', description: 'Todas las temporadas.', image: '../../img/Bungou Stray Dogs S1.webp', href: '../anime/bungo-stray-dogs/bungo-stray-dogs.html' },
  { place: 'Serie', title: 'CHAINSAW', title2: 'MAN', description: 'Temporada 1.', image: '../../img/Chainsaw Man S1.webp', href: '../anime/chainsaw-man/chainsaw-man.html' },
  { place: 'Serie', title: 'CLASSROOM', title2: 'OF THE ELITE', description: 'Temporadas 1 y 2.', image: '../../img/classroom of the elite  season 1.webp', href: '../anime/classroom-of-the-elite/classroom-of-the-elite.html' },
  { place: 'Serie', title: 'DANMACHI', title2: '', description: 'Temporada 1.', image: '../../img/DanMachi tem 1.webp', href: '../anime/danmachi/danmachi.html' },
  { place: 'Serie', title: 'DEMON', title2: 'SLAYER', description: 'Serie y películas.', image: '../../img/Kimetsu No Yaiba temporada 1.webp', href: '../anime/demon-slayer/demon-slayer.html' },
  { place: 'Serie', title: 'DRAGON', title2: 'BALL', description: 'Serie Z.', image: '../../img/Dragon Ball Z.webp', href: '../anime/dragon-ball/dragon-ball.html' },
  { place: 'Serie', title: 'DB', title2: 'HEROES', description: 'Todas las temporadas.', image: '../../img/DRAGON BALL HEROES.webp', href: '../anime/dragon-ball-heroes/dragon-ball-heroes.html' },
  { place: 'Serie', title: 'EVEN', title2: 'GIVEN', description: 'Temporada 1.', image: '../../img/Even Given the Worthless tem 1.webp', href: '../anime/even-given-the-worthless/even-given-the-worthless.html' },
  { place: 'Serie', title: 'HORIMIYA', title2: '', description: 'Temporada 1.', image: '../../img/horimiya-the-missing-pieces-key-visual-tall.webp', href: '../anime/horimiya/horimiya.html' },
  { place: 'Película', title: 'HOTARUBI', title2: 'NO MORI E', description: 'Película.', image: '../../img/Hotarubi no Mori e.webp', href: '../anime/hotarubi-no-mori-e/movie.html' },
  { place: 'Serie', title: 'JUJUTSU', title2: 'KAISEN', description: 'Temporadas y película 0.', image: '../../img/Jujutsu Kaisen S1.webp', href: '../anime/jujutsu-kaisen/jujutsu-kaisen.html' },
  { place: 'Película', title: 'K-POP', title2: 'DEMON HUNTER', description: 'Película 1.', image: '../../img/Las guerras K-Pop Demon Hunters.webp', href: '../anime/k-pop-demon-hunter/k-pop-demon-hunter.html' },
  { place: 'Serie', title: 'KONO', title2: 'OTO TOMARE', description: 'Temporada 1.', image: '../../img/Kono oto tomaré Season 1.webp', href: '../anime/kono-oto-tomare/kono-oto-tomare.html' },
  { place: 'Serie', title: 'MASHLE', title2: '', description: 'Temporadas 1 y 2.', image: '../../img/Mashle  temporada 1.webp', href: '../anime/mashle/mashle.html' },
  { place: 'Serie', title: 'MOB', title2: 'PSYCHO 100', description: 'Serie completa.', image: '../../img/Mob Psycho 100 S1.webp', href: '../anime/mob-psycho-100/mob-psycho-100.html' },
  { place: 'Serie', title: 'MUSHOKU', title2: 'TENSEI', description: 'Temporadas 1 y 2.', image: '../../img/Mushoku Tensei tem 1.webp', href: '../anime/mushoku-tensei/mushoku-tensei.html' },
  { place: 'Serie', title: 'NANATSU', title2: 'NO TAIZAI', description: 'Todas las temporadas.', image: '../../img/Nanatsu no taizai TEM  1.webp', href: '../anime/nanatsu-no-taizai/nanatsu-no-taizai.html' },
  { place: 'Serie', title: 'NARUTO', title2: '', description: 'Clásico y más.', image: '../../img/Naruto Classic.webp', href: '../anime/naruto/naruto.html' },
  { place: 'Serie', title: 'NAZO', title2: 'NO KANOJO X', description: 'Temporada 1.', image: '../../img/NAZO NO KANOJO X S1.webp', href: '../anime/nazo-no-kanojo-x/nazo-no-kanojo-x.html' },
  { place: 'Serie', title: 'ONE', title2: 'PIECE', description: 'Serie.', image: '../../img/One Piece East Blue.webp', href: '../anime/one-piece/one-piece.html' },
  { place: 'Serie', title: 'ONE', title2: 'PUNCH MAN', description: 'Temporada 1.', image: '../../img/One Punch Man S1.webp', href: '../anime/one-punch-man/one-punch-man.html' },
  { place: 'Serie', title: 'OWARI', title2: 'NO SERAPH', description: 'Temporadas 1 y 2.', image: '../../img/Owari no Seraph portada s1.webp', href: '../anime/owari-no-seraph/owari-no-seraph.html' },
  { place: 'Serie', title: 'PAPA NO', title2: 'IUKOTO O KIKINASAI', description: 'Temporada 1.', image: '../../img/Papa no Iukoto o Kikinasai.webp', href: '../anime/papa-no-iukoto-o-kikinasai/papa-no-iukoto-o-kikinasai.html' },
  { place: 'Serie', title: 'RE', title2: 'ZERO', description: 'Temporadas 1–3.', image: '../../img/rezeroS1.webp', href: '../anime/re-zero/re-zero.html' },
  { place: 'Serie', title: 'SAKAMOTO', title2: 'DAYS', description: 'Temporadas.', image: '../../img/sakamoto-days-art.webp', href: '../anime/sakamoto-days/sakamoto-days.html' },
  { place: 'Película', title: 'SAO', title2: 'PROGRESSIVE', description: 'Películas.', image: '../../img/Sword Art Online Progressive Movie.webp', href: '../anime/sao-progressive/sao-progressive.html' },
  { place: 'Serie', title: 'SHUUMATSU', title2: 'NO VALKYRIE', description: 'Temporadas.', image: '../../img/shuumatsu no valkyrie Temporada 2.webp', href: '../anime/shuumatsu-no-valkyrie/shuumatsu-no-valkyrie.html' },
  { place: 'Serie', title: 'SOLO', title2: 'LEVELING', description: 'Temporadas.', image: '../../img/Solo Leveling season 1.webp', href: '../anime/solo-leveling/solo-leveling.html' },
  { place: 'Serie', title: 'SUPERMAN', title2: '2025', description: 'Serie.', image: '../../img/superman 2025.webp', href: '../anime/superman2025/superman2025.html' },
  { place: 'Serie', title: 'TOKYO', title2: 'GHOUL', description: 'Serie y más.', image: '../../img/Tokyo Ghoul S1.webp', href: '../anime/tokyo-ghoul/tokyo-ghoul.html' },
  { place: 'Película', title: 'TU', title2: 'NOMBRE', description: 'Película y ficha.', image: '../../img/tu-nombre.webp', href: '../anime/tu-nombre/tu-nombre.html' },
  { place: 'Serie', title: 'URUSEI', title2: 'YATSURA', description: 'Temporada 1.', image: '../../img/Urusei Yatsura temporada 1.webp', href: '../anime/urusei-yatsura/urusei-yatsura.html' }
];

// Variables globales para filtros
let currentFilter = 'all';
let currentSearchTerm = '';

// Renderizar grid de catálogo con anuncios intercalados
function renderGrid(filteredData = data) {
  const grid = document.getElementById('catalog-grid');
  const noResults = document.getElementById('noResults');
  const resultsCount = document.getElementById('resultsCount');

  if (!grid) return;

  // Actualizar contador
  if (resultsCount) {
    resultsCount.querySelector('span').textContent = filteredData.length;
  }

  // Mostrar/ocultar sin resultados
  if (filteredData.length === 0) {
    grid.style.display = 'none';
    if (noResults) noResults.style.display = 'block';
  } else {
    grid.style.display = 'grid';
    if (noResults) noResults.style.display = 'none';
  }

  // Construir HTML — cards usan clases del design-system
  let gridHTML = '';
  const adContainers = [];

  filteredData.forEach((item, index) => {
    const fullTitle = `${item.title} ${item.title2}`.trim();
    gridHTML += `
      <a href="${item.href}" class="anime-card" style="text-decoration:none; color:inherit;">
        <div class="anime-card__poster">
          <img src="${item.image}" alt="${fullTitle}" loading="lazy">
          <div class="anime-card__play">
            <svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>
          </div>
        </div>
        <div class="anime-card__info">
          <h3 class="anime-card__title">${fullTitle}</h3>
          <div class="anime-card__meta">
            <span>${item.place}</span>
            <span>·</span>
            <span>${item.description}</span>
          </div>
        </div>
      </a>
    `;

    // Ad placeholder cada 8 items
    if ((index + 1) % 8 === 0 && index !== filteredData.length - 1) {
      const adId = `ad-banner-cat-${index}`;
      gridHTML += `<div id="${adId}" class="ad-card" style="grid-column:1/-1;display:flex;justify-content:center;gap:16px;flex-wrap:wrap;padding:16px 0;"></div>`;
      adContainers.push(adId);
    }
  });

  grid.innerHTML = gridHTML;

  // Inyectar Monetag ads en placeholders
  adContainers.forEach(id => {
    const container = document.getElementById(id);
    if (!container) return;
    // In-Page Push via Monetag (SDK oficial)
    try {
      (function(s){s.dataset.zone='10450196';s.src='https://libtl.com/sdk.js'})
        (container.appendChild(document.createElement('script')));
    } catch(e) {}
  });
}

// Filtrado
function filterAnime() {
  let filtered = data;
  if (currentFilter !== 'all') {
    filtered = filtered.filter(item => item.place === currentFilter);
  }
  if (currentSearchTerm) {
    const term = currentSearchTerm.toLowerCase();
    filtered = filtered.filter(item => {
      const full = `${item.title} ${item.title2}`.toLowerCase();
      return full.includes(term) || item.description.toLowerCase().includes(term) || item.place.toLowerCase().includes(term);
    });
  }
  renderGrid(filtered);
}

// Inicializar búsqueda
function initSearch() {
  const searchInput = document.getElementById('searchInput');
  if (searchInput) {
    searchInput.addEventListener('input', (e) => {
      currentSearchTerm = e.target.value;
      filterAnime();
    });
  }
}

// Inicializar filtros
function initFilters() {
  const filterBtns = document.querySelectorAll('.filter-btn');
  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      currentFilter = btn.getAttribute('data-filter');
      filterAnime();
    });
  });
}

// Iniciar todo
renderGrid();
initSearch();
initFilters();
