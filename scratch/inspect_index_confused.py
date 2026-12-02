with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('CONFUSED?</span> Start Small')
print(text[idx-200:idx+400])
