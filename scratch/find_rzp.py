with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('async function initiateRazorpay')
if idx != -1:
    with open('scratch/razorpay_membership.js', 'w', encoding='utf-8') as out:
        out.write(text[idx:idx+2500])
    print("Found initiateRazorpay!")
else:
    print("Not found initiateRazorpay")
