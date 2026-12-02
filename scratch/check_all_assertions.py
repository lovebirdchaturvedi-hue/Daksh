import sys

sys.stdout.reconfigure(encoding='utf-8')

with open(
    r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\supplier-dashboard.html',
    'r',
    encoding='utf-8',
) as f:
  dash = f.read()

print('Checking supplier-dashboard.html assertions:')
print('1. Executive card present:', 'executive-welcome-card' in dash)
print('2. VIP modal present:', 'vipWelcomeModal' in dash)
print('3. Expand your commodities Worldwide:', 'Expand your' in dash)
print('4. Upgrade plan link to /membership.html:', '/membership.html' in dash)
print('5. automatchSection present:', 'id="automatchSection"' in dash)
print(
    '6. RFQs directly below welcome card:',
    dash.find('id="automatchSection"') > dash.find('executive-welcome-card'),
)
print('7. IEC statutory credential present:', 'ATLPC3583G' in dash)
print('8. GST credential present:', '08ATLPC3583G1ZL' in dash)
print('9. master_suppliers_data.js loaded:', 'master_suppliers_data.js' in dash)
print(
    '10. checkAndShowVipWelcomeModal defined:',
    'checkAndShowVipWelcomeModal' in dash,
)

with open(
    r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\register-supplier.html',
    'r',
    encoding='utf-8',
) as f:
  reg = f.read()

print('\nChecking register-supplier.html assertions:')
print('1. Redirects with ?signup=success:', 'signup=success' in reg)
print('2. Inspiring expansion success msg:', 'expand your business' in reg)
