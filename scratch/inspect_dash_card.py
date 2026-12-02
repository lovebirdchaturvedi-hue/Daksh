import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

dash_path = r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\supplier-dashboard.html'
with open(dash_path, 'r', encoding='utf-8') as f:
  text = f.read()

card_start = text.find('<div class="card">')
card_end = text.find('<!-- AUTOMATCH DASHBOARD')

print('card_start:', card_start)
print('card_end:', card_end)
print('Old card content:')
print(text[card_start:card_end])
