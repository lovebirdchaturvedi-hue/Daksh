with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="paymentModal"')
with open('scratch/modal_tabs.html', 'w', encoding='utf-8') as out:
    out.write(text[idx:idx+1500])

print("Saved modal tabs to scratch/modal_tabs.html")
