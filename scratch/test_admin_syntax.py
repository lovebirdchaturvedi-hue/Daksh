import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open(
    r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\admin.html',
    'r',
    encoding='utf-8',
) as f:
  text = f.read()

# Find all <script type="module"> ... </script>
scripts = re.findall(r'<script type="module">([\s\S]*?)</script>', text)
print(f'Found {len(scripts)} module scripts')

for i, s in enumerate(scripts):
  # replace imports that node cannot resolve locally without network
  # replace 'from "https://...' with dummy objects
  s_clean = re.sub(
      r'import\s+.*?from\s+[\'"][^\'"]+[\'"];?',
      '// import stubbed for syntax check',
      s,
  )
  test_file = f'c:/Users/DELL/.gemini/antigravity/playground/vacant-ride/daksh_repo/scratch/test_admin_script_{i}.mjs'
  with open(test_file, 'w', encoding='utf-8') as tf:
    tf.write(s_clean)

  res = subprocess.run(
      ['node', '--check', test_file], capture_output=True, text=True
  )
  if res.returncode == 0:
    print(f'Script {i} syntax OK!')
  else:
    print(f'Script {i} syntax ERROR:\n', res.stderr)
