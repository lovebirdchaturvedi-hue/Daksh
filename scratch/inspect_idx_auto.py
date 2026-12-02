with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'initSearchAutocomplete', text)]
print('Matches in index.html:', len(matches))
for pos in matches:
    print(text[pos-100:pos+300])
