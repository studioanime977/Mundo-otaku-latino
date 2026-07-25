# 🎬 Integración TeraBox - Mundo Otaku Latino

## 📋 Visión General

Este documento explica cómo integrar el reproductor de TeraBox en el sitio web Mundo Otaku Latino. TeraBox es un servicio de almacenamiento en la nube que permite almacenar y compartir videos de alta calidad.

## 🎯 Características

- ✅ **Reproducción directa** - Los videos se reproducen sin descargar
- ✅ **Player embebido** - Usa un servicio externo para el reproductor
- ✅ **Detección automática** -识别 URLs de TeraBox automáticamente
- ✅ **Compatible con sistema existente** - Se integra con el selector de servidores actual
- ✅ **Overlays de carga/error** - Experiencia de usuario pulida
- ✅ **Soporte para múltiples calidades** - El player externo maneja diferentes calidades

## 📁 Estructura de Archivos

```
assets/js/
├── terabox-player.js          # Script principal de TeraBox
├── server-selector.js         # Selector de servidores (existente)
├── player-enhancements.js     # Mejoras del reproductor (existente)
└── main.js                    # Script principal (existente)

docs/
└── terabox-integration.md     # Esta documentación

public/anime/naruto/
├── classic.html               # Página original
├── classic-terabox-demo.html  # Demo con TeraBox integrado
└── demo-terabox.html          # Demo interactivo del sistema
```

## 🚀 Instalación

### 1. Agregar Script

Agregar el siguiente script en el `<head>` o antes del cierre de `</body>`:

```html
<script src="../../../assets/js/terabox-player.js"></script>
```

### 2. Agregar Botón de Servidor

En la sección `.server-grid`, agregar el botón de TeraBox:

```html
<!-- TeraBox -->
<a href="#" class="server-card" data-server="TeraBox" data-url-lat="#" data-url-sub="#" aria-label="TeraBox">
  <img src="../../../ico/terabox.png" alt="TeraBox">
  <span>TeraBox</span>
</a>
```

### 3. Actualizar Estructura de Episodios

En el objeto de cada episodio, agregar la propiedad `tera`:

```javascript
const episodes = [
  {
    num: 1,
    title: "Episodio 1",
    op1: "https://mixdrop.to/e/...",    // MixDrop
    op2: "https://streamtape.com/e/...", // StreamTape
    tera: "https://1024terabox.com/s/ABC123"  // TeraBox
  },
  // ... más episodios
];
```

### 4. Actualizar Función de Aplicación

En la función `applyEpisodeToServerGrid`, agregar soporte para TeraBox:

```javascript
function applyEpisodeToServerGrid(ep) {
  const mixdropCard = document.querySelector('.server-card[data-server="MixDrop"]');
  const streamtapeCard = document.querySelector('.server-card[data-server="StreamTape"]');
  const teraboxCard = document.querySelector('.server-card[data-server="TeraBox"]');
  
  if (mixdropCard) {
    mixdropCard.setAttribute('data-url-lat', ep.op1 || '#');
    mixdropCard.setAttribute('data-url-sub', '#');
  }
  if (streamtapeCard) {
    streamtapeCard.setAttribute('data-url-lat', ep.op2 || '#');
    streamtapeCard.setAttribute('data-url-sub', '#');
  }
  if (teraboxCard) {
    teraboxCard.setAttribute('data-url-lat', ep.tera || '#');
    teraboxCard.setAttribute('data-url-sub', '#');
  }
}
```

## 🔧 Configuración

### URLs de TeraBox Soportadas

El sistema detecta automáticamente las siguientes URLs:

```javascript
const CONFIG = {
  domains: [
    'terabox.com',
    '1024terabox.com',
    'terabox.com/s/',
    '1024tera.com',
    'terasharelink.com',
    'teraboxcdn.com'
  ]
};
```

### Player Externo

Se usa el servicio `sannjay.tech/TeraBox/player.html` para generar el player embebido:

```javascript
const CONFIG = {
  embedApi: 'https://sannjay.tech/TeraBox/player.html',
  playerConfig: {
    width: '100%',
    height: '480px',
    allowFullscreen: true,
    allow: 'autoplay; fullscreen; picture-in-picture'
  }
};
```

## 📖 API del Script

### Métodos Principales

```javascript
// Cargar un video de TeraBox
TeraBoxPlayer.loadVideo('https://1024terabox.com/s/ABC123');

// Limpiar el reproductor
TeraBoxPlayer.clear();

// Reintentar carga
TeraBoxPlayer.retry();

// Obtener estado actual
const state = TeraBoxPlayer.getState();
console.log(state); // { currentUrl, isActive, isLoading, error }

// Verificar si una URL es de TeraBox
const isTeraBox = TeraBoxPlayer.isTeraBoxUrl('https://1024terabox.com/s/ABC123');

// Extraer ID de una URL de TeraBox
const id = TeraBoxPlayer.extractTeraBoxId('https://1024terabox.com/s/ABC123');
```

