import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('membership.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(1620, min(len(lines), 1645)):
    print(f"{i+1}: {lines[i].strip()}")
