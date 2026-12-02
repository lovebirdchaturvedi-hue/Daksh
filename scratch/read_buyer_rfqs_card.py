import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('buyer-rfqs.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('function renderCards(data)')
if idx != -1:
    print(text[idx:idx+2500])
