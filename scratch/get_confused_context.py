with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('CONFUSED')
if idx != -1:
    with open('scratch/confused_full_context.html', 'w', encoding='utf-8') as out:
        out.write(text[idx-500:idx+4500])
    print("Saved context!")
