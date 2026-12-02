import sys

sys.stdout.reconfigure(encoding='utf-8')
with open(
    r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\admin.html',
    'r',
    encoding='utf-8',
) as f:
  text = f.read()

print('Checking admin.html:')
print(
    '1. master_suppliers_data.js included:',
    '/assets/js/master_suppliers_data.js' in text,
)
print('2. unban button included:', 'class="unban"' in text)
print('3. ban button included:', 'class="ban"' in text)
print(
    '4. hideBulkToggle unchecked:',
    '<input type="checkbox" id="hideBulkToggle" style=' in text,
)
print(
    '5. apd_supplier_channel listener:',
    "BroadcastChannel('apd_supplier_channel')" in text,
)
print('6. sortLatestFirst present:', 'sortLatestFirst' in text)
print('7. plan enterprise_1yr ($2,499):', 'enterprise_1yr' in text)
print('8. plan elite_1yr ($999):', 'elite_1yr' in text)
print('9. plan verified_1yr ($299):', 'verified_1yr' in text)
print('10. status BANNED badge supported:', 'BANNED' in text)
print('11. status APPROVED badge supported:', 'APPROVED' in text)
print(
    '12. unban onclick target:',
    'upd(\'${sId}\',{status:\'approved\'})' in text,
)
print('13. ban onclick target:', 'upd(\'${sId}\',{status:\'banned\'})' in text)
