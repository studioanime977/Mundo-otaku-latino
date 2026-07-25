/**
 * TeraBox Player v5.0 - Solución Final con Backend Propio
 * Requiere desplegar terabox-gateway en Vercel
 */

const TeraBoxPlayer = (() => {
  'use strict';

  // ============= CONFIGURACIÓN =============
  const CONFIG = {
    // Tu propia instancia de terabox-gateway desplegada en Vercel
    // IMPORTANTE: Debes desplegar tu propia instancia con tus cookies
    apiUrl: localStorage.getItem('terabox_api_url') || 'https://tera-core.vercel.app',
    
    // Dominios soportados
    domains: [
      'terabox.com', '1024terabox.com', '1024tera.com',
      'teraboxapp.com', 'teraboxlink.com', 'terasharelink.com',
      'teraboxcdn.com', 'nephobox.com', 'mirrobox.com', 'freeterabox.com'
    ],
    
    // Tiempo máximo de espera (ms)
    timeout: 25000,
    
    // Calidad de video preferida
    preferredQuality: 'M3U8_AUTO_720'
  };

  // ============= ESTADO =============
  const state = {
    currentUrl: null,
    currentVideoUrl: null,
    currentQuality: null,
    isLoading: false,
    error: null,
    videoElement: null,
    hlsPlayer: null
  };

  // ============= UTILIDADES =============

  function isTeraBoxUrl(url) {
    if (!url) return false;
    const lower = url.toLowerCase();
    return CONFIG.domains.some(d => lower.includes(d));
  }

  function extractVideoId(url) {
    if (!url) return null;
    const patterns = [
      /\/s\/([a-zA-Z0-9_-]+)/,
      /surl=([a-zA-Z0-9_-]+)/,
      /\/share\/([a-zA-Z0-9_-]+)/
    ];
    for (const p of patterns) {
      const m = url.match(p);
      if (m && m[1]) return m[1];
    }
    const parts = url.split('/');
    const last = parts[parts.length - 1];
    return (last && last.length > 5) ? last : null;
  }

  async function fetchTimeout(url, opts = {}, timeout = CONFIG.timeout) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeout);
    try {
      const res = await fetch(url, { ...opts, signal: controller.signal });
      clearTimeout(timer);
      return res;
    } catch (e) {
      clearTimeout(timer);
      throw e;
    }
  }

  // ============= API GATEWAY =============

  async function resolveVideoUrl(teraboxUrl) {
    const videoId = extractVideoId(teraboxUrl);
    if (!videoId) throw new Error('No se pudo extraer el ID del video');

    console.log(`[TeraBox] Resolviendo: ${videoId}`);

    // Método 1: Usar tu propia API gateway
    try {
      console.log(`[TeraBox] Consultando API: ${CONFIG.apiUrl}`);
      
      const res = await fetchTimeout(
        `${CONFIG.apiUrl}/api?url=${encodeURIComponent(teraboxUrl)}`,
        {
          headers: {
            'Accept': 'application/json'
          }
        }
      );

      if (res.ok) {
        const data = await res.json();
        console.log('[TeraBox] API respuesta:', data);
        
        if (data.status === 'success' && data.files && data.files.length > 0) {
          // Buscar archivo de video
          const videoFile = data.files.find(f => {
            const name = (f.filename || '').toLowerCase();
            return name.endsWith('.mp4') || name.endsWith('.mkv') || 
                   name.endsWith('.avi') || name.endsWith('.m3u8');
          }) || data.files[0];

          if (videoFile) {
            const videoUrl = videoFile.direct_link || videoFile.download_link || videoFile.url;
            if (videoUrl) {
              console.log('[TeraBox] Video URL obtenido:', videoUrl.substring(0, 100) + '...');
              return {
                url: videoUrl,
                filename: videoFile.filename,
                size: videoFile.size,
                isHls: videoUrl.includes('.m3u8')
              };
            }
          }
        }
      }
    } catch (e) {
      console.log(`[TeraBox] API gateway falló: ${e.message}`);
    }

    // Método 2: Intentar modo stream (HLS)
    try {
      console.log('[TeraBox] Intentando modo HLS...');
      
      const res = await fetchTimeout(
        `${CONFIG.apiUrl}/api?mode=stream&surl=${videoId}&type=${CONFIG.preferredQuality}`
      );

      if (res.ok) {
        const text = await res.text();
        if (text.includes('#EXTM3U')) {
          console.log('[TeraBox] HLS playlist obtenido');
          return {
            url: `${CONFIG.apiUrl}/api?mode=stream&surl=${videoId}`,
            isHls: true,
            playlist: text
          };
        }
      }
    } catch (e) {
      console.log(`[TeraBox] Modo HLS falló: ${e.message}`);
    }

    throw new Error('No se pudo extraer el video. Asegúrate de que:\n' +
      '1. La URL sea pública\n' +
      '2. Tengas una API gateway desplegada con cookies válidas\n' +
      '3. El enlace no haya expirado');
  }

  // ============= REPRODUCTOR =============

  function getContainer(selector) {
    return document.querySelector(selector || 
      '.player-frame-wrap, #player-container, .terabox-player-container, [data-terabox-player]');
  }

  function showLoading(container) {
    if (!container) return;
    state.isLoading = true;
    hideLoading(container);
    hideError(container);
    
    const loading = document.createElement('div');
    loading.className = 'terabox-loading-overlay';
    loading.innerHTML = `
      <div class="terabox-spinner"></div>
      <p style="color: #fff; margin-top: 16px; font-size: 14px; text-align: center;">
        Extrayendo video de TeraBox...<br>
        <span style="font-size: 12px; color: #888;">Esto puede tomar unos segundos</span>
      </p>
    `;
    loading.style.cssText = `
      position: absolute; inset: 0; background: rgba(0,0,0,0.9);
      display: flex; flex-direction: column; align-items: center; justify-content: center;
      z-index: 100; border-radius: 12px;
    `;
    container.style.position = 'relative';
    container.appendChild(loading);
  }

  function hideLoading(container) {
    state.isLoading = false;
    if (!container) return;
    const loading = container.querySelector('.terabox-loading-overlay');
    if (loading) loading.remove();
  }

  function showError(container, message) {
    if (!container) return;
    state.error = message;
    hideLoading(container);
    
    const error = document.createElement('div');
    error.className = 'terabox-error-overlay';
    error.innerHTML = `
      <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#ff4444" stroke-width="2">
        <circle cx="12" cy="12" r="10"/>
        <line x1="15" y1="9" x2="9" y2="15"/>
        <line x1="9" y1="9" x2="15" y2="15"/>
      </svg>
      <p style="color: #fff; margin-top: 16px; font-size: 14px; max-width: 320px; text-align: center; line-height: 1.5;">
        ${message}
      </p>
      <div style="display: flex; gap: 12px; margin-top: 20px; flex-wrap: wrap; justify-content: center;">
        <button onclick="TeraBoxPlayer.retry()" style="
          padding: 10px 20px; background: #ff5cad; color: #fff; border: none;
          border-radius: 8px; cursor: pointer; font-weight: 600;
        ">Reintentar</button>
        <a href="${state.currentUrl}" target="_blank" style="
          padding: 10px 20px; background: #333; color: #fff; text-decoration: none;
          border-radius: 8px; font-weight: 600;
        ">Abrir en TeraBox ↗</a>
      </div>
    `;
    error.style.cssText = `
      position: absolute; inset: 0; background: rgba(0,0,0,0.95);
      display: flex; flex-direction: column; align-items: center; justify-content: center;
      z-index: 100; border-radius: 12px; padding: 24px;
    `;
    container.appendChild(error);
  }

  function hideError(container) {
    state.error = null;
    if (!container) return;
    const error = container.querySelector('.terabox-error-overlay');
    if (error) error.remove();
  }

  function destroyPlayer() {
    if (state.hlsPlayer) {
      state.hlsPlayer.destroy();
      state.hlsPlayer = null;
    }
    if (state.videoElement) {
      state.videoElement.remove();
      state.videoElement = null;
    }
  }

  function createVideoPlayer(container, videoData) {
    destroyPlayer();
    hideLoading(container);
    hideError(container);

    const video = document.createElement('video');
    video.style.cssText = 'width: 100%; height: 100%; background: #000; border-radius: 12px;';
    video.controls = true;
    video.playsInline = true;
    video.preload = 'metadata';
    video.poster = ''; // Se puede agregar thumbnail

    if (videoData.isHls) {
      // HLS Stream
      if (window.Hls && Hls.isSupported()) {
        const hls = new Hls({
          maxBufferLength: 30,
          maxMaxBufferLength: 60,
          startFragPrefetch: true
        });
        
        hls.loadSource(videoData.url);
        hls.attachMedia(video);
        
        hls.on(Hls.Events.MANIFEST_PARSED, () => {
          hideLoading(container);
          console.log('[TeraBox] HLS listo');
          video.play().catch(() => {});
        });
        
        hls.on(Hls.Events.ERROR, (event, data) => {
          console.error('[TeraBox] HLS error:', data);
          if (data.fatal) {
            showError(container, 'Error en el stream HLS');
          }
        });
        
        state.hlsPlayer = hls;
      } else if (video.canPlayType('application/vnd.apple.mpegurl')) {
        // Safari nativo
        video.src = videoData.url;
      } else {
        showError(container, 'Tu navegador no soporta HLS');
        return null;
      }
    } else {
      // Video directo (MP4)
      video.src = videoData.url;
    }

    video.onerror = () => {
      hideLoading(container);
      showError(container, 'Error al reproducir el video');
    };

    container.appendChild(video);
    state.videoElement = video;
    
    return video;
  }

  // ============= API PÚBLICA =============

  async function loadVideo(teraboxUrl, containerSelector) {
    if (!teraboxUrl) {
      console.error('[TeraBox] URL no proporcionada');
      return false;
    }

    if (!isTeraBoxUrl(teraboxUrl)) {
      console.error('[TeraBox] URL no es de TeraBox');
      return false;
    }

    state.currentUrl = teraboxUrl;
    
    const container = getContainer(containerSelector);
    if (!container) {
      console.error('[TeraBox] No se encontró el contenedor');
      return false;
    }

    showLoading(container);

    try {
      const videoData = await resolveVideoUrl(teraboxUrl);
      state.currentVideoUrl = videoData.url;
      state.currentQuality = videoData.isHls ? 'HLS' : 'MP4';
      
      createVideoPlayer(container, videoData);
      return true;
    } catch (error) {
      console.error('[TeraBox] Error:', error);
      showError(container, error.message);
      return false;
    }
  }

  function clear(containerSelector) {
    const container = getContainer(containerSelector);
    if (container) {
      destroyPlayer();
      hideLoading(container);
      hideError(container);
    }
    state.currentUrl = null;
    state.currentVideoUrl = null;
    state.currentQuality = null;
    state.isLoading = false;
    state.error = null;
  }

  function retry(containerSelector) {
    if (state.currentUrl) {
      clear(containerSelector);
      loadVideo(state.currentUrl, containerSelector);
    }
  }

  function getState() {
    return { ...state };
  }

  function setApiUrl(url) {
    CONFIG.apiUrl = url;
    localStorage.setItem('terabox_api_url', url);
    console.log(`[TeraBox] API URL actualizada: ${url}`);
  }

  function getApiUrl() {
    return CONFIG.apiUrl;
  }

  function generateEmbedUrl(url) {
    return url;
  }

  function init() {
    console.log('[TeraBox Player v5.0] Inicializado');
    console.log(`[TeraBox] API URL: ${CONFIG.apiUrl}`);
  }

  return {
    init,
    loadVideo,
    clear,
    retry,
    getState,
    isTeraBoxUrl,
    extractVideoId,
    generateEmbedUrl,
    setApiUrl,
    getApiUrl,
    CONFIG
  };
})();

// Auto-init
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', () => TeraBoxPlayer.init());
} else {
  TeraBoxPlayer.init();
}

// Estilos
const style = document.createElement('style');
style.textContent = `
  @keyframes spin { to { transform: rotate(360deg); } }
  .terabox-spinner {
    width: 50px; height: 50px; border: 3px solid rgba(255,255,255,0.1);
    border-top-color: #ff5cad; border-radius: 50%; animation: spin 1s linear infinite;
  }
  .terabox-loading-overlay, .terabox-error-overlay { 
    animation: teraboxFadeIn 0.3s ease-out; 
  }
  @keyframes teraboxFadeIn { from { opacity: 0; } to { opacity: 1; } }
`;
document.head.appendChild(style);
