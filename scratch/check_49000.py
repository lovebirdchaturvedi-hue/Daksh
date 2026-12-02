import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

matches = [m.start() for m in re.finditer(r'49,?000', c)]
print(f"Occurrences of 49,000 in franchise.html: {len(matches)}")
for pos in matches:
    print(c[max(0, pos-50):min(len(c), pos+50)])
