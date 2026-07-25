import re, os

path = r'C:\Users\ADMIN\Desktop\Mundo-otaku-latino\public\anime\nanatsu-no-taizai\nanatsu-no-taizai.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

thumbs = re.findall(r"thumb:\s*'([^']+)'", content)
print('Thumbnails:')
for t in thumbs:
    print(f'  {t}')

# Check which ones are broken
img_dir = r'C:\Users\ADMIN\Desktop\Mundo-otaku-latino\img'
actual = {f.lower(): f for f in os.listdir(img_dir)}

for ref in thumbs:
    if ref.startswith('http'):
        continue
    file_dir = os.path.dirname(path)
    abs_path = os.path.normpath(os.path.join(file_dir, ref))
    exists = os.path.exists(abs_path)
    if not exists:
        name = os.path.basename(ref).lower()
        name_no_ext = os.path.splitext(name)[0]
        found = None
        for ext in ['.webp', '.png', '.jpg']:
            if name_no_ext + ext in actual:
                found = actual[name_no_ext + ext]
                break
        print(f'  BROKEN: {ref}')
        print(f'  FIX TO: {found or "NOT FOUND"}')
