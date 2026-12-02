import sys
import re

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('supplier-login.html', 'r', encoding='utf-8') as f:
    c = f.read()

print("Length of supplier-login.html:", len(c))
# check media queries
mq = re.findall(r'@media[^{]+{[\s\S]*?}\s*}', c)
print(f"Media queries found ({len(mq)}):")
for m in mq:
    print("--- MEDIA QUERY ---")
    print(m)

# check main layout container
body_start = c.find('<body')
print("\nBody opening and first 1000 chars:")
print(c[body_start:body_start+1500])
