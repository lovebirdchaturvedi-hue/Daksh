with open('supplier-login.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('signInWithEmailAndPassword(auth, email, password)')
if idx != -1:
    print(text[idx-100:idx+800])
