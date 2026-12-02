import sys
import re

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

matches = [m.start() for m in re.finditer(r'href="[^"]*franchise[^"]*"', c, re.IGNORECASE)]
print(f"Occurrences of franchise links in index.html: {len(matches)}")
for pos in matches:
    print(c[max(0, pos-40):min(len(c), pos+100)])
