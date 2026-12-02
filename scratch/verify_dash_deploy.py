import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')

url = 'https://www.apdglobaltrade.com/supplier-dashboard.html'
print('Fetching', url)
for attempt in range(1, 8):
  try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=10) as resp:
      content = resp.read().decode('utf-8', errors='ignore')
      has_card = 'executive-welcome-card' in content
      has_vip = 'vipWelcomeModal' in content
      has_expand = 'Expand your' in content
      print(
          f'Attempt {attempt}: executive_card={has_card}, vip_modal={has_vip},'
          f' expand_msg={has_expand}'
      )
      if has_card and has_vip:
        print('✅ Vercel live deployment of executive welcome card verified!')
        break
  except Exception as e:
    print(f'Attempt {attempt} failed: {e}')
  time.sleep(6)
