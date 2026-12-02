import sys
import re

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('membership.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('id="tab-memberships"')
if pos != -1:
    print(c[pos:pos+2500])
