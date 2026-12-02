with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="paymentModal"')
print(text[idx:idx+1500])
