import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
idx = text.find('leadsContainer')
print("leadsContainer occurrences:")
while idx != -1:
    print(text[max(0, idx-100):min(len(text), idx+300)])
    print("="*40)
    idx = text.find('leadsContainer', idx+1)
