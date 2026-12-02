import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')

url = 'https://www.apdglobaltrade.com/admin.html'
print('Fetching', url)
for attempt in range(1, 8):
  try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=10) as resp:
      content = resp.read().decode('utf-8', errors='ignore')
      has_master = 'master_suppliers_data.js' in content
      has_unban = 'class="unban"' in content
      has_pulse = 'realTimePulse' in content
      print(
          f'Attempt {attempt}: master_data={has_master}, unban={has_unban},'
          f' pulse={has_pulse}'
      )
      if has_unban and has_master:
        print('✅ Vercel live deployment verified!')
        break
  except Exception as e:
    print(f'Attempt {attempt} failed: {e}')
  time.sleep(6)
