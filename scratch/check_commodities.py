import re

with open('register-supplier.html', 'r', encoding='utf-8', errors='ignore') as fp:
    c = fp.read()

commodities = re.findall(r'<input[^>]*type="checkbox"[^>]*value="([^"]+)"', c)
print(f"Total commodities in register-supplier.html: {len(commodities)}")
print("Sample commodities:", commodities[:15])

for must_have in ['Rice', 'Sugar', 'Oil', 'Wheat', 'Spices', 'Corn', 'Onion']:
    matching = [x for x in commodities if must_have.lower() in x.lower()]
    print(f"{must_have}: {len(matching)} items found (e.g., {matching[:3]})")

with open('register-buyer.html', 'r', encoding='utf-8', errors='ignore') as fp:
    cb = fp.read()

commodities_buyer = re.findall(r'<input[^>]*type="checkbox"[^>]*value="([^"]+)"', cb)
print(f"\nTotal commodities in register-buyer.html: {len(commodities_buyer)}")
print("Sample commodities:", commodities_buyer[:15])
