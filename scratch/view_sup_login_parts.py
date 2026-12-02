import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('supplier-login.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos_head = c.find('</head>')
print(c[pos_head-400:pos_head])

pos_topbar = c.find('<div class="portal-topbar">')
print(c[pos_topbar:pos_topbar+400])
