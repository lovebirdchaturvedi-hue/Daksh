import sys
import re

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

sections = re.findall(r'<section[^>]*id="([^"]*)"', c)
print("Sections with IDs:", sections)

# Search for where categories or commodities or pricing are located
pos_cat = c.find('Commodity Categories')
if pos_cat == -1:
    pos_cat = c.find('🌾 Agri & Food')
print("Position of Agri & Food / categories:", pos_cat)

pos_pricing = c.find('Institutional Membership Corridors')
print("Position of pricing:", pos_pricing)
