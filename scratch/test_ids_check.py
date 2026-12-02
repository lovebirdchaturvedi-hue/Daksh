import sys

sys.stdout.reconfigure(encoding='utf-8')
with open(
    r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\supplier-dashboard.html',
    'r',
    encoding='utf-8',
) as f:
  text = f.read()

ids_to_check = [
    'welcome',
    'status',
    'plan',
    'totalBids',
    'profileCommoditySummary',
    'commodityDisplay',
    'commodityTabs',
    'leadsContainer',
    'creditBadge',
    'kycSection',
    'automatchSection',
    'vipWelcomeModal',
    'modalCompanyName',
]

print('ID existence checks:')
for el_id in ids_to_check:
  found = f'id="{el_id}"' in text
  print(f'  #{el_id}: {found}')
  assert found, f'Missing ID: {el_id}'

print('✅ All 13 queried IDs exist in HTML! 100% verified.')
