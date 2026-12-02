import sys
import re

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('public-rfqs.html', 'r', encoding='utf-8') as f:
    c = f.read()

jsonld = re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', c)
print(f"JSON-LD blocks in public-rfqs.html: {len(jsonld)}")
for idx, j in enumerate(jsonld):
    print(f"\n--- Block #{idx} ---")
    print(j[:600])
