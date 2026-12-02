with open('register-supplier.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find("const adminMsg = ` New Supplier Registered")
if idx != -1:
    print(text[idx:idx+1500])
