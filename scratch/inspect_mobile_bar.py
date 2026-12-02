import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('id="mobileActionBar"')
if pos != -1:
    print(c[pos-200:pos+1000])
