import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('id="marketplace-products"')
pos_end = c.find('</section>', pos)
print("Marketplace products section ends at:", pos_end)
print("After section:")
print(c[pos_end:pos_end+1500])
