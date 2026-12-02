import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

for fname in ['supplier-dashboard.html', 'register-supplier.html']:
  fpath = (
      r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\\'
      + fname
  )
  with open(fpath, 'r', encoding='utf-8') as f:
    text = f.read()

  scripts = re.findall(r'<script(?:\s+type="module")?>([\s\S]*?)</script>', text)
  print(f'=== Testing {fname} ({len(scripts)} scripts) ===')

  for i, s in enumerate(scripts):
    s_clean = re.sub(
        r'import\s+.*?from\s+[\'"][^\'"]+[\'"];?',
        '// import stubbed for syntax check',
        s,
    )
    test_file = f'c:/Users/DELL/.gemini/antigravity/playground/vacant-ride/daksh_repo/scratch/chk_val_{fname}_{i}.mjs'
    with open(test_file, 'w', encoding='utf-8') as tf:
      tf.write(s_clean)

    res = subprocess.run(
        ['node', '--check', test_file], capture_output=True, text=True
    )
    if res.returncode == 0:
      print(f'  Script {i} syntax OK!')
    else:
      print(f'  Script {i} syntax ERROR:\n', res.stderr)
