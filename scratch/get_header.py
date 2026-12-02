with open('index.html', 'r', encoding='utf-8', errors='ignore') as fp:
    c = fp.read()

idx_hdr = c.find('<header')
idx_hdr_end = c.find('</header>', idx_hdr) + 9

with open('scratch/current_header.html', 'w', encoding='utf-8') as out:
    out.write(c[idx_hdr:idx_hdr_end])

print(f"Saved current header ({idx_hdr_end - idx_hdr} chars)")
