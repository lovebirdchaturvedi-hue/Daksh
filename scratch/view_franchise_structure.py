import sys
import re

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

print("Length of franchise.html:", len(c))

# Find headings
headings = re.findall(r'<h[1-4][^>]*>([\s\S]*?)</h[1-4]>', c)
print(f"Headings found ({len(headings)}):")
for h in headings[:25]:
    clean_h = re.sub(r'<[^>]+>', '', h).strip()
    print("  -", clean_h)

# Search for plans / pricing cards
plans = re.findall(r'class="[^"]*plan[^"]*"', c)
print("Plan classes found:", len(plans))
