with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")
for i, line in enumerate(lines):
    if '<script type="module">' in line:
        print(f"module script starts at line {i+1}")
    if 'renderMockLeads' in line:
        print(f"renderMockLeads at line {i+1}")
    if '</script>' in line and i > 150:
        print(f"script ends at line {i+1}")
        break
