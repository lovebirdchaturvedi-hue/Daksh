with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="manualSection"')
if idx != -1:
    with open('scratch/manual_section_full.html', 'w', encoding='utf-8') as out:
        out.write(text[idx:idx+2500])
    print("Found manualSection full!")
else:
    print("Not found manualSection")
