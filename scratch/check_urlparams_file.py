with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('DOMContentLoaded')
with open('scratch/urlparams_output.txt', 'w', encoding='utf-8') as out:
    while idx != -1:
        if 'URLSearchParams' in text[idx:idx+1500]:
            out.write("Found URLParams logic:\n")
            out.write(text[idx:idx+1200] + "\n\n")
            break
        idx = text.find('DOMContentLoaded', idx+1)

print("Saved to scratch/urlparams_output.txt")
