import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

master_data_path = r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\assets\js\master_suppliers_data.js'
with open(master_data_path, 'r', encoding='utf-8') as f:
  c = f.read()

json_str = c.replace('const masterSuppliersData = ', '').rstrip(';\n ')
suppliers = json.loads(json_str)

print(f'Total suppliers loaded from master: {len(suppliers)}')


# Sort latest to oldest
def get_time(s):
  if isinstance(s.get('createdAtMs'), (int, float)) and s.get('createdAtMs') > 0:
    return s['createdAtMs']
  if s.get('isRealUser'):
    return 1790000000000
  return 1700000000000


suppliers.sort(key=get_time, reverse=True)

print('\nTop 5 suppliers in sorted list:')
for i in range(min(5, len(suppliers))):
  s = suppliers[i]
  print(
      f"  #{i+1}: {s.get('email')} | Company: {s.get('companyName')} | Timestamp:"
      f" {s.get('createdAtMs')} | Real: {s.get('isRealUser')}"
  )

# Verify xyztest@gmail.com is #1
assert suppliers[0]['email'] == 'xyztest@gmail.com'
print('\n✅ SUCCESS: xyztest@gmail.com is strictly at index 0 (#1 at the top)!')
