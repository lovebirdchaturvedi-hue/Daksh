import sys

sys.stdout.reconfigure(encoding='utf-8')

reg_path = r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\register-supplier.html'
with open(reg_path, 'r', encoding='utf-8') as f:
  text = f.read()

old_msg = 'successEl.textContent = "✅ Account created successfully! Directing to your Matched RFQs Dashboard...";'
new_msg = 'successEl.textContent = "✨ Account created successfully! Preparing your Executive Trade Desk to expand your business worldwide...";'

old_redir = 'location.href = "/supplier-dashboard.html";'
new_redir = 'location.href = "/supplier-dashboard.html?signup=success";'

if old_msg in text:
  text = text.replace(old_msg, new_msg, 1)
  print('Replaced success message')
else:
  print('old_msg not found')

if old_redir in text:
  text = text.replace(old_redir, new_redir, 1)
  print('Replaced redirect to /supplier-dashboard.html?signup=success')
else:
  print('old_redir not found')

with open(reg_path, 'w', encoding='utf-8') as f:
  f.write(text)

print('Updated register-supplier.html successfully!')
