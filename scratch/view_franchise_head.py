import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

head_start = c.find('<head>')
head_end = c.find('</head>')
print("=== HEAD TAGS ===")
print(c[head_start:head_start+2000])
