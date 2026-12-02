with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('const verifyData = await verifyRes.json();')
print(text[idx:idx+600])
