"""Find all broken image references in anime landing pages"""
import re, os

BASE = r'C:\Users\ADMIN\Desktop\Mundo-otaku-latino'
ANIME = os.path.join(BASE, 'public', 'anime')
IMG_DIR = os.path.join(BASE, 'img')

# Get all actual image files (lowercase)
actual_images = {}
for f in os.listdir(IMG_DIR):
    actual_images[f.lower()] = f

broken = []
checked = 0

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
        
        # Find all local image references
        refs = re.findall(r'(?:src|url)\(["\']?([^"\')]*\.(?:webp|png|jpg|jpeg|gif))["\']?\)', content)
        for ref in refs:
            if ref.startswith('http'):
                continue
            file_dir = os.path.dirname(path)
            abs_path = os.path.normpath(os.path.join(file_dir, ref))
            
            if not os.path.exists(abs_path):
                # Check if similar file exists with different extension
                basename = os.path.basename(ref)
                name_without_ext = os.path.splitext(basename)[0].lower()
                
                # Check all extensions
                found_match = False
                for ext in ['.webp', '.png', '.jpg', '.jpeg']:
                    if name_without_ext + ext in actual_images:
                        found_match = True
                        actual_name = actual_images[name_without_ext + ext]
                        broken.append((rel, ref, actual_name))
                        break
                
                if not found_match:
                    broken.append((rel, ref, 'NOT FOUND'))

print(f"Broken images found: {len(broken)}")
print()
for page, ref, fix in broken:
    print(f"  {page}")
    print(f"    BAD:  {ref}")
    print(f"    GOOD: {fix}")
    print()
