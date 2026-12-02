with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('CONFUSED?</span> Start Small')
with open('scratch/confused_target.txt', 'w', encoding='utf-8') as out:
    out.write(text[idx-200:idx+400])

print("Saved confused target")
