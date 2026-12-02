import re, json

with open('assets/js/live_rfqs_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Parse JSON array from JS
match = re.search(r'const liveRfqsData\s*=\s*(\[[\s\S]*?\]);', text)
if match:
    rfqs = json.loads(match.group(1))
    print(f"Loaded {len(rfqs)} RFQs from live_rfqs_data.js")
    
    test_queries = [
        ["Basmati Rice", "Refined Sugar", "Spices"],
        ["Steel & Metals", "Cement"],
        ["Textiles & Apparel"],
        ["Chemicals & Polymers"],
        ["Edible Oils", "Tea & Coffee"]
    ]
    
    for selected_prods in test_queries:
        print(f"\n--- Testing for selected products: {selected_prods} ---")
        matched = []
        for p in selected_prods:
            words = [w.lower() for w in re.split(r'[\s&,]+', p) if len(w) > 2 and w.lower() not in ['and', 'for', 'the']]
            for rfq in rfqs:
                comm = rfq['commodity'].lower()
                if any(w in comm for w in words):
                    if rfq not in matched:
                        matched.append(rfq)
        print(f"Found {len(matched)} matching RFQs! Sample 3:")
        for m in matched[:3]:
            print(f" - {m['flag']} {m['country']}: {m['commodity']} ({m['quantity']}, {m['target_price']})")
