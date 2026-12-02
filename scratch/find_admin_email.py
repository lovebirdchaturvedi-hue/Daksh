import os
import re

for root, dirs, files in os.walk('.'):
    if '.git' in root or 'node_modules' in root or 'scratch' in root: continue
    for f in files:
        if f.endswith('.html') or f.endswith('.js'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fl:
                c = fl.read()
                if 'admin@apdglobaltrade.com' in c:
                    print(f"Found admin@apdglobaltrade.com in {p}")
