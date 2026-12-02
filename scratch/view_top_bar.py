import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('id="top-institutional-bar"')
print(c[pos:pos+2500])
