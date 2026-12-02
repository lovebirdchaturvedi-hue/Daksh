import sys
import re

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('strip.innerHTML =')
print("Position:", pos)
print(c[pos:pos+1500])
