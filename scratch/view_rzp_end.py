with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('async function initiateRazorpay')
print(text[idx+1100:idx+1800])
