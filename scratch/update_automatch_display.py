import sys

sys.stdout.reconfigure(encoding='utf-8')

dash_path = r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\supplier-dashboard.html'
with open(dash_path, 'r', encoding='utf-8') as f:
  text = f.read()

old_sec = (
    '<div id="automatchSection" class="card" style="margin-top: 0; display:'
    ' none;">'
)
new_sec = (
    '<div id="automatchSection" class="card" style="max-width: 960px; margin:'
    ' 0 auto 20px; display: block;">'
)

if old_sec in text:
  text = text.replace(old_sec, new_sec, 1)
  print('Updated automatchSection to display: block and max-width: 960px')
else:
  print('old_sec not found')

with open(dash_path, 'w', encoding='utf-8') as f:
  f.write(text)

print('Updated successfully!')
