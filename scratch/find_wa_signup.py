import os, re

print("Searching for sign up / register links that point to WhatsApp...")

for root, dirs, files in os.walk('.'):
    if '.git' in root or 'node_modules' in root or 'scratch' in root:
        continue
    for file in files:
        if file.endswith('.html'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            for m in re.finditer(r'<a[^>]*href=[\'"][^\'"]*wa\.me[^\'"]*[\'"][^>]*>([\s\S]*?)</a>', content, re.IGNORECASE):
                link_text = m.group(1).strip()
                # strip html tags
                clean_text = re.sub(r'<[^>]+>', '', link_text).strip()
                if any(k in clean_text.lower() for k in ['sign', 'reg', 'account', 'join', 'login', 'otp']):
                    print(f"{path}: text='{clean_text}' -> {m.group(0)[:120]}")
