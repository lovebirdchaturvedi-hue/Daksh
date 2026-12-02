import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find("card.className = 'lead-card';")
if idx != -1:
    print(text[idx:idx+3500])
