import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('public-rfqs.html', 'r', encoding='utf-8') as f:
    c = f.read()

style_start = c.find('<style>')
style_end = c.find('</style>')
print(c[style_start:style_start+3000])
