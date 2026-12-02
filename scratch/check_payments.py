import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('initiatePayment')
print(text[pos:pos+2500])
