import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('register-supplier.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('createUserWithEmailAndPassword(auth,email,password);')
if idx != -1:
    print(text[idx-100:idx+1200])
