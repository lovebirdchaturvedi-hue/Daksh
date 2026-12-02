with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('function initiatePayment(')
print("Index:", idx)
print(repr(text[idx:idx+120]))
