with open('register-supplier.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
idx = text.find('const btn = document.getElementById("submitBtn");')
if idx != -1:
    print(text[idx:idx+2500])
