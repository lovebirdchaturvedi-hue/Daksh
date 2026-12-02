with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="tab-paypal"')
print(text[idx-50:idx+600])
