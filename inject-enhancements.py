"""
INJECT PLAYER ENHANCEMENTS
Adds player-enhancements.js (Netflix nav + download button) to all player pages.
Also fixes inline style contamination from old upgrade-premium.py.
"""
import os, re

BASE = r'C:\Users\ADMIN\Desktop\Mundo-otaku-latino\public\anime'
SCRIPT_TAG = '<script src="../../../assets/js/player-enhancements.js"></script>'

# Find all player pages (non-descargar)
player_files = []
for root, dirs, files in os.walk(BASE):
    for f in files:
        if not f.endswith('.html'):
            continue
        if 'descargar' in f.lower():
            continue
        full = os.path.join(root, f)
        with open(full, 'r', encoding='utf-8') as fh:
            content = fh.read()
        if 'loadEpisode' in content or 'episodes' in content:
            player_files.append(full)

print(f"Found {len(player_files)} player pages")

injected = 0
cleaned = 0

for path in player_files:
    rel = os.path.relpath(path, BASE)
    with open(path, 'r', encoding='utf-8') as fh:
        content = fh.read()

    modified = False

    # 1. Remove old inline Netflix nav HTML if present
    old_nav_patterns = [
        r'<nav class="netflix-nav".*?</nav>',
        r'<div class="player-download-bar".*?</div>\s*</div>',
    ]
    for pat in old_nav_patterns:
        old = re.search(pat, content, re.DOTALL)
        if old:
            content = content[:old.start()] + content[old.end():]
            cleaned += 1
            modified = True

    # 2. Inject player-enhancements.js before </body>
    if SCRIPT_TAG not in content:
        body_idx = content.rfind('</body>')
        if body_idx == -1:
            body_idx = content.rfind('</html>')
        if body_idx == -1:
            body_idx = len(content) - 1

        content = content[:body_idx] + SCRIPT_TAG + '\n' + content[body_idx:]
        injected += 1
        modified = True

    if modified:
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(content)
        print(f"  [OK] {rel}")
    else:
        print(f"  [--] {rel} (already clean)")

print(f"\nDone: {injected} injected, {cleaned} cleaned")
