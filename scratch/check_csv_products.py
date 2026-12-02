import csv, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('Global_Agro_Importers_100k_MT.csv', 'r', encoding='utf-8', errors='ignore') as f:
    reader = csv.DictReader(f)
    products = set()
    for i, row in enumerate(reader):
        products.add(row['Product'])
        if i > 1000:
            break

print("Sample products in 100k MT CSV:")
for p in sorted(products):
    print("  ", p)
