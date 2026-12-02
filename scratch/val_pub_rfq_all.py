import json
import re
import subprocess

with open('public-rfqs.html', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Validate JSON-LD
m = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', text, re.DOTALL)
if m:
    parsed = json.loads(m.group(1))
    print("[OK] JSON-LD Schema valid! Items:", len(parsed.get('itemListElement', [])))
else:
    print("[ERR] JSON-LD not found")

# 2. Validate JavaScript blocks
scripts = re.findall(r'<script(?![^>]*application/ld\+json)[^>]*>\s*(.*?)\s*</script>', text, re.DOTALL)
print(f"Validating {len(scripts)} JS script blocks in public-rfqs.html...")
for i, s in enumerate(scripts):
    if not s.strip(): continue
    ext = '.mjs' if ('import ' in s or 'export ' in s) else '.js'
    fn = f'scratch/val_rfq_{i}{ext}'
    with open(fn, 'w', encoding='utf-8') as sf: sf.write(s)
    res = subprocess.run(['node', '-c', fn], capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[ERR] Script #{i} error:\n{res.stderr}")
    else:
        print(f"[OK] Script #{i} OK")
