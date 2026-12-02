import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos2 = c.find('Select Verified Supplier ($299)')
print(c[pos2-3500:pos2-2000])
