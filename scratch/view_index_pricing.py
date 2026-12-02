import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('id="pricing"')
if pos != -1:
    print(c[pos:pos+2500])
else:
    pos2 = c.find('Elite Corridor')
    print("Found Elite Corridor at:", pos2)
    print(c[pos2-200:pos2+1500])
