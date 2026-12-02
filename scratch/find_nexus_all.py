import sys
sys.stdout.reconfigure(encoding='utf-8')

for fname in ['supplier-dashboard.html', 'supplier-rfqs.html', 'membership.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        text = f.read()
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if 'nexus' in line.lower() or 'buyer_1yr' in line.lower():
            print(f"{fname}:{i+1}: {line.strip()[:140]}")
