import re

print("=== CHECKING ALL AUTH & REGISTRATION LOGIC ===")

for filename in ['supplier-login.html', 'login.html', 'register-supplier.html', 'register-buyer.html']:
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        print(f"\n--- {filename} ---")
        
        # Look for WhatsApp links
        wa_matches = re.findall(r'href=[\'"][^\'"]*wa\.me[^\'"]*[\'"]', content)
        print("WhatsApp links found:", wa_matches)
        
        # Look for registration form / module scripts
        for m in re.finditer(r'<script type=["\']module["\']>([\s\S]*?)</script>', content):
            snippet = m.group(1).strip()
            # print first 500 chars
            print("Module Script preview:")
            print(snippet[:600])
            print("...")
            
    except Exception as e:
        print(f"Error reading {filename}: {e}")
