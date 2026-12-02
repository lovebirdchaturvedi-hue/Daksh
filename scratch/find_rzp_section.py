with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="razorpaySection"')
if idx != -1:
    with open('scratch/razorpay_section.html', 'w', encoding='utf-8') as out:
        out.write(text[idx:idx+2500])
    print("Found razorpaySection!")
else:
    print("Not found razorpaySection")
