with open('assets/js/live_rfqs_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

terms = ['pigeon', 'peas', 'maize', 'corn', 'soy', 'rice', 'mung', 'gram', 'lentil', 'millet', 'sorghum']
for term in terms:
    count = text.lower().count(term)
    print(f"'{term}' count in live_rfqs_data.js: {count}")
