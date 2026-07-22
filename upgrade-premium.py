#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
upgrade-premium.py — Aplica estilos premium a todas las páginas de player y landing
"""
import os, re, glob

BASE = r'C:\Users\ADMIN\Desktop\Mundo-otaku-latino\public\anime'

def is_player_page(name):
    """Check if file is a player/episode page."""
    return any(x in name for x in ['season', 'temporada', 'movie', 'pelicula'])

def is_landing_page(name):
    """Check if file is a landing/info page."""
    return name.endswith('.html') and not name.startswith('descargar') and not is_player_page(name)

def upgrade_player_page(filepath):
    """Upgrade a player page with premium styling."""
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
    
    original = html
    
    # 1. Ensure design-system.css is linked
    if 'design-system.css' not in html:
        # Add after <head> or after Monetag scripts
        link = '  <link rel="stylesheet" href="../../../css/design-system.css">\n'
        if '</head>' in html:
            html = html.replace('</head>', link + '</head>', 1)
    
    # 2. Remove redundant inline styles on navigation buttons
    # Replace: style="padding:10px 16px; border-radius:8px; background:#2c2c2c; color:#bbb; border:none; justify-self:start;"
    # With: class="nav-btn" (CSS handles styling)
    html = re.sub(
        r'<button\s+id="prev-ep"\s+class="nav-btn"\s+disabled\s+style="[^"]*"',
        '<button id="prev-ep" class="nav-btn" disabled',
        html
    )
    html = re.sub(
        r'<button\s+id="prev-ep"\s+class="nav-btn"\s+style="[^"]*"',
        '<button id="prev-ep" class="nav-btn"',
        html
    )
    html = re.sub(
        r'<button\s+id="toggle-episodes"\s+class="nav-btn"\s+aria-expanded="false"\s+style="[^"]*"',
        '<button id="toggle-episodes" class="nav-btn" aria-expanded="false"',
        html
    )
    html = re.sub(
        r'<button\s+id="next-ep"\s+class="nav-btn"\s+disabled\s+style="[^"]*"',
        '<button id="next-ep" class="nav-btn" disabled',
        html
    )
    html = re.sub(
        r'<button\s+id="next-ep"\s+class="nav-btn"\s+style="[^"]*"',
        '<button id="next-ep" class="nav-btn"',
        html
    )
    
    # 3. Fix nav button styling in JS - replace inline style updates with class toggles
    html = html.replace(
        "prev.style.background = prev.disabled ? '#2c2c2c' : '#6c63ff';",
        "prev.style.background = '';"
    )
    html = html.replace(
        "prev.style.color = prev.disabled ? '#bbb' : '#fff';",
        "prev.style.color = '';"
    )
    html = html.replace(
        "next.style.background = next.disabled ? '#2c2c2c' : '#6c63ff';",
        "next.style.background = '';"
    )
    html = html.replace(
        "next.style.color = next.disabled ? '#bbb' : '#fff';",
        "next.style.color = '';"
    )
    
    # 4. Add CSS class for navigation buttons section
    html = re.sub(
        r'<section\s+class="navigation-buttons"\s+aria-label="Navegación de episodios"\s+style="[^"]*"',
        '<section class="navigation-buttons ep-nav" aria-label="Navegación de episodios"',
        html
    )
    
    # 5. Remove inline styles on main-content, left-content, right-content
    html = re.sub(
        r'<div class="main-content">',
        '<div class="page-layout__main-content">',
        html
    )
    html = re.sub(
        r'<div class="left-content">',
        '<div class="page-layout__main">',
        html
    )
    html = re.sub(
        r'<div class="right-content">',
        '<div class="page-layout__sidebar">',
        html
    )
    
    # 6. Remove inline style on episodes container h3
    html = re.sub(
        r'<h3 style="text-align:center; margin-bottom: 1\.5rem; font-size: 1\.8rem;">',
        '<h3>',
        html
    )
    
    # 7. Remove inline style on download section
    html = re.sub(
        r'<section aria-label="Enlaces de descarga" style="margin-top:18px;">',
        '<section aria-label="Enlaces de descarga">',
        html
    )
    html = re.sub(
        r'<div style="font-weight:700; margin-bottom:8px;">',
        '<div>',
        html
    )
    
    # 8. Remove inline styles on download link
    html = re.sub(
        r'<a href="([^"]*)" style="background:#27ae60; color:#fff; padding:10px 14px; border-radius:8px; display:inline-block;">',
        r'<a href="\1">',
        html
    )
    
    if html != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)
        return True
    return False

def upgrade_landing_page(filepath):
    """Upgrade a landing page with premium styling."""
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
    
    original = html
    
    # 1. Ensure design-system.css is linked
    if 'design-system.css' not in html:
        link = '  <link rel="stylesheet" href="../../../css/design-system.css">\n'
        if '</head>' in html:
            html = html.replace('</head>', link + '</head>', 1)
    
    # 2. Add .tag class to meta tags if not present
    html = re.sub(
        r'<span class="tag\s*">(.*?)</span>',
        r'<span class="tag">\1</span>',
        html
    )
    
    # 3. Add .tag--active class to age rating
    html = re.sub(
        r'<span class="tag">(16\+|18\+|12\+|7\+)</span>',
        r'<span class="tag tag--active">\1</span>',
        html
    )
    
    # 4. Ensure btn--primary and btn--ghost classes exist
    html = re.sub(
        r'class="btn\s+btn--primary"',
        'class="btn btn--primary"',
        html
    )
    html = re.sub(
        r'class="btn\s+btn--ghost"',
        'class="btn btn--ghost"',
        html
    )
    html = re.sub(
        r'class="btn\s+btn--secondary"',
        'class="btn btn--secondary"',
        html
    )
    
    # 5. Ensure series-hero__meta has the right structure
    # Tags should be inside .series-hero__meta
    html = re.sub(
        r'<div class="series-hero__meta">\s*\n?\s*(<span class="tag)',
        r'<div class="series-hero__meta">\n        \1',
        html
    )
    
    if html != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)
        return True
    return False

# Main
player_count = 0
landing_count = 0
errors = []

for filepath in sorted(glob.glob(os.path.join(BASE, '*', '*.html'))):
    filename = os.path.basename(filepath)
    
    if filename.startswith('descargar'):
        continue  # Skip download pages (already upgraded)
    
    rel = os.path.relpath(filepath, BASE)
    
    try:
        if is_player_page(filename):
            if upgrade_player_page(filepath):
                player_count += 1
                print(f"  PLAYER  {rel}")
            else:
                print(f"  --      {rel} (no changes)")
        elif is_landing_page(filename):
            if upgrade_landing_page(filepath):
                landing_count += 1
                print(f"  LANDING {rel}")
            else:
                print(f"  --      {rel} (no changes)")
    except Exception as e:
        errors.append((rel, str(e)))
        print(f"  ERROR   {rel}: {e}")

print(f"\n{'='*50}")
print(f"Player pages upgraded:  {player_count}")
print(f"Landing pages upgraded: {landing_count}")
print(f"Errors: {len(errors)}")
if errors:
    for name, err in errors:
        print(f"  - {name}: {err}")
