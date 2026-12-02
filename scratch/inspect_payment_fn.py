import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('function initiatePayment')
if pos != -1:
    print(text[pos:pos+2500])
else:
    pos2 = text.find('window.initiatePayment')
    print(text[pos2:pos2+2500])
