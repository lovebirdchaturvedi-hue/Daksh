import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="automatchSection"')
if idx != -1:
    print(text[idx-200:idx+800])
