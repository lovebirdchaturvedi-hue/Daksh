with open('membership.html', 'r', encoding='utf-8', errors='ignore') as fp:
    c = fp.read()

idx1 = c.find('id="tab-memberships"')
idx2 = c.find('id="tab-trials"', idx1)
if idx2 == -1: idx2 = idx1 + 6000

with open('scratch/membership_tiers_current.html', 'w', encoding='utf-8') as out:
    out.write(c[idx1:idx2])

print(f"Extracted tab-memberships ({idx2-idx1} chars)")
