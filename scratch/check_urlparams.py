with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('DOMContentLoaded')
while idx != -1:
    if 'URLSearchParams' in text[idx:idx+1500]:
        print("Found URLParams logic:")
        print(text[idx:idx+1200])
        break
    idx = text.find('DOMContentLoaded', idx+1)
