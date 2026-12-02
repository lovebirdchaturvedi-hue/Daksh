import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'<script[\s\S]*?</script>', text)
for i, m in enumerate(matches):
    print(f"=== SCRIPT {i} (len: {len(m)}) ===")
    print(m[:1000])
