import os, re

print("Searching for 'target_price' and 'Target Price' across all files...")

for root, dirs, files in os.walk('.'):
    if '.git' in root or 'node_modules' in root or 'scratch' in root:
        continue
    for file in files:
        if file.endswith(('.html', '.js')):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            matches = list(re.finditer(r'target[_\s-]?price', content, re.IGNORECASE))
            if matches:
                print(f"{path}: {len(matches)} occurrences")
