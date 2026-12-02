import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

with open('scratch/index_summary.txt', 'w', encoding='utf-8') as out:
    out.write(f"Length of index.html: {len(text)}\n")
    headers = re.findall(r'<h[1-4][^>]*>(.*?)</h[1-4]>', text, re.IGNORECASE)
    out.write("Headings in index.html:\n" + "\n".join([re.sub('<[^<]+?>', '', h).strip() for h in headers[:30]]) + "\n\n")

    # Check for pricing or membership links in index.html
    membership_links = re.findall(r'<a[^>]*href=["\'][^"\']*membership[^"\']*["\'][^>]*>.*?</a>', text, re.IGNORECASE)
    out.write(f"Membership links count: {len(membership_links)}\n")
    for ml in membership_links[:5]:
        out.write(ml.strip().replace('\n', ' ') + "\n")

print("Wrote index summary to scratch/index_summary.txt")
