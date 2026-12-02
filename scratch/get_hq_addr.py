with open('contact.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Global Headquarters (Registered Office)')
with open('scratch/hq_address.txt', 'w', encoding='utf-8') as out:
    out.write(text[idx-50:idx+600])

print("Saved HQ address snippet")