### Eventos

El script emite eventos en la consola para debugging:

```javascript
// Cuando el video carga exitosamente
console.log('[TeraBox Player] Video cargado exitosamente');

// Cuando inicia la carga
console.log('[TeraBox Player] Cargando video:', teraboxUrl);

// Cuando se inicializa
console.log('[TeraBox Player] Inicializado correctamente');
```

## 🎨 Estilos CSS

### Overlay de Carga

```css
.terabox-loading {
  position: absolute;
  inset: 0;
  background: rgba(0, 0, 0, 0.8);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  z-index: 10;
  border-radius: 12px;
}
```

### Overlay de Error

```css
.terabox-error {
  position: absolute;
  inset: 0;
  background: rgba(0, 0, 0, 0.9);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  z-index: 10;
  border-radius: 12px;
  padding: 20px;
  text-align: center;
}
```

### Animaciones

```css
@keyframes spin {
  to { transform: rotate(360deg); }
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}
```

## 🔍 Ejemplo Completo

### HTML Completo

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <title>Ejemplo TeraBox</title>
  <link rel="stylesheet" href="../../../css/design-system.css">
</head>
<body>
  <main class="container">
    <div class="player-selector">
      <!-- Selector de idioma -->
      <div class="language-toggle">
        <button class="lang-btn" data-language="lat">Latino</button>
      </div>

      <!-- Selector de servidores -->
      <div class="server-grid">
        <a href="#" class="server-card" data-server="MixDrop" data-url-lat="#">
          <img src="../../../ico/mixdrop.webp" alt="MixDrop">
          <span>MixDrop</span>
        </a>
        <a href="#" class="server-card" data-server="TeraBox" data-url-lat="#">
          <img src="../../../ico/terabox.png" alt="TeraBox">
          <span>TeraBox</span>
        </a>
      </div>

      <!-- Player -->
      <div class="player-frame-wrap">
        <iframe id="player-frame" src="about:blank" allow="autoplay; fullscreen"></iframe>
      </div>
    </div>
  </main>

  <script src="../../../assets/js/server-selector.js"></script>
  <script src="../../../assets/js/terabox-player.js"></script>

  <script>
    const episodes = [
      { num: 1, title: "Ep 1", op1: "#", tera: "https://1024terabox.com/s/ABC123" }
    ];

    function applyEpisodeToServerGrid(ep) {
      const teraboxCard = document.querySelector('.server-card[data-server="TeraBox"]');
      if (teraboxCard) {
        teraboxCard.setAttribute('data-url-lat', ep.tera || '#');
      }
    }

    // Cargar primer episodio
    if (episodes.length > 0) {
      applyEpisodeToServerGrid(episodes[0]);
    }
  </script>
</body>
</html>
```

## 🐛 Solución de Problemas

### El botón de TeraBox no aparece

1. Verificar que el script `terabox-player.js` esté cargado
2. Verificar que el botón tenga la clase `server-card` y `data-server="TeraBox"`
3. Verificar que no haya errores en la consola

### El video no carga

1. Verificar que la URL sea válida de TeraBox
2. Verificar que el servicio `sannjay.tech` esté disponible
3. Verificar la consola para errores

### El player no se muestra

1. Verificar que el iframe tenga el id `player-frame`
2. Verificar que el `div.player-frame-wrap` exista
3. Verificar que no haya CSS que oculte el player

## 📝 Notas Importantes

1. **Servicio Externo**: Se usa `sannjay.tech` como servicio de embed. Si este servicio cae, el player no funcionará.

2. **Calidad de Video**: La calidad del video depende del servicio externo y de la conexión del usuario.

3. **Compatibilidad**: El player funciona en todos los navegadores modernos (Chrome, Firefox, Safari, Edge).

4. **Mobile**: El player es responsive y funciona en dispositivos móviles.

5. **Ads**: Los anuncios se muestran antes y después del video, pero no durante la reproducción.

## 🔄 Actualizaciones Futuras

- [ ] Soporte para subtítulos embebidos
- [ ] Selector de calidad de video
- [ ] Modo picture-in-picture nativo
- [ ] Integración con API de TeraBox (cuando esté disponible)
- [ ] Soporte para listas de reproducción

## 📞 Soporte

Para reportar problemas o solicitar nuevas funcionalidades, crear un issue en el repositorio.

---

**Última actualización**: 24 de julio de 2026
**Versión**: 1.0.0
**Autor**: Mundo Otaku Latino Team