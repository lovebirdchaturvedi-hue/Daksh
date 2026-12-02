import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos2 = c.find('Elite Corridor')
print(c[pos2-1500:pos2])
