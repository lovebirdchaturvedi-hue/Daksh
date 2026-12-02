with open('supplier-login.html', 'r', encoding='utf-8', errors='ignore') as fp:
    c = fp.read()
with open('scratch/supplier_login_head.html', 'w', encoding='utf-8') as out:
    out.write(c[:3000])
print("Saved first 3000 of supplier-login.html")
