import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

admin_path = r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\admin.html'

with open(admin_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Let's inspect the top part and bottom part
head_idx = content.find('<style>')
style_end_idx = content.find('</style>')
body_start_idx = content.find('<body>')
header_idx = content.find('<header>')
script_idx = content.find('<script type="module">')
quick_rfq_idx = content.find('<!-- QUICK RFQ MODAL -->')

print('Found indices:')
print('head_idx:', head_idx)
print('style_end_idx:', style_end_idx)
print('header_idx:', header_idx)
print('script_idx:', script_idx)
print('quick_rfq_idx:', quick_rfq_idx)
