import os
import re

print("=== Checking supplier-login.html redirects ===")
with open('supplier-login.html', 'r', encoding='utf-8') as f:
    text = f.read()
for m in re.finditer(r'location\.href\s*=\s*([^;]+)', text):
    print(m.group(0))

print("\n=== Checking login.html redirects ===")
with open('login.html', 'r', encoding='utf-8') as f:
    text = f.read()
for m in re.finditer(r'location\.href\s*=\s*([^;]+)', text):
    print(m.group(0))

print("\n=== Checking supplier-dashboard.html redirects & links ===")
with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()
for m in re.finditer(r'supplier-rfqs\.html', text):
    print("Found link to supplier-rfqs.html in supplier-dashboard.html")
    break
