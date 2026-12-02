import sys
import re

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Let's inspect where 49,000 is located
pos1 = c.find('₹49,000')
print("=== ₹49,000 CONTEXT ===")
print(c[pos1-300:pos1+800])

# Let's inspect terms & conditions
pos2 = c.find('termsAgree')
print("\n=== TERMS & CONDITIONS CONTEXT ===")
print(c[pos2-200:pos2+1200])

# Let's inspect payment script around amount: 49000
pos3 = c.find('amount: 49000')
print("\n=== PAYMENT SCRIPT CONTEXT ===")
print(c[pos3-300:pos3+800])
