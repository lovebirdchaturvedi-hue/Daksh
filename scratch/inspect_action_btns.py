import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('admin.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('renderSuppliersTable')
print(text[pos+1800:pos+3500])
