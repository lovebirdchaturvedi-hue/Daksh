import sys, re
sys.stdout.reconfigure(encoding='utf-8')

with open('admin.html', 'r', encoding='utf-8') as f:
    text = f.read()

print('--- Quick Assign Toolbar ---')
m = re.search(r'quickAssignEmail.*?</select>', text, re.DOTALL)
if m:
    print(m.group(0))

print('\n--- planMap in admin.html ---')
m2 = re.search(r'const planMap = \{.*?\};', text, re.DOTALL)
if m2:
    print(m2.group(0))

print('\n--- Plan Buttons in Table Rows ---')
m3 = re.search(r'<div style="display:flex; flex-wrap:wrap; gap:4px; max-width:240px;">.*?</div>', text, re.DOTALL)
if m3:
    print(m3.group(0))
