with open('suppliers.html', 'r', encoding='utf-8', errors='ignore') as fp:
    c = fp.read()

idx = c.find('Verified')
while idx != -1:
    print(c[idx-30:idx+120].strip().replace('\n', ' '))
    idx = c.find('Verified', idx+1)
    if idx > 15000: break
