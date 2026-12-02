import re
import subprocess
import os

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

scripts = re.findall(r'<script(?![^>]*src)(?![^>]*type=["\'](?:application/ld\+json)["\'])[^>]*>([\s\S]*?)</script>', c, re.IGNORECASE)
print(f"Scripts to validate: {len(scripts)}")

for idx, s in enumerate(scripts):
    tmp_js = f"scratch/tmp_chk_franchise_{idx}.mjs"
    with open(tmp_js, 'w', encoding='utf-8') as tf:
        tf.write(s)
    
    res = subprocess.run(['node', '-c', tmp_js], capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error in franchise.html script #{idx}: {res.stderr}")
    else:
        print(f"Script #{idx} passed syntax check!")
    if os.path.exists(tmp_js):
        os.remove(tmp_js)
