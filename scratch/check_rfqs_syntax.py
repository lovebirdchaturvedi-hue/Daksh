import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open(
    r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\admin-rfqs.html',
    'r',
    encoding='utf-8',
) as f:
  text = f.read()

scripts = re.findall(r'<script(?:\s+type="module")?>([\s\S]*?)</script>', text)
print(f'Total scripts in admin-rfqs.html: {len(scripts)}')
for i, s in enumerate(scripts):
  s_clean = re.sub(
      r'import\s+.*?from\s+[\'"][^\'"]+[\'"];?', '// import stub', s
  )
  test_f = f'c:/Users/DELL/.gemini/antigravity/playground/vacant-ride/daksh_repo/scratch/test_rfq_script_{i}.mjs'
  with open(test_f, 'w', encoding='utf-8') as tf:
    tf.write(s_clean)
  res = subprocess.run(
      ['node', '--check', test_f], capture_output=True, text=True
  )
  if res.returncode == 0:
    print(f'Script {i} syntax OK!')
  else:
    print(f'Script {i} syntax error:\n', res.stderr)
