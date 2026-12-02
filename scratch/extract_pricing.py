with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Institutional Membership Plans')
if idx != -1:
    with open('scratch/pricing_section.html', 'w', encoding='utf-8') as out:
        out.write(text[idx-200:idx+4000])
    print("Found pricing section!")
else:
    print("Not found")
