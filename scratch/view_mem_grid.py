import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('membership.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('id="tab-memberships"')
print(c[pos:pos+500])
