import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
scripts = [m.start() for m in re.finditer(r'<script', c)]
print(f"Total script tags: {len(scripts)}")
for idx, pos in enumerate(scripts[-4:]):
    print(f"\n--- Script #{len(scripts)-4+idx} at pos {pos} ---")
    print(c[pos:pos+400])
