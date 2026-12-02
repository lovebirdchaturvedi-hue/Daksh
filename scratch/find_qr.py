with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="qrSection"')
if idx != -1:
    with open('scratch/qr_section.html', 'w', encoding='utf-8') as out:
        out.write(text[idx:idx+2500])
    print("Found qrSection!")
else:
    print("Not found qrSection")
