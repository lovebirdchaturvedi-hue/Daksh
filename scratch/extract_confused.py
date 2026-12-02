with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('CONFUSED? Start Small')
if idx != -1:
    with open('scratch/confused_section.html', 'w', encoding='utf-8') as out:
        out.write(text[idx-200:idx+3500])
    print("Found confused section!")
else:
    print("Not found")
