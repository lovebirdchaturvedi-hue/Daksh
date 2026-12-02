import re
import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

print("File size:", len(c))

# Search for 49,000 / 49000
matches = [m.start() for m in re.finditer(r'49,?000', c, re.IGNORECASE)]
print(f"Occurrences of 49,000 / 49000: {len(matches)}")
for pos in matches:
    print("--- Context around 49,000 ---")
    print(c[max(0, pos-100):min(len(c), pos+150)])

# Search for terms and conditions
tc_matches = [m.start() for m in re.finditer(r'terms|condition', c, re.IGNORECASE)]
print(f"\nOccurrences of terms/conditions: {len(tc_matches)}")
for pos in tc_matches[:5]:
    print("--- Context around terms/conditions ---")
    print(c[max(0, pos-50):min(len(c), pos+100)])

# Search for forms / payment handlers
scripts = re.findall(r'<script(?![^>]*src)[^>]*>([\s\S]*?)</script>', c, re.IGNORECASE)
print(f"\nEmbedded scripts count: {len(scripts)}")
for idx, s in enumerate(scripts):
    print(f"Script #{idx} length: {len(s)}")
    if 'razorpay' in s.lower() or 'payment' in s.lower() or 'franchise' in s.lower():
        print(f"  Preview: {s[:300].strip()}")
