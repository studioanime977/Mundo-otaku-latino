import re

path = r'C:\Users\ADMIN\Desktop\Mundo-otaku-latino\public\anime\nanatsu-no-taizai\nanatsu-no-taizai.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

thumbs = re.findall(r"thumb:\s*'([^']+)'", content)
for t in thumbs:
    print(repr(t))
