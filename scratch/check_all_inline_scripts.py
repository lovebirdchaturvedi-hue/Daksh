import re
import subprocess
import os

files_to_check = [
    'index.html',
    'public-rfqs.html',
    'supplier-login.html',
    'login.html',
    'membership.html',
    'admin.html'
]

has_error = False

for filename in files_to_check:
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find inline scripts
    scripts = re.findall(r'<script(?![^>]*src)(?![^>]*type=["\'](?:application/ld\+json|module)["\'])[^>]*>([\s\S]*?)</script>', content, re.IGNORECASE)
    
    for idx, s in enumerate(scripts):
        if not s.strip():
            continue
        tmp_js = f"scratch/tmp_chk_{idx}.js"
        with open(tmp_js, 'w', encoding='utf-8') as tf:
            tf.write(s)
        
        res = subprocess.run(['node', '-c', tmp_js], capture_output=True, text=True)
        if res.returncode != 0:
            print(f"Error in {filename} script #{idx}: {res.stderr}")
            has_error = True
        if os.path.exists(tmp_js):
            os.remove(tmp_js)

if not has_error:
    print("ALL inline scripts in all modified HTML files pass Node.js syntax check 100%!")
