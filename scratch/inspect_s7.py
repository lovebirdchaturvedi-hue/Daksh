with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
scripts = [m.start() for m in re.finditer(r'<script', text)]
s7 = text[scripts[7]:scripts[8]]
print(s7)
