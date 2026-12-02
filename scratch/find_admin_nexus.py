import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('admin.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
lines = text.splitlines()
for i, line in enumerate(lines):
    if 'nexus' in line.lower() or 'buyer_1yr' in line.lower() or 'buyer membership' in line.lower():
        print(f"admin.html:{i+1}: {line.strip()}")
