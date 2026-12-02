import sys
import re

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('public-rfqs.html', 'r', encoding='utf-8') as f:
    c = f.read()

print("Length of public-rfqs.html:", len(c))
mq = re.findall(r'@media[^{]+{[\s\S]*?}\s*}', c)
print(f"Media queries found ({len(mq)}):")
for m in mq:
    print("--- MEDIA QUERY ---")
    print(m)
