with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
scripts = [m.start() for m in re.finditer(r'<script', text)]
print('Number of scripts:', len(scripts))
for i, pos in enumerate(scripts):
    snippet = text[pos:pos+150].replace('\n', ' ')
    print(f'Script {i}: {snippet}')

last_script = text[scripts[-1]:]
print('--- LAST SCRIPT ---')
print(last_script[:1500])
