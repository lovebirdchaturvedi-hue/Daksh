import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

body_start = c.find('<body>')
print(c[body_start+17000:body_start+23000])
