import os
import re

for root, dirs, files in os.walk('.'):
    if '.git' in root or 'node_modules' in root or 'scratch' in root: continue
    for f in files:
        if f.endswith('.html') or f.endswith('.js'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fl:
                c = fl.read()
                if '2499' in c or '2,499' in c:
                    print(f"Found 2499 in {p}")
                    for line in c.splitlines():
                        if '2499' in line or '2,499' in line:
                            print("  ", line.strip()[:100])
