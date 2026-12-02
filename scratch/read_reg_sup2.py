with open('register-supplier.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('btn.addEventListener("click"')
if idx == -1:
    idx = text.find('btn.onclick')
if idx == -1:
    idx = text.find('createUserWithEmailAndPassword')
if idx != -1:
    print(text[idx:idx+2500])
