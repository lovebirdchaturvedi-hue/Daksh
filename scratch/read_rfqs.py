with open('public-rfqs.html', 'r', encoding='utf-8', errors='ignore') as fp:
    c = fp.read()
with open('scratch/public_rfqs_head.html', 'w', encoding='utf-8') as out:
    out.write(c[:4000])
print("Saved first 4000 chars of public-rfqs.html")
