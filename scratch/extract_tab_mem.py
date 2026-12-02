with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="tab-memberships"')
if idx != -1:
    with open('scratch/tab_memberships_chunk.html', 'w', encoding='utf-8') as out:
        out.write(text[idx:idx+4500])
    print("Found tab-memberships!")
else:
    print("Not found")
