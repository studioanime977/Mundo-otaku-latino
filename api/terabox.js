// api/terabox.js - Vercel Serverless Function
// Proxy gratuito para extraer videos de TeraBox

export default async function handler(req, res) {
  // CORS headers
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
  
  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  const { url } = req.query;
  
  if (!url) {
    return res.status(400).json({ 
      error: 'Se requiere el parámetro "url"' 
    });
  }

  try {
    // Extraer ID del video
    const videoId = extractVideoId(url);
    if (!videoId) {
      return res.status(400).json({ 
        error: 'No se pudo extraer el ID del video' 
      });
    }

    console.log(`[TeraBox Proxy] Resolviendo: ${videoId}`);

    // Intentar obtener información del video
    const result = await resolveTeraBoxUrl(videoId);
    
    if (result) {
      return res.status(200).json(result);
    }

    return res.status(404).json({ 
      error: 'No se pudo resolver el video' 
    });

  } catch (error) {
    console.error('[TeraBox Proxy] Error:', error);
    return res.status(500).json({ 
      error: 'Error interno del servidor' 
    });
  }
}

function extractVideoId(url) {
  const patterns = [
    /\/s\/([a-zA-Z0-9_-]+)/,
    /\/share\/([a-zA-Z0-9_-]+)/,
    /surl=([a-zA-Z0-9_-]+)/
  ];
  
  for (const pattern of patterns) {
    const match = url.match(pattern);
    if (match && match[1]) return match[1];
  }
  
  const parts = url.split('/');
  const last = parts[parts.length - 1];
  return last && last.length > 5 ? last : null;
}

async function resolveTeraBoxUrl(videoId) {
  // APIs públicas conocidas
  const apis = [
    `https://terabox-dl.free.nf/api?url=https://terabox.com/s/${videoId}`,
    `https://api.allorigins.win/raw?url=https://1024terabox.com/s/${videoId}`
  ];

  for (const apiUrl of apis) {
    try {
      const response = await fetch(apiUrl, {
        headers: {
          'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        },
        signal: AbortSignal.timeout(10000)
      });

      if (response.ok) {
        const text = await response.text();
        
        // Intentar parsear como JSON
        try {
          const data = JSON.parse(text);
          
          // Buscar URL del video
          const videoUrl = findVideoUrl(data);
          if (videoUrl) {
            return {
              success: true,
              videoUrl,
              videoId,
              source: apiUrl
            };
          }
        } catch (e) {
          // No es JSON, buscar URLs en el texto
          const videoUrl = findVideoUrlInText(text);
          if (videoUrl) {
            return {
              success: true,
              videoUrl,
              videoId,
              source: apiUrl
            };
          }
        }
      }
    } catch (error) {
      console.log(`API falló: ${apiUrl}`);
      continue;
    }
  }

  return null;
}

function findVideoUrl(data) {
  if (!data) return null;
  
  // Buscar en diferentes estructuras
  const searches = [
    () => data.files?.[0]?.url,
    () => data.files?.[0]?.dlink,
    () => data.data?.files?.[0]?.url,
    () => data.data?.url,
    () => data.direct_link,
    () => data.stream_url,
    () => data.url,
    () => data.download_link
  ];

  for (const search of searches) {
    const url = search();
    if (url && typeof url === 'string' && url.startsWith('http')) {
      return url;
    }
  }

  return null;
}

function findVideoUrlInText(text) {
  const patterns = [
    /https?:\/\/[^"'\s]+\.mp4[^"'\s]*/gi,
    /https?:\/\/[^"'\s]+\.m3u8[^"'\s]*/gi,
    /https?:\/\/[^"'\s]*video[^"'\s]*/gi
  ];

  for (const pattern of patterns) {
    const matches = text.match(pattern);
    if (matches && matches.length > 0) {
      return matches[0];
    }
  }

  return null;
}
