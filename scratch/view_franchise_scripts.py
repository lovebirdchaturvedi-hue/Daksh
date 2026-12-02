import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Check scripts at bottom of franchise.html
script_pos = c.rfind('<script')
print(c[script_pos:])
