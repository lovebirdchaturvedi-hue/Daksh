import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('strip.innerHTML =')
pos_rfq = c.find('id="rfqModal"')
print("Between strip and rfqModal:")
print(repr(c[pos+500:pos_rfq+50]))
