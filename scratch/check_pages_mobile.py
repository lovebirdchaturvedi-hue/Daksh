import sys
import re

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

def check_file(fname):
    print(f"\n=================== {fname} ===================")
    with open(fname, 'r', encoding='utf-8') as f:
        c = f.read()
    
    # check viewport
    vp = re.findall(r'<meta[^>]*viewport[^>]*>', c, re.IGNORECASE)
    print("Viewport tag:", vp)
    
    # check manifest
    mf = re.findall(r'<link[^>]*manifest[^>]*>', c, re.IGNORECASE)
    print("Manifest link:", mf)
    
    # check header layout
    hdr = re.findall(r'<header[\s\S]*?</header>', c, re.IGNORECASE)
    if hdr:
        print("Header length:", len(hdr[0]))
        # check if there are responsive rules for header
        print("Header preview:", hdr[0][:300].replace('\n', ' '))
    else:
        print("No header tag found")

for page in ['index.html', 'public-rfqs.html', 'supplier-login.html', 'membership.html', 'admin.html']:
    check_file(page)
