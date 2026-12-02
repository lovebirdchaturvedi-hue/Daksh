import json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('assets/js/live_rfqs_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

json_str = text.split('=', 1)[1].strip().rstrip(';')
data = json.loads(json_str)

for i, r in enumerate(data[:15]):
    print(f"{i+1}: {r['id']} | {r['country']} | {r['commodity']} | {r['quantity']}")
