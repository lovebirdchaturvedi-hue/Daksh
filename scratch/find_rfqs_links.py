import re

with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for idx, line in enumerate(lines):
    if 'supplier-rfqs.html' in line or 'Browse All' in line or 'rfqs' in line.lower() and '<a' in line:
        print(f"Line {idx+1}: {line.strip()}")
