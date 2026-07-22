#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
upgrade-downloads.py — Regenera las 57 páginas de descarga con diseño premium
Incluye logos de servidores, glassmorphism, gradientes, copy-to-clipboard
"""

import os
import re
import glob
import sys

BASE = r'C:\Users\ADMIN\Desktop\Mundo-otaku-latino\public\anime'

# Server logo mapping (filename in ico/)
SERVER_LOGOS = {
    'mixdrop': 'mixdrop.webp',
    'streamtape': 'streamtape.webp',
    'streamwish': 'STREAMWISH.webp',
    'hglink': 'HGLINK.webp',
    'mediafire': 'mediafire.webp',
    'mega': 'mega.webp',
    'filemoon': 'FILEMOON.webp',
    'hexupload': 'HEXUPLOAD.webp',
    'luluvdo': 'LULUVDO.webp',
    'uqload': 'UQLOAD.webp',
    'earnvids': 'earnvids.webp',
    'terabox': 'default.webp',
    'dropbox': 'default.webp',
    'netu': 'default.webp',
    'hqq': 'default.webp',
    'default': 'default.webp',
}

def get_server_logo(name):
    """Get logo file for a server name."""
    lower = name.lower().strip()
    for key, logo in SERVER_LOGOS.items():
        if key in lower:
            return logo
    return 'default.webp'


def extract_title(html):
    """Extract page title from <title> tag."""
    m = re.search(r'<title>\s*(.*?)\s*</title>', html, re.DOTALL)
    if m:
        return m.group(1).strip()
    return 'Descargas'


def extract_back_button(html):
    """Extract back button href and text."""
    m = re.search(r'<a[^>]*class="back-btn"[^>]*href="([^"]*)"[^>]*>(.*?)</a>', html, re.DOTALL)
    if m:
        return m.group(1), re.sub(r'<[^>]+>', '', m.group(2)).strip()
    m = re.search(r'<a[^>]*href="([^"]*)"[^>]*class="back-btn"[^>]*>(.*?)</a>', html, re.DOTALL)
    if m:
        return m.group(1), re.sub(r'<[^>]+>', '', m.group(2)).strip()
    return './index.html', 'Volver'


def extract_cards_from_section(html, lang):
    """Extract server cards from a language section."""
    servers = []
    # Find section with matching data-lang
    pattern = rf'<section[^>]*data-lang="{lang}"[^>]*>(.*?)(?:</section>)'
    m = re.search(pattern, html, re.DOTALL)
    if not m:
        return servers
    
    section_html = m.group(1)
    
    # Find all cards with download links
    # Pattern: <div class="card">...<h4>Name</h4>...<a ... href="LINK">Descargar</a>...
    card_pattern = r'<div\s+class="card">\s*(?:<[^>]*>)*?\s*<h4>(.*?)</h4>.*?<a[^>]*class="btn btn-download"[^>]*href="([^"]*)"[^>]*>'
    cards = re.findall(card_pattern, section_html, re.DOTALL)
    
    for name, link in cards:
        name = re.sub(r'<[^>]+>', '', name).strip()
        if name and link:
            servers.append({'name': name, 'link': link})
    
    return servers


def extract_cards_robust(html):
    """More robust card extraction that handles various HTML structures."""
    servers = {'lat': [], 'sub': [], 'esp': []}
    
    # Try to find language sections
    for lang in ['lat', 'sub', 'esp']:
        servers[lang] = extract_cards_from_section(html, lang)
    
    # If no sections found, try to extract from hidden containers (JJK style)
    if not any(servers.values()):
        hidden_match = re.search(r'<div[^>]*id="(?:lat|sub)-all-cards"[^>]*hidden>(.*?)(?:</div>\s*</div>\s*</div>)', html, re.DOTALL)
        if hidden_match:
            section_html = hidden_match.group(1)
            lang = 'lat' if 'lat-' in hidden_match.group(0) else 'sub'
            card_pattern = r'<div\s+class="card">\s*(?:<[^>]*>)*?\s*<h4>(.*?)</h4>.*?<a[^>]*class="btn btn-download"[^>]*href="([^"]*)"[^>]*>'
            cards = re.findall(card_pattern, section_html, re.DOTALL)
            for name, link in cards:
                name = re.sub(r'<[^>]+>', '', name).strip()
                if name and link:
                    servers[lang].append({'name': name, 'link': link})
    
    # If still empty, try global extraction
    if not any(servers.values()):
        card_pattern = r'<div\s+class="card">\s*(?:<[^>]*>)*?\s*<h4>(.*?)</h4>.*?<a[^>]*class="btn btn-download"[^>]*href="([^"]*)"[^>]*>'
        cards = re.findall(card_pattern, html, re.DOTALL)
        for name, link in cards:
            name = re.sub(r'<[^>]+>', '', name).strip()
            if name and link:
                servers['lat'].append({'name': name, 'link': link})
    
    # PATTERN: <div class="download-card"> (mashle, nanatsu movies)
    if not any(servers.values()):
        dl_cards = re.findall(
            r'<div\s+class="download-card">\s*<h3>(.*?)</h3>.*?<a[^>]*href="([^"]+)"[^>]*>',
            html, re.DOTALL
        )
        seen_links = set()
        for title, link in dl_cards:
            title = re.sub(r'<[^>]+>', '', title).strip()
            if link and 'javascript' not in link and link not in seen_links:
                seen_links.add(link)
                servers['lat'].append({'name': title, 'link': link})
    
    return servers


def detect_dynamic_page(html):
    """Detect if page uses JavaScript to generate download content dynamically."""
    # Check for various JS data structures
    if re.search(r'const\s+\w*[Ee]pisodes\s*=', html):
        return True
    if re.search(r'const\s+allEpisodes', html):
        return True
    if re.search(r'const\s+\w*[Ff]iles\s*=\s*\[', html):
        return True
    if re.search(r'const\s+episodes\s*=\s*\[', html):
        return True
    # Check for empty downloads container (filled by JS)
    if re.search(r'<div\s+id="downloads-container"[^>]*>\s*</div>', html):
        return True
    return False


def extract_js_episodes(html):
    """Extract episode data from JavaScript objects. Handles multiple patterns."""
    servers = {'lat': [], 'sub': []}
    api_match = re.search(r"const\s+apiKey\s*=\s*'([^']+)'", html)
    api_key = api_match.group(1) if api_match else '110e7b6cbdf7a5aa354afb395e889c7aba3411c6'
    
    # PATTERN 1: const episodes = [{ num: 1, mixdrop: "...", streamtape: "..." }, ...]
    ep_array_match = re.search(r'const\s+episodes\s*=\s*\[(.*?)\];', html, re.DOTALL)
    if ep_array_match:
        ep_objects = re.findall(r'\{([^}]+)\}', ep_array_match.group(1))
        for ep_obj in ep_objects:
            num_match = re.search(r'num:\s*(\d+)', ep_obj)
            if not num_match:
                continue
            ep_num = num_match.group(1)
            md_match = re.search(r'mixdrop:\s*"([^"]+)"', ep_obj)
            if md_match and md_match.group(1).strip():
                url = md_match.group(1).strip()
                if not url.startswith('http'):
                    url = f'https://mxdrop.to/f/{url}'
                link = f'https://exe.io/st?api={api_key}&url={url}'
                servers['lat'].append({'name': f'Episodio {ep_num} - MixDrop', 'link': link})
            st_match = re.search(r'streamtape:\s*"([^"]+)"', ep_obj)
            if st_match and st_match.group(1).strip():
                url = st_match.group(1).strip()
                if not url.startswith('http'):
                    url = f'https://streamtape.com/v/{url}/episode_{ep_num}.mp4'
                link = f'https://exe.io/st?api={api_key}&url={url}'
                servers['lat'].append({'name': f'Episodio {ep_num} - StreamTape', 'link': link})
        if servers['lat']:
            return servers
    
    # PATTERN 1b: const episodes = Array.from(...) (owari-no-seraph s2)
    ep_arrayfrom_match = re.search(r'const\s+episodes\s*=\s*Array\.from\(\{[^}]*\}.*?\((.*?)\)', html, re.DOTALL)
    if not ep_arrayfrom_match:
        # Also try: the episodes const references other arrays
        pass
    
    # PATTERN 2: const streamtapeEpisodes = { num: "code", ... }
    st_match = re.search(r'const\s+streamtapeEpisodes\s*=\s*\{(.*?)\};', html, re.DOTALL)
    if st_match:
        entries = re.findall(r'(\d+):\s*"([^"]+)"', st_match.group(1))
        api_match2 = re.search(r"const\s+apiKey\s*=\s*'([^']+)'", html)
        api_key2 = api_match2.group(1) if api_match2 else api_key
        for ep_num, code in entries:
            url = f'https://streamtape.com/v/{code}/episode_{ep_num}.mp4'
            link = f'https://exe.io/st?api={api_key2}&url={url}'
            servers['lat'].append({'name': f'Episodio {ep_num} - StreamTape', 'link': link})
    
    # PATTERN 3: const mixdropEpisodes = { num: "code", ... }
    md_match = re.search(r'const\s+mixdropEpisodes\s*=\s*\{(.*?)\};', html, re.DOTALL)
    if md_match:
        entries = re.findall(r'(\d+):\s*"([^"]+)"', md_match.group(1))
        api_match2 = re.search(r"const\s+apiKey\s*=\s*'([^']+)'", html)
        api_key2 = api_match2.group(1) if api_match2 else api_key
        for ep_num, code in entries:
            url = f'https://mxdrop.to/f/{code}'
            link = f'https://exe.io/st?api={api_key2}&url={url}'
            servers['lat'].append({'name': f'Episodio {ep_num} - MixDrop', 'link': link})
    
    if servers['lat']:
        return servers
    
    # PATTERN 4: const megaFiles = [...] (boruto style - may end with ].map())
    mega_match = re.search(r'const\s+megaFiles\s*=\s*\[(.*?)\]', html, re.DOTALL)
    if mega_match:
        urls = re.findall(r'"(https://mega\.nz/[^"]+)"', mega_match.group(1))
        for i, url in enumerate(urls, 1):
            link = f'https://exe.io/st?api={api_key}&url={url}'
            servers['sub'].append({'name': f'MEGA - Capítulo {i}', 'link': link})
        if servers['sub']:
            return servers
    
    # PATTERN 5: const latStreamtape = [...] (owari-no-seraph style)
    lat_st = re.search(r'const\s+latStreamtape\s*=\s*\[(.*?)\];', html, re.DOTALL)
    if lat_st:
        urls = re.findall(r'"(https?://[^"]+)"', lat_st.group(1))
        for i, url in enumerate(urls, 1):
            link = f'https://exe.io/st?api={api_key}&url={url}'
            servers['lat'].append({'name': f'Episodio {i} - StreamTape', 'link': link})
    
    # PATTERN 6: const subMega = [...] (owari-no-seraph style)
    sub_mega = re.search(r'const\s+subMega\s*=\s*\[(.*?)\];', html, re.DOTALL)
    if sub_mega:
        urls = re.findall(r'"(https://mega\.nz/[^"]+)"', sub_mega.group(1))
        for i, url in enumerate(urls, 1):
            link = f'https://exe.io/st?api={api_key}&url={url}'
            servers['sub'].append({'name': f'MEGA - Capítulo {i}', 'link': link})
    
    # PATTERN 7: const subStreamtape = [...] (owari-no-seraph style)
    sub_st = re.search(r'const\s+subStreamtape\s*=\s*\[(.*?)\];', html, re.DOTALL)
    if sub_st:
        urls = re.findall(r'"(https?://[^"]+)"', sub_st.group(1))
        for i, url in enumerate(urls, 1):
            link = f'https://exe.io/st?api={api_key}&url={url}'
            servers['sub'].append({'name': f'Episodio {i} - StreamTape', 'link': link})
    
    # PATTERN 8: const subMediafire = [...] (owari-no-seraph style)
    sub_mf = re.search(r'const\s+subMediafire\s*=\s*\[(.*?)\];', html, re.DOTALL)
    if sub_mf:
        urls = re.findall(r'"(https?://[^"]+)"', sub_mf.group(1))
        for i, url in enumerate(urls, 1):
            link = f'https://exe.io/st?api={api_key}&url={url}'
            servers['sub'].append({'name': f'Mediafire - Capítulo {i}', 'link': link})
    
    # PATTERN 9: const dropboxFiles = [...] or const teraboxFiles = [...]
    for file_type in ['dropbox', 'terabox', 'mediafire']:
        file_match = re.search(rf'const\s+{file_type}Files\s*=\s*\[(.*?)\];', html, re.DOTALL)
        if file_match:
            urls = re.findall(r'"(https?://[^"]+)"', file_match.group(1))
            for i, url in enumerate(urls, 1):
                link = f'https://exe.io/st?api={api_key}&url={url}'
                servers['lat'].append({'name': f'{file_type.title()} - Capítulo {i}', 'link': link})
    
    return servers


def generate_server_card(name, link):
    """Generate a single server card HTML with logo."""
    logo = get_server_logo(name)
    return f'''        <div class="dl-card">
          <div class="dl-card__header">
            <img src="../../../ico/{logo}" alt="{name}" class="dl-card__logo" loading="lazy">
            <span class="dl-card__name">{name}</span>
          </div>
          <div class="dl-card__actions">
            <a class="dl-btn dl-btn--download" href="{link}" target="_blank" rel="noopener">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
              Descargar
            </a>
            <button class="dl-btn dl-btn--copy" onclick="copyLink(this, '{link}')">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
              Copiar
            </button>
          </div>
        </div>'''


def generate_section(servers, lang_key, lang_label, is_active=False):
    """Generate a language section with server cards."""
    active_class = ' active' if is_active else ''
    cards_html = '\n'.join(generate_server_card(s['name'], s['link']) for s in servers)
    
    return f'''    <section class="dl-section{active_class}" data-lang="{lang_key}" aria-label="Descargas {lang_label}">
      <div class="dl-grid">
{cards_html}
      </div>
    </section>'''


def generate_full_page(title, back_url, back_text, servers):
    """Generate the complete premium download page."""
    
    # Determine available languages
    has_lat = bool(servers.get('lat'))
    has_sub = bool(servers.get('sub'))
    has_esp = bool(servers.get('esp'))
    
    # If only esp, show that
    if has_esp and not has_lat and not has_sub:
        tabs_html = '''      <button role="tab" class="active" data-lang="esp" onclick="setActiveLanguage('esp')">
        <img src="../../../ico/LAT.webp" alt="" class="lang-flag"> Español
      </button>'''
        sections_html = generate_section(servers['esp'], 'esp', 'Español', True)
    else:
        tabs = []
        if has_lat:
            tabs.append('''      <button role="tab" class="active" data-lang="lat" onclick="setActiveLanguage('lat')">
        <img src="../../../ico/LAT.webp" alt="" class="lang-flag"> Latino
      </button>''')
        if has_sub:
            active = ' active' if not has_lat else ''
            tabs.append(f'''      <button role="tab" class="{active.strip()}" data-lang="sub" onclick="setActiveLanguage('sub')">
        <img src="../../../ico/SUB.webp" alt="" class="lang-flag"> Sub Español
      </button>''')
        if has_esp and not has_lat:
            esp_active = ' active' if not has_lat and not has_sub else ''
            tabs.append(f'''      <button role="tab" class="{esp_active.strip()}" data-lang="esp" onclick="setActiveLanguage('esp')">
        <img src="../../../ico/LAT.webp" alt="" class="lang-flag"> Español
      </button>''')
        tabs_html = '\n'.join(tabs)
        
        sections = []
        if has_lat:
            sections.append(generate_section(servers['lat'], 'lat', 'Latino', True))
        if has_sub:
            sections.append(generate_section(servers['sub'], 'sub', 'Sub Español', not has_lat))
        if has_esp and not has_lat:
            sections.append(generate_section(servers['esp'], 'esp', 'Español', not has_lat and not has_sub))
        sections_html = '\n'.join(sections)
    
    # Count total servers
    total = sum(len(v) for v in servers.values())
    
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <!-- Monetag Ads -->
  <script>(function(s){{s.dataset.zone='10450196';s.src='https://nap5k.com/tag.min.js'}})([document.documentElement,document.body].filter(Boolean).pop().appendChild(document.createElement('script')))</script>
  <script>(function(s){{s.dataset.zone='10450191';s.src='https://n6wxm.com/vignette.min.js'}})([document.documentElement,document.body].filter(Boolean).pop().appendChild(document.createElement('script')))</script>
  <script src="https://quge5.com/88/tag.min.js" data-zone="201113" async data-cfasync="false"></script>

  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <link rel="icon" href="../../../ico/logo.webp" type="image/webp" sizes="32x32" />
  <link rel="shortcut icon" href="../../../ico/logo.webp" type="image/webp" />
  <link rel="apple-touch-icon" href="../../../ico/logo.webp" />
  <link rel="stylesheet" href="../../../css/design-system.css">

  <style>
    /* ═══════════════════════════════════════════
       PREMIUM DOWNLOAD PAGE — GLASSMORPHISM
    ═══════════════════════════════════════════ */
    .dl-hero {{
      text-align: center;
      padding: 3rem 1.5rem 2rem;
      background: linear-gradient(135deg, rgba(108,99,255,0.15) 0%, rgba(39,174,96,0.1) 100%);
      border-bottom: 1px solid rgba(255,255,255,0.06);
      margin-top: 4rem;
    }}
    .dl-hero__back {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 20px;
      background: rgba(108,99,255,0.2);
      border: 1px solid rgba(108,99,255,0.3);
      border-radius: 12px;
      color: #fff;
      text-decoration: none;
      font-size: 0.9rem;
      margin-bottom: 1.5rem;
      transition: all 0.3s ease;
      backdrop-filter: blur(10px);
    }}
    .dl-hero__back:hover {{
      background: rgba(108,99,255,0.4);
      transform: translateY(-2px);
    }}
    .dl-hero h1 {{
      font-size: clamp(1.6rem, 4vw, 2.4rem);
      margin: 0 0 0.5rem;
      background: linear-gradient(135deg, #fff 0%, #a29bfe 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }}
    .dl-hero p {{
      color: rgba(255,255,255,0.7);
      margin: 0;
      font-size: 1rem;
    }}

    /* Language Tabs */
    .dl-tabs {{
      display: flex;
      gap: 12px;
      justify-content: center;
      padding: 1.5rem 1rem;
      flex-wrap: wrap;
    }}
    .dl-tabs button {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 12px 24px;
      border: 2px solid rgba(108,99,255,0.3);
      border-radius: 14px;
      background: rgba(108,99,255,0.08);
      color: rgba(255,255,255,0.7);
      cursor: pointer;
      font-size: 0.95rem;
      font-weight: 500;
      transition: all 0.3s ease;
      backdrop-filter: blur(10px);
    }}
    .dl-tabs button:hover {{
      border-color: rgba(108,99,255,0.6);
      background: rgba(108,99,255,0.15);
      color: #fff;
    }}
    .dl-tabs button.active {{
      background: linear-gradient(135deg, #6c63ff 0%, #5a4fff 100%);
      border-color: #6c63ff;
      color: #fff;
      box-shadow: 0 4px 20px rgba(108,99,255,0.4);
    }}
    .lang-flag {{
      width: 22px;
      height: 22px;
      border-radius: 4px;
      object-fit: cover;
    }}

    /* Download Grid */
    .dl-section {{ display: none; padding: 0 1rem 2rem; max-width: 1200px; margin: 0 auto; }}
    .dl-section.active {{ display: block; }}
    .dl-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 16px;
    }}

    /* Server Card — Glassmorphism */
    .dl-card {{
      background: rgba(255,255,255,0.04);
      border: 1px solid rgba(255,255,255,0.08);
      border-radius: 16px;
      padding: 20px;
      backdrop-filter: blur(12px);
      transition: all 0.3s ease;
      position: relative;
      overflow: hidden;
    }}
    .dl-card::before {{
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 3px;
      background: linear-gradient(90deg, #6c63ff, #27ae60);
      opacity: 0;
      transition: opacity 0.3s ease;
    }}
    .dl-card:hover {{
      transform: translateY(-4px);
      border-color: rgba(108,99,255,0.3);
      box-shadow: 0 8px 32px rgba(108,99,255,0.15);
    }}
    .dl-card:hover::before {{
      opacity: 1;
    }}
    .dl-card__header {{
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 16px;
    }}
    .dl-card__logo {{
      width: 36px;
      height: 36px;
      border-radius: 8px;
      object-fit: cover;
      background: rgba(255,255,255,0.05);
      padding: 2px;
    }}
    .dl-card__name {{
      font-weight: 600;
      font-size: 1rem;
      color: #fff;
    }}
    .dl-card__actions {{
      display: flex;
      gap: 10px;
    }}

    /* Buttons */
    .dl-btn {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 18px;
      border-radius: 10px;
      font-size: 0.9rem;
      font-weight: 500;
      text-decoration: none;
      cursor: pointer;
      border: none;
      transition: all 0.25s ease;
      flex: 1;
      justify-content: center;
    }}
    .dl-btn svg {{ flex-shrink: 0; }}
    .dl-btn--download {{
      background: linear-gradient(135deg, #27ae60 0%, #2ecc71 100%);
      color: #fff;
      box-shadow: 0 4px 15px rgba(39,174,96,0.3);
    }}
    .dl-btn--download:hover {{
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(39,174,96,0.4);
    }}
    .dl-btn--copy {{
      background: rgba(255,255,255,0.08);
      color: rgba(255,255,255,0.8);
      border: 1px solid rgba(255,255,255,0.12);
    }}
    .dl-btn--copy:hover {{
      background: rgba(255,255,255,0.15);
      color: #fff;
    }}
    .dl-btn--copy.copied {{
      background: rgba(39,174,96,0.2);
      border-color: rgba(39,174,96,0.4);
      color: #2ecc71;
    }}

    /* Footer */
    .footer {{ margin-top: 28px; padding: 16px 0; background: rgba(255,255,255,0.04); border-top: 1px solid rgba(255,255,255,0.08); }}
    .footer .footer-content {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }}
    .footer .footer-section h3 {{ margin: 0 0 8px; }}
    .footer .footer-section p {{ margin: 0; opacity: 0.85; }}
    .footer .footer-section ul {{ list-style: none; padding: 0; margin: 0; }}
    .footer .footer-section ul li {{ margin: 6px 0; }}
    .footer .footer-section a {{ color: #fff; text-decoration: none; }}
    .footer .footer-section a:hover {{ text-decoration: underline; }}
    .footer .social-links {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }}
    @media (min-width:768px){{ .footer .social-links {{ grid-template-columns: repeat(4, 1fr); }} }}
    .footer .social-item {{ display: flex; align-items: center; gap: 8px; background: #111; border-radius: 10px; padding: 10px; text-decoration: none; color: #fff; }}
    .footer .social-item:hover {{ background: #1a1a1a; }}
    .footer .social-item img {{ width: 22px; height: 22px; border-radius: 4px; object-fit: cover; }}
    .footer .social-item span {{ line-height: 1; }}
    .footer .footer-text {{ text-align: center; margin-top: 12px; opacity: 0.8; }}
    @media (max-width:768px){{ .footer .footer-content {{ grid-template-columns: 1fr; }} }}

    /* Mobile */
    @media (max-width: 600px) {{
      .dl-grid {{ grid-template-columns: 1fr; }}
      .dl-card__actions {{ flex-direction: column; }}
    }}
  </style>

  <script>
    function setActiveLanguage(lang) {{
      document.querySelectorAll('.dl-tabs button').forEach(b => {{
        b.classList.toggle('active', b.dataset.lang === lang);
      }});
      document.querySelectorAll('.dl-section').forEach(s => {{
        s.classList.toggle('active', s.dataset.lang === lang);
      }});
    }}
    function initFromQuery() {{
      const params = new URLSearchParams(window.location.search);
      let lang = params.get('lang') || 'lat';
      if (!['lat','sub','esp'].includes(lang)) {{ lang = 'lat'; }}
      setActiveLanguage(lang);
    }}
    function copyLink(btn, url) {{
      navigator.clipboard.writeText(url).then(() => {{
        btn.classList.add('copied');
        const originalHTML = btn.innerHTML;
        btn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg> Copiado!';
        setTimeout(() => {{
          btn.innerHTML = originalHTML;
          btn.classList.remove('copied');
        }}, 2000);
      }}).catch(() => {{
        // Fallback
        const ta = document.createElement('textarea');
        ta.value = url;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        document.body.removeChild(ta);
        btn.textContent = 'Copiado!';
        setTimeout(() => {{ btn.textContent = 'Copiar'; }}, 2000);
      }});
    }}
    document.addEventListener('DOMContentLoaded', initFromQuery);
  </script>
</head>
<body>
  <nav class="navbar" id="navbar">
    <div class="navbar__inner">
      <a href="../../index.html" class="navbar__logo">
        <img src="../../../ico/logo.webp" alt="Logo">
        <span>Mundo Otaku Latino</span>
      </a>
      <div class="navbar__nav" id="navMenu">
        <a href="../../index.html" class="navbar__link">Inicio</a>
        <a href="../../html/catalogo.html" class="navbar__link">Catálogo</a>
        <a href="../../html/ver-anime-espanol-latino.html" class="navbar__link">Anime Latino</a>
        <a href="https://exe.io/ANIMETV" target="_blank" class="navbar__link">APK</a>
      </div>
      <button class="navbar__menu-btn" id="menuBtn" aria-label="Abrir menú">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12h18M3 6h18M3 18h18"/></svg>
      </button>
    </div>
  </nav>

  <div class="dl-hero">
    <a class="dl-hero__back" href="{back_url}">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="15 18 9 12 15 6"/></svg>
      {back_text}
    </a>
    <h1>{title}</h1>
    <p>{total} servidor(es) disponible(s) — Elige idioma y servidor de tu preferencia</p>
  </div>

  <div class="dl-tabs" role="tablist" aria-label="Idiomas">
{tabs_html}
  </div>

{sections_html}

  <footer class="footer">
    <div class="container">
      <div class="footer__grid">
        <div>
          <div class="footer__brand">Mundo Otaku Latino</div>
          <p class="footer__desc">Tu plataforma favorita para ver anime en español latino. +35 series y películas en HD, totalmente gratis.</p>
          <div class="footer__socials" style="margin-top:var(--space-md);">
            <a class="footer__social" href="https://t.me/Mundoootakulatino" target="_blank" rel="noopener" title="Telegram"><img src="../../../ico/telegram.webp" alt="Telegram"></a>
            <a class="footer__social" href="https://www.facebook.com/STUDIOOTAKU01" target="_blank" rel="noopener" title="Facebook"><img src="../../../ico/facebook.webp" alt="Facebook"></a>
            <a class="footer__social" href="https://www.tiktok.com/@studiootaku01" target="_blank" rel="noopener" title="TikTok"><img src="../../../ico/TIKTOK.webp" alt="TikTok"></a>
            <a class="footer__social" href="https://www.instagram.com/studiootaku01" target="_blank" rel="noopener" title="Instagram"><img src="../../../ico/INSTAGRAM.webp" alt="Instagram"></a>
            <a class="footer__social" href="https://www.youtube.com/@STUDIOOTAKU1" target="_blank" rel="noopener" title="YouTube"><img src="../../../ico/youtube.webp" alt="YouTube"></a>
            <a class="footer__social" href="https://github.com/studioanime977" target="_blank" rel="noopener" title="GitHub"><img src="../../../ico/GUITHUP.webp" alt="GitHub"></a>
          </div>
        </div>
        <div>
          <h4 class="footer__heading">Navegación</h4>
          <div class="footer__links">
            <a href="../../index.html" class="footer__link">Inicio</a>
            <a href="../../html/catalogo.html" class="footer__link">Catálogo</a>
            <a href="../../html/ver-anime-espanol-latino.html" class="footer__link">Ver Anime</a>
            <a href="https://exe.io/ANIMETV" target="_blank" rel="noopener" class="footer__link">Descargar APK</a>
          </div>
        </div>
        <div>
          <h4 class="footer__heading">Populares</h4>
          <div class="footer__links">
            <a href="../../anime/attack-on-titan/attack-on-titan.html" class="footer__link">Attack on Titan</a>
            <a href="../../anime/demon-slayer/demon-slayer.html" class="footer__link">Demon Slayer</a>
            <a href="../../anime/jujutsu-kaisen/jujutsu-kaisen.html" class="footer__link">Jujutsu Kaisen</a>
            <a href="../../anime/naruto/naruto.html" class="footer__link">Naruto</a>
            <a href="../../anime/one-piece/one-piece.html" class="footer__link">One Piece</a>
          </div>
        </div>
        <div>
          <h4 class="footer__heading">Comunidad</h4>
          <div class="footer__links">
            <a href="https://t.me/Mundoootakulatino" target="_blank" rel="noopener" class="footer__link">Canal Telegram</a>
            <a href="https://t.me/qquiCA9FiB41MDkx" target="_blank" rel="noopener" class="footer__link">Grupo Telegram</a>
            <a href="https://www.facebook.com/groups/723496132540351" target="_blank" rel="noopener" class="footer__link">Grupo Facebook</a>
            <a href="https://chat.whatsapp.com/LgQP3YXx2eS2XRav5ashRm" target="_blank" rel="noopener" class="footer__link">WhatsApp</a>
            <a href="https://rumble.com/c/c-6184817?e9s=src_v1_clr" target="_blank" rel="noopener" class="footer__link">Rumble</a>
          </div>
        </div>
      </div>
      <div class="footer__bottom">
        <span class="footer__copyright">&copy; 2025 Mundo Otaku Latino — StudioOtaku. Todos los derechos reservados.</span>
        <span class="footer__copyright">Hecho con ❤️ para la comunidad otaku</span>
      </div>
    </div>
  </footer>

  <script src="../../../assets/js/ads.js"></script>
</body>
</html>'''


def is_already_upgraded(html):
    """Check if file was already upgraded to premium format."""
    return 'dl-card' in html or 'dl-grid' in html


def process_file(filepath, force=False):
    """Process a single download page."""
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
    
    # Skip if already upgraded (unless force)
    if not force and is_already_upgraded(html):
        return -1, "Already upgraded"
    
    # Extract data
    title = extract_title(html)
    back_url, back_text = extract_back_button(html)
    
    # Check if dynamic page (JS-generated)
    is_dynamic = detect_dynamic_page(html)
    
    if is_dynamic:
        servers = extract_js_episodes(html)
    else:
        servers = extract_cards_robust(html)
    
    # Deduplicate servers by link URL
    for lang in servers:
        seen = set()
        unique = []
        for s in servers[lang]:
            if s['link'] not in seen:
                seen.add(s['link'])
                unique.append(s)
        servers[lang] = unique
    
    total = sum(len(v) for v in servers.values())
    
    if total == 0:
        return None, "No servers found"
    
    # Generate new page
    new_html = generate_full_page(title, back_url, back_text, servers)
    
    # Write with UTF-8
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_html)
    
    return total, None


def main():
    force = '--force' in sys.argv
    
    print("=" * 60)
    print("  UPGRADE DOWNLOADS — Premium Design with Server Logos")
    if force:
        print("  ** FORCE MODE: Re-processing all files **")
    print("=" * 60)
    print()
    
    # Find all download pages
    pattern = os.path.join(BASE, '*', 'descargar*.html')
    files = glob.glob(pattern)
    
    print(f"Found {len(files)} download pages")
    print()
    
    upgraded = 0
    skipped = 0
    errors = []
    
    for filepath in sorted(files):
        rel = os.path.relpath(filepath, BASE)
        try:
            total, err = process_file(filepath, force=force)
            if total == -1:
                print(f"  DONE  {rel} — {err}")
                skipped += 1
            elif err:
                print(f"  SKIP  {rel} — {err}")
                skipped += 1
            else:
                print(f"  OK    {rel} — {total} server(s)")
                upgraded += 1
        except Exception as e:
            print(f"  ERROR {rel} — {e}")
            errors.append((rel, str(e)))
    
    print()
    print("=" * 60)
    print(f"  Results: {upgraded} upgraded, {skipped} skipped, {len(errors)} errors")
    print("=" * 60)
    
    if errors:
        print("\nErrors:")
        for rel, err in errors:
            print(f"  - {rel}: {err}")


if __name__ == '__main__':
    main()
