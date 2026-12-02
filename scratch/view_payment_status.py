import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('payment-status.html', 'r', encoding='utf-8') as f:
    c = f.read()

print("Length of payment-status.html:", len(c))
print(c[:2000])
