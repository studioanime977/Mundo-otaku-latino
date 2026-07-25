"""Check image references in landing pages for broken paths"""
import re, os

BASE = r'C:\Users\ADMIN\Desktop\Mundo-otaku-latino'
ANIME = os.path.join(BASE, 'public', 'anime')

# Check a few landing pages for image references
test_files = [
    'attack-on-titan/attack-on-titan.html',
    'boruto/boruto.html',
    'demon-slayer/demon-slayer.html',
    'jujutsu-kaisen/jujutsu-kaisen.html',
    'solo-leveling/solo-leveling.html',
]

for f in test_files:
    path = os.path.join(ANIME, f)
    with open(path, 'r', encoding='utf-8') as fh:
        content = fh.read()
    
    rel = os.path.relpath(path, BASE)
    print(f"=== {rel} ===")
    
    # Find all img src references
    imgs = re.findall(r'src="([^"]*\.(webp|png|jpg|jpeg))"', content)
    for src, ext in imgs:
        # Resolve path
        if src.startswith('http'):
            print(f"  EXT: {src}")
            continue
        
        # Build absolute path
        file_dir = os.path.dirname(path)
        abs_path = os.path.normpath(os.path.join(file_dir, src))
        exists = os.path.exists(abs_path)
        status = "OK" if exists else "MISSING"
        print(f"  [{status}] {src}")
    
    # Also check background-image
    bg_imgs = re.findall(r"background-image:url\('([^']+)'\)", content)
    for src in bg_imgs:
        if src.startswith('http'):
            print(f"  EXT BG: {src}")
            continue
        file_dir = os.path.dirname(path)
        abs_path = os.path.normpath(os.path.join(file_dir, src))
        exists = os.path.exists(abs_path)
        status = "OK" if exists else "MISSING"
        print(f"  [{status}] BG: {src}")
    print()
