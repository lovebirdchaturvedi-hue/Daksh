import codecs

with codecs.open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

idx1 = c.find('<!-- NEW EXPORTER LAUNCHPAD PLAN')
if idx1 == -1:
    idx1 = c.find('new-exporter-card')
    idx1 = c.rfind('<div', 0, idx1)

idx2 = c.find('Institutional Membership Corridors')
idx2 = c.rfind('<div', 0, idx2)

print(f"Removing from index {idx1} to {idx2}")
print("Snippet being removed starts with:", c[idx1:idx1+150])

c_new = c[:idx1] + c[idx2:]

with codecs.open('index.html', 'w', encoding='utf-8') as f:
    f.write(c_new)

print("Removed new-exporter-card from index.html successfully!")
