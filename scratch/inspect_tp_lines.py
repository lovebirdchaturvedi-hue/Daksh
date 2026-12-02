import sys
sys.stdout.reconfigure(encoding='utf-8')

for fname in ['buyer-rfqs.html', 'vip-dashboard.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    print(f"=== {fname} ===")
    for i, line in enumerate(lines):
        if 'target' in line.lower() and 'price' in line.lower():
            for j in range(max(0, i-3), min(len(lines), i+4)):
                print(f"{j+1}: {lines[j]}", end='')
            print("-" * 40)
