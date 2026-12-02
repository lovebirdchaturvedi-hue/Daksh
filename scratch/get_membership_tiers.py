import re
with open('membership.html', 'r', encoding='utf-8') as f:
    html = f.read()
plans = re.findall(r'<div class="plan[^"]*">([\s\S]*?)</div>\s*</div>', html)
print(f"Found {len(plans)} plans")
for p in plans:
    name_m = re.search(r'<h3>(.*?)</h3>', p)
    price_m = re.search(r'<div class="price">(.*?)</div>', p)
    if name_m and price_m:
        print(f"Plan: {name_m.group(1)} | Price: {price_m.group(1)}")
