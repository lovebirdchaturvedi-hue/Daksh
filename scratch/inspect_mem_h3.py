import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'<h3[^>]*>.*?</h3>', text, re.DOTALL)
print('H3 tags in membership.html:')
for h in matches:
    print('  ', h.strip()[:80])
