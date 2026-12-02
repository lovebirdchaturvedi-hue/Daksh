import json
import re

with open('public-rfqs.html', 'r', encoding='utf-8') as f:
    text = f.read()

m = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', text, re.DOTALL)
if m:
    parsed = json.loads(m.group(1))
    print("JSON-LD Schema parsed successfully! Keys:", list(parsed.keys()))
else:
    print("JSON-LD not found")
