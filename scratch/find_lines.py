import sys

sys.stdout.reconfigure(encoding='utf-8')
admin_path = r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\admin.html'
with open(admin_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print('Total lines in admin.html:', len(lines))
for i, l in enumerate(lines):
    if '<header>' in l:
        print('header at line', i+1)
    if 'id="tbody"' in l:
        print('tbody at line', i+1)
    if '<script type="module">' in l:
        print('script module at line', i+1)
    if 'QUICK RFQ MODAL' in l:
        print('QUICK RFQ MODAL at line', i+1)
