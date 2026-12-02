import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('admin.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('button style="background:#0284c7;')
print(text[pos:pos+1000])
