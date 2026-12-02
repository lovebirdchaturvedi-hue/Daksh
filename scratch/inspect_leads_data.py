import csv, json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('July_2026_Exporters.csv', 'r', encoding='utf-8', errors='ignore') as f:
    reader = csv.reader(f)
    header = next(reader)
    print("July_2026_Exporters header:", header)
    count = 0
    sample = []
    for row in reader:
        count += 1
        if count <= 3:
            sample.append(row)
    print(f"Total rows in July_2026_Exporters.csv: {count}")
    print("Sample row:", sample[0] if sample else "none")

with open('extracted_leads.json', 'r', encoding='utf-8', errors='ignore') as f:
    ext_data = json.load(f)
    print(f"Total leads in extracted_leads.json: {len(ext_data)}")
    print("Sample extracted lead:", ext_data[0] if ext_data else "none")
