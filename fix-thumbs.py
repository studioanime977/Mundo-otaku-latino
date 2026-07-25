"""Fix broken episode thumbnail references in landing pages"""
import re, os

BASE = r'C:\Users\ADMIN\Desktop\Mundo-otaku-latino'
ANIME = os.path.join(BASE, 'public', 'anime')

# Fixes: (file, old_thumb, new_thumb)
fixes = [
    # .jpg -> .webp
    ('attack-on-titan/attack-on-titan.html', "../../../img/Attack on Titan S2.jpg", "../../../img/Attack on Titan S2.webp"),
    ('attack-on-titan/attack-on-titan.html', "../../../img/Attack on Titan S3.jpg", "../../../img/Attack on Titan S3.webp"),
    ('attack-on-titan/attack-on-titan.html', "../../../img/Attack on Titan movie.jpg", "../../../img/Attack on Titan movie.webp"),
    ('boruto/boruto.html', "../../../img/borutocads.jpg", "../../../img/borutocads.webp"),
    ('dragon-ball/dragon-ball.html', "../../../img/Dragon Ball Z.jpg", "../../../img/Dragon Ball Z.webp"),
    ('hotarubi-no-mori-e/hotarubi-no-mori-e.html', "../../../img/Hotarubi no Mori e.jpg", "../../../img/Hotarubi no Mori e.webp"),
    ('hotarubi-no-mori-e/movie.html', "../../../img/Hotarubi no Mori e.jpg", "../../../img/Hotarubi no Mori e.webp"),
    ('k-pop-demon-hunter/k-pop-demon-hunter.html', "../../../img/Las guerras K-Pop Demon Hunters.jpg", "../../../img/Las guerras K-Pop Demon Hunters.webp"),
    ('mob-psycho-100/mob-psycho-100.html', "../../../img/Mob Psycho 100 S1.jpg", "../../../img/Mob Psycho 100 S1.webp"),
    ('naruto/naruto.html', "../../../img/Naruto Classic.jpg", "../../../img/Naruto Classic.webp"),
    ('one-piece/one-piece.html', "../../../img/One Piece East Blue.png", "../../../img/One Piece East Blue.webp"),
    ('sao-progressive/sao-progressive.html', "../../../img/Sword Art Online Progressive Movie.png", "../../../img/Sword Art Online Progressive Movie.webp"),
    ('superman2025/superman2025.html', "../../../img/superman 2025.png", "../../../img/superman 2025.webp"),
    ('tu-nombre/tu-nombre.html', "../../../img/tu-nombre.jpg", "../../../img/tu-nombre.webp"),
    # URL-encoded -> decoded
    ('jujutsu-kaisen/jujutsu-kaisen.html', "../../../img/Jujutsu%20Kaisen%20S2.webp", "../../../img/Jujutsu Kaisen S2.webp"),
    # Missing images -> use existing alternatives
    ('jujutsu-kaisen/jujutsu-kaisen.html', "../../../img/Jujutsu Kaisen 0.jpg", "../../../img/Jujutsu Kaisen 0.webp"),
    ('nanatsu-no-taizai/nanatsu-no-taizai.html', "../../../img/Nanatsu no taizai La Maldici\u00f3n de la Luz.jpg", "../../../img/Nanatsu no Taizai S4.webp"),
    ('nanatsu-no-taizai/nanatsu-no-taizai.html', "../../../img/Nanatsu no taizai Prisioneros del Cielo.webp", "../../../img/Nanatsu no Taizai S3.webp"),
]

fixed = 0
for landing_file, old_thumb, new_thumb in fixes:
    path = os.path.join(ANIME, landing_file)
    if not os.path.exists(path):
        print(f"  SKIP {landing_file} - file not found")
        continue
    
    with open(path, 'r', encoding='utf-8') as fh:
        content = fh.read()
    
    if old_thumb in content:
        content = content.replace(old_thumb, new_thumb)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(content)
        fixed += 1
        print(f"  FIXED {landing_file}: {old_thumb.split('/')[-1]} -> {new_thumb.split('/')[-1]}")
    else:
        print(f"  SKIP {landing_file} - pattern not found")

print(f"\nFixed {fixed} files")
