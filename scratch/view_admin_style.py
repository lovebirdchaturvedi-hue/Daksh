import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('admin.html', 'r', encoding='utf-8') as f:
    c = f.read()

print("Length of admin.html:", len(c))
pos = c.find('<style>')
pos_end = c.find('</style>')
print(c[pos:pos+2000])
