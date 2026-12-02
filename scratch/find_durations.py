import sys, re
sys.stdout.reconfigure(encoding='utf-8')

for fname in ['index.html', 'membership.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    for i, line in enumerate(lines):
        if re.search(r'(6\s*(?:month|or)|3\s*month|12\s*month|annual|year)', line, re.IGNORECASE):
            # filter out css or general words if irrelevant
            if any(term in line.lower() for term in ['plan', 'membership', 'tier', 'subscription', 'month', 'validity', 'duration']):
                print(f"{fname}:{i+1}: {line.strip()[:140]}")
