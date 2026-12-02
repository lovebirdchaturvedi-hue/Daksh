import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
scripts = re.findall(r'<script(?![^>]*src)[^>]*>([\s\S]*?)</script>', c)
print(scripts[2][:2000])
