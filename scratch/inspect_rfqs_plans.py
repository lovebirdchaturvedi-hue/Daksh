import sys, re
sys.stdout.reconfigure(encoding='utf-8')

with open('supplier-rfqs.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('PAID_PLANS')
if pos != -1:
    print(text[pos-100:pos+800])
else:
    pos2 = text.find('isPaid')
    print(text[pos2-100:pos2+800])
