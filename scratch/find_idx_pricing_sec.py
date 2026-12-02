import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'class="pricing', text)]
if not matches:
    matches = [m.start() for m in re.finditer(r'id="pricing', text)]
if not matches:
    matches = [m.start() for m in re.finditer(r'Verified Supplier', text)]

print('Matches:', len(matches))
for pos in matches[:5]:
    print(text[pos-50:pos+350])
    print('='*40)
