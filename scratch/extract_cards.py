with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Institutional Membership Plans')
if idx != -1:
    with open('scratch/pricing_cards_actual.html', 'w', encoding='utf-8') as out:
        out.write(text[idx+3000:idx+12000])
    print("Found cards chunk!")
