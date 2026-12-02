import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
pos = text.find('Verified Supplier')
print(text[pos-100:pos+1500])
