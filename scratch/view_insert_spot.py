import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('id="marketplace-products"')
pos_end = c.find('</section>', pos)
print("Position:", pos_end)
print(c[pos_end-200:pos_end+300])
