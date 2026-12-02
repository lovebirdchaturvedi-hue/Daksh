import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open(r'C:/Users/DELL/.gemini/antigravity/brain/3f8d91c6-b7b3-4303-84d4-e62f4c4dec7d/.system_generated/steps/5545/content.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for idx, line in enumerate(lines):
    if 'how-to-apply-for-a-bisleri' in line or 'Bisleri Distributorship' in line or 'Investment Cost' in line or 'Security Deposit' in line:
        print(f"Line {idx+1}: {line.strip()[:120]}")
