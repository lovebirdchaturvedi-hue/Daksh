import json, re

with open('assets/js/live_rfqs_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

# find commodities
comms = re.findall(r'"commodity":\s*"([^"]+)"', text)
print(f"Total RFQs in live_rfqs_data.js: {len(comms)}")
print(f"Sample commodities: {list(set(comms))[:25]}")
