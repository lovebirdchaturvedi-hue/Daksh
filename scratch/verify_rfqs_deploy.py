import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')

url = 'https://www.apdglobaltrade.com/admin-rfqs.html'
print('Fetching', url)
for attempt in range(1, 8):
  try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=10) as resp:
      content = resp.read().decode('utf-8', errors='ignore')
      has_bulk = 'bulkCsvTextarea' in content
      has_preview = 'previewTable' in content
      print(f'Attempt {attempt}: bulk_textarea={has_bulk}')
      if has_bulk and has_preview:
        print('✅ Vercel live deployment of admin-rfqs.html verified!')
        break
  except Exception as e:
    print(f'Attempt {attempt} failed: {e}')
  time.sleep(6)
