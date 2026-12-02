with open('contact.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
lines = text.split('\n')
for line in lines:
    if any(k in line.lower() for k in ['delhi', 'mumbai', 'sector', 'road', 'address', 'office', 'floor']):
        print(line.strip())
