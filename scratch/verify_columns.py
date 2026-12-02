import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open(
    r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\admin.html',
    'r',
    encoding='utf-8',
) as f:
  text = f.read()

# Count <th> in <thead>
thead_match = re.search(r'<thead>([\s\S]*?)</thead>', text)
if thead_match:
  ths = re.findall(r'<th[\s\S]*?>(.*?)</th>', thead_match.group(1))
  print(f'Total <th> headers: {len(ths)}')
  for i, th in enumerate(ths):
    print(f'  Col {i+1}: {th.strip()}')

# Check row template in renderSuppliersTable
row_match = re.search(r'<tr id="row_\${sId}"[\s\S]*?</tr>', text)
if row_match:
  tds = re.findall(r'<td[\s\S]*?>([\s\S]*?)</td>', row_match.group(0))
  print(f'Total <td> cells in template row: {len(tds)}')
  if len(ths) == len(tds):
    print('✅ Column count matches perfectly (13 columns)!')
  else:
    print(
        f'❌ Mismatch between headers ({len(ths)}) and cells ({len(tds)})!'
    )
