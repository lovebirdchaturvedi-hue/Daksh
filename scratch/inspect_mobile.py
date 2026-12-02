import re
import sys

# Ensure stdout encodes safely on Windows
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

print("File size:", len(c))
headers = re.findall(r'<header[\s\S]*?</header>', c)
for h in headers:
    print("=== HEADER ===")
    print(h[:600])

navs = re.findall(r'<nav[\s\S]*?</nav>', c)
for n in navs:
    print("=== NAV ===")
    print(n[:600])

mob = re.findall(r'class="mobile-action-bar"[\s\S]*?</div>\s*</div>', c)
for m in mob:
    print("=== MOBILE BAR ===")
    print(m)

# Find any instances of mobile-action-bar
matches = [m.start() for m in re.finditer(r'mobile-action-bar', c)]
print("mobile-action-bar occurrences:", len(matches))
for pos in matches:
    print("--- context around pos", pos, "---")
    print(c[max(0, pos-100):min(len(c), pos+300)])
