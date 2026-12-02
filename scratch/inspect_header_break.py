import sys
import re

sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

header_match = re.search(r'<header[^>]*>.*?</header>', text, flags=re.DOTALL)
if header_match:
    h_text = header_match.group(0)
    print(f"Header length: {len(h_text)}")
    # Find all <a> tags directly in <nav> or header
    a_tags = re.findall(r'<a[^>]*>(?:(?!</a>).)*?</a>', h_text, flags=re.DOTALL)
    for a in a_tags:
        clean_a = re.sub(r'\s+', ' ', a).strip()
        print(f"Nav Link: {clean_a[:120]}")
