import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('// 3. Render automatchSection if not expired')
if idx == -1:
    idx = text.find('loadMatchedRFQs')
if idx == -1:
    idx = text.find('automatchSection')
    idx = text.find('automatchSection', idx+200)
    idx = text.find('automatchSection', idx+200)

print(text[idx:idx+3500])
