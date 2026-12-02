import re
import subprocess

files_to_check = [
    'admin.html',
    'admin-rfqs.html',
    'admin-franchise.html',
    'supplier-rfqs.html',
    'supplier-dashboard.html',
    'register-supplier.html',
    'assets/js/live_rfqs_data.js'
]

has_error = False

for filename in files_to_check:
    if filename.endswith('.js'):
        res = subprocess.run(['node', '--check', filename], capture_output=True, text=True)
        if res.returncode != 0:
            print(f"ERROR in {filename}:\n{res.stderr}")
            has_error = True
        else:
            print(f"OK: {filename}")
        continue

    with open(filename, 'r', encoding='utf-8') as f:
        html = f.read()

    scripts = re.findall(r'<script.*?>([\s\S]*?)</script>', html)
    for idx, s in enumerate(scripts):
        if not s.strip(): continue
        # write to temp
        tmp_name = f'scratch/chk_val_{filename.replace(".html","").replace("/","_")}_{idx}.mjs'
        with open(tmp_name, 'w', encoding='utf-8') as tmp:
            tmp.write(s)
        res = subprocess.run(['node', '--check', tmp_name], capture_output=True, text=True)
        if res.returncode != 0:
            print(f"ERROR in {filename} script #{idx}:\n{res.stderr}")
            has_error = True
        else:
            print(f"OK: {filename} script #{idx}")

if not has_error:
    print("\nALL FILES AND INLINE SCRIPTS PASSED SYNTAX CHECK WITH ZERO ERRORS!")
