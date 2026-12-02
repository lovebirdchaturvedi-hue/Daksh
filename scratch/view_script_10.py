import re

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

scripts = re.findall(r'<script(?![^>]*src)(?![^>]*type=["\'](?:application/ld\+json|module)["\'])[^>]*>([\s\S]*?)</script>', c, re.IGNORECASE)

s = scripts[10]
print("Script 10 lines count:", len(s.splitlines()))
for i, line in enumerate(s.splitlines()[50:75], 51):
    print(f"{i}: {line}")
