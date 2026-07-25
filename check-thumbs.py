"""Check episode thumbnail references in landing pages (JS-generated)"""
import re, os

BASE = r'C:\Users\ADMIN\Desktop\Mundo-otaku-latino'
ANIME = os.path.join(BASE, 'public', 'anime')
IMG_DIR = os.path.join(BASE, 'img')

actual_images = {}
for f in os.listdir(IMG_DIR):
    actual_images[f.lower()] = f

broken = []

for root, dirs, files in os.walk(ANIME):
    for f in files:
        if not f.endswith('.html'):
            continue
        if 'descargar' in f.lower():
            continue
        path = os.path.join(root, f)
        with open(path, 'r', encoding='utf-8') as fh:
            content = fh.read()
        
        rel = os.path.relpath(path, ANIME)
        
        # Find thumb references in JavaScript
        thumbs = re.findall(r"thumb:\s*'([^']+)'", content)
        thumbs += re.findall(r'thumb:\s*"([^"]+)"', content)
        
        for ref in thumbs:
            if ref.startswith('http'):
                continue
            file_dir = os.path.dirname(path)
            abs_path = os.path.normpath(os.path.join(file_dir, ref))
            
            if not os.path.exists(abs_path):
                # Try to find match
                basename = os.path.basename(ref)
                name_lower = basename.lower()
                name_no_ext = os.path.splitext(name_lower)[0]
                
                found = None
                for ext in ['.webp', '.png', '.jpg', '.jpeg']:
                    key = name_no_ext + ext
                    if key in actual_images:
                        found = actual_images[key]
                        break
                
                broken.append((rel, ref, found or 'NOT FOUND'))

print(f"Broken episode thumbnails: {len(broken)}")
for page, ref, fix in broken:
    print(f"  {page}")
    print(f"    BAD:  {ref}")
    print(f"    GOOD: {fix}")
    print()
