with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('CONFUSED')
if idx != -1:
    with open('scratch/confused_section.html', 'w', encoding='utf-8') as out:
        out.write(text[idx-200:idx+3500])
    print(f"Found at index {idx}!")
else:
    print("Not found CONFUSED")
