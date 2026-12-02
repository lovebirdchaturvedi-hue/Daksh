import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('assets/js/live_rfqs_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
commodities = re.findall(r'commodity:\s*["\']([^"\']+)["\']', text)
print(f"Total RFQs: {len(commodities)}")

from collections import Counter
counts = Counter()
for c in commodities:
    c_lower = c.lower()
    for target in ['pigeon pea', 'toor', 'tur', 'maize', 'corn', 'soybean', 'soya', 'rice', 'basmati', 'green gram', 'mung', 'moong', 'lentil', 'masoor', 'millet', 'bajra', 'sorghum', 'ragi']:
        if target in c_lower:
            counts[target] += 1

print("Commodity counts:")
for k, v in sorted(counts.items()):
    print(f"  {k}: {v}")
