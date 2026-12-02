import os, glob

for fname in glob.glob('*.html'):
    with open(fname, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        if 'High-Demand Agricultural' in content or 'Pigeon Peas (Toor Dal' in content:
            print(f"Match found in: {fname}")
