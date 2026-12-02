import codecs

with codecs.open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('>Bank Wire / QR<', '>BHIM UPI / QR (Scan & Pay)<')
text = text.replace('Accepting Google Pay, PhonePe, Paytm & BHIM.', 'Accepting BHIM, Google Pay, PhonePe, Paytm & any UPI app.')

with codecs.open('membership.html', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated tab-manual title to include BHIM explicitly!")
