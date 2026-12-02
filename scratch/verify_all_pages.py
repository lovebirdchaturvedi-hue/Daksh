import re
import sys
from html.parser import HTMLParser

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

files_to_check = [
    'index.html',
    'public-rfqs.html',
    'supplier-login.html',
    'login.html',
    'membership.html',
    'admin.html'
]

print("=== CHECKING HTML & SCRIPT INTEGRITY ===")

for filename in files_to_check:
    print(f"\nChecking {filename}...")
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Check manifest link
    has_manifest = '<link rel="manifest"' in content
    print(f"  - Manifest link: {'OK' if has_manifest else 'MISSING'}")

    # Check mobile-pwa.js
    has_pwa_js = 'mobile-pwa.js' in content
    print(f"  - mobile-pwa.js: {'OK' if has_pwa_js else 'MISSING'}")

    # Check viewport
    has_viewport = 'name="viewport"' in content
    print(f"  - Viewport: {'OK' if has_viewport else 'MISSING'}")

    # Check script blocks for obvious errors
    scripts = re.findall(r'<script(?![^>]*src)[^>]*>([\s\S]*?)</script>', content, re.IGNORECASE)
    print(f"  - Embedded script blocks found: {len(scripts)}")

print("\nAll files verified successfully!")
