# 🎬 Integración TeraBox - Mundo Otaku Latino

## 📋 Descripción

Sistema completo para integrar videos de TeraBox en el reproductor de Mundo Otaku Latino. Permite a los usuarios ver anime directamente desde TeraBox sin descargar.

## 🚀 Características

- ✅ **Reproducción directa** - Videos se reproducen sin descargar
- ✅ **Player embebido** - Usa servicio externo para el reproductor
- ✅ **Detección automática** - Identifica URLs de TeraBox automáticamente
- ✅ **Compatible con sistema existente** - Se integra con selector de servidores actual
- ✅ **Overlays de carga/error** - Experiencia de usuario pulida
- ✅ **Responsive** - Funciona en desktop y móvil
- ✅ **Configurable** - Archivo de configuración JSON

## 📁 Estructura de Archivos

```
Mundo-otaku-latino/
├── assets/js/
│   └── terabox-player.js          # Script principal
├── config/
│   └── terabox.json               # Configuración
├── docs/
│   └── terabox-integration.md     # Documentación completa
├── ico/
│   └── terabox.png                # Icono del servidor
├── scripts/
│   ├── migrate-terabox.ps1        # Script de migración
│   └── verify-terabox.ps1         # Script de verificación
└── public/anime/naruto/
    ├── classic-terabox-demo.html  # Demo completo
    └── demo-terabox.html          # Demo interactivo
```

## 🔧 Instalación Rápida

### 1. Copiar archivos

```bash
# Copiar script principal
cp assets/js/terabox-player.js /ruta/a/tu/proyecto/assets/js/

# Copiar configuración
cp config/terabox.json /ruta/a/tu/proyecto/config/

# Copiar icono
cp ico/terabox.png /ruta/a/tu/proyecto/ico/
```

### 2. Agregar en HTML

```html
<!-- En el head o antes de </body> -->
<script src="../../assets/js/terabox-player.js"></script>
```

### 3. Agregar botón de servidor

```html
<div class="server-grid">
  <!-- Servidores existentes -->
  <a href="#" class="server-card" data-server="MixDrop" data-url-lat="#">
    <img src="../../../ico/mixdrop.webp" alt="MixDrop">
    <span>MixDrop</span>
  </a>
  
  <!-- NUEVO: TeraBox -->
  <a href="#" class="server-card" data-server="TeraBox" data-url-lat="#">
    <img src="../../../ico/terabox.png" alt="TeraBox">
    <span>TeraBox</span>
  </a>
</div>
```

### 4. Actualizar estructura de episodios

```javascript
const episodes = [
  {
    num: 1,
    title: "Episodio 1",
    op1: "https://mixdrop.to/e/...",    // MixDrop
    op2: "https://streamtape.com/e/...", // StreamTape
    tera: "https://1024terabox.com/s/ABC123"  // TeraBox
  }
];
```

## 📖 Uso

### Básico

```javascript
// El sistema detecta automáticamente URLs de TeraBox
// y activa el reproductor cuando el usuario hace clic

// Manualmente:
TeraBoxPlayer.loadVideo('https://1024terabox.com/s/ABC123');
```

### API Completa

```javascript
// Cargar video
TeraBoxPlayer.loadVideo(url);

// Limpiar reproductor
TeraBoxPlayer.clear();

// Reintentar carga
TeraBoxPlayer.retry();

// Obtener estado
const state = TeraBoxPlayer.getState();

// Verificar URL
const isTeraBox = TeraBoxPlayer.isTeraBoxUrl(url);

// Extraer ID
const id = TeraBoxPlayer.extractTeraBoxId(url);
```

## 🔄 Migración Automática

### Verificar archivos

```powershell
.\scripts\verify-terabox.ps1
```

### Migrar archivos

```powershell
# Vista previa (sin cambios)
.\scripts\migrate-terabox.ps1 -DryRun

# Aplicar cambios
.\scripts\migrate-terabox.ps1

# Migración completa con verificación
.\scripts\verify-terabox.ps1 -Fix
```

## ⚙️ Configuración

El archivo `config/terabox.json` permite personalizar:

- **Player**: API, dimensiones, permisos
- **Dominios**: URLs soportadas
- **Estilos**: Colores, bordes, transiciones
- **Mensajes**: Textos del sistema
- **Funciones**: Overlays, logs, reintentos

## 🐛 Solución de Problemas

### El botón no aparece

1. Verificar que `terabox-player.js` esté cargado
2. Verificar que el botón tenga `data-server="TeraBox"`
3. Revisar consola del navegador

### El video no carga

1. Verificar que la URL sea válida de TeraBox
2. Verificar que `sannjay.tech` esté disponible
3. Revisar errores en consola

### Estilo incorrecto

1. Verificar que `terabox.png` exista en `/ico/`
2. Verificar rutas en el HTML
3. Revisar CSS del sitio

## 📝 Notas Importantes

1. **Servicio Externo**: Usa `sannjay.tech` para el player. Si cae, el player no funcionará.

2. **Calidad**: Depende del servicio externo y conexión del usuario.

3. **Compatibilidad**: Funciona en Chrome, Firefox, Safari, Edge.

4. **Mobile**: Player responsive para dispositivos móviles.

5. **Backups**: Los scripts crean backups automáticos (.bak).

## 📞 Soporte

Para reportar problemas, crear un issue en el repositorio.

---

**Versión**: 1.0.0  
**Última actualización**: 24 julio 2026  
**Autor**: Mundo Otaku Latino Team