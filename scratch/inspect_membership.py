import re

with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

with open('scratch/membership_summary.txt', 'w', encoding='utf-8') as out:
    out.write(f"Length of membership.html: {len(text)}\n")
    
    # Find section headers or pricing containers
    headers = re.findall(r'<h[1-4][^>]*>(.*?)</h[1-4]>', text, re.IGNORECASE)
    out.write("Headings:\n" + "\n".join([re.sub('<[^<]+?>', '', h).strip() for h in headers[:25]]) + "\n\n")

    # Look for button onclick or payment functions
    functions = re.findall(r'function\s+([a-zA-Z0-9_]+)\s*\(', text)
    out.write("Functions in membership.html:\n" + ", ".join(set(functions)) + "\n\n")

    # Look for pay/checkout buttons
    buttons = re.findall(r'<button[^>]*>.*?</button>', text, re.DOTALL | re.IGNORECASE)
    out.write(f"Buttons found: {len(buttons)}\n")
    for b in buttons:
        clean = re.sub(r'\s+', ' ', b)[:160]
        out.write(clean + "\n")

print("Wrote summary to scratch/membership_summary.txt")
