import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('buyer-rfqs.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
print("=== buyer-rfqs.html scripts & masking ===")
for m in re.finditer(r'<script[\s\S]*?</script>', text):
    s = m.group(0)
    if 'render' in s or 'rfq' in s.lower() or 'mask' in s.lower() or 'unlock' in s.lower() or 'hidden' in s.lower():
        print("Script snippet:")
        print(s[:1000])
        print("="*50)
