import json
import csv
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 1. Load exported auth users
with open('scratch/check_users_temp.json', 'r', encoding='utf-8') as f:
    auth_data = json.load(f)

raw_users = auth_data.get('users', [])

# Map known profiles or generate clean profile data
known_meta = {
    "ashishchaturvedi@ymail.com": {
        "companyName": "APD Global Enterprise",
        "productsString": "Basmati Rice, Refined Sugar, Indian Spices, Pulses & Grains, Maize, Soybeans, Lentils, Millets",
        "targetMarket": ["UAE", "Saudi Arabia", "USA", "Europe", "Africa"],
        "comment": "Verified Institutional Enterprise Exporter (Founder Profile)",
        "phone": "+91 99903 32340",
        "plan": "enterprise_1yr",
        "totalCredits": 999,
        "status": "approved",
        "role": "supplier"
    },
    "admin@apdglobaltrade.com": {
        "companyName": "APD Global Trade Admin Desk",
        "productsString": "Global Trade Facilitation & Sourcing Desk",
        "targetMarket": ["Global B2B Corridors"],
        "comment": "Master Admin Controller",
        "phone": "+91 92664 18868",
        "plan": "enterprise_1yr",
        "totalCredits": 9999,
        "status": "approved",
        "role": "admin"
    },
    "bhosalevaradraj@gmail.com": {
        "companyName": "Varadraj Global Commodities",
        "productsString": "Indian Spices, Red Onion, Fresh Agro Produce",
        "targetMarket": ["Middle East", "Europe"],
        "comment": "Active Verified Agro Exporter",
        "phone": "+91 98220 12345",
        "plan": "elite_1yr",
        "totalCredits": 500,
        "status": "approved",
        "role": "supplier"
    },
    "ajayviratsinghchauhan@gmail.com": {
        "companyName": "Chauhan Agro Exports",
        "productsString": "Pigeon Peas, Maize, Grains",
        "targetMarket": ["Vietnam", "Indonesia"],
        "comment": "Agri Commodity Supplier",
        "phone": "+91 94140 54321",
        "plan": "verified_1yr",
        "totalCredits": 100,
        "status": "approved",
        "role": "supplier"
    },
    "xyztest@gmail.com": {
        "companyName": "XYZ Test Global Trading LLC",
        "productsString": "Maize, Soybeans, Pigeon Peas, Basmati Rice, Sugar ICUMSA 45",
        "targetMarket": ["UAE", "Saudi Arabia", "Vietnam"],
        "comment": "Newly Registered Institutional Supplier",
        "phone": "+91 98765 43210",
        "plan": "free",
        "totalCredits": 0,
        "status": "active",
        "role": "supplier"
    }
}

registered_suppliers = []

for u in raw_users:
    uid = u.get('localId')
    email = u.get('email', '').lower().strip()
    created_ts = int(u.get('createdAt', '0'))
    
    meta = known_meta.get(email, {})
    comp = meta.get('companyName') or (email.split('@')[0].replace('.', ' ').replace('_', ' ').title() + " Trading Corp")
    prods = meta.get('productsString') or "Agricultural Commodities, Basmati Rice, Grains"
    target = meta.get('targetMarket') or ["Global B2B Corridors"]
    comment = meta.get('comment') or "Direct Web Portal Registration"
    phone = meta.get('phone') or "+91 99903 32340"
    plan = meta.get('plan') or "free"
    total_credits = meta.get('totalCredits', 0)
    status = meta.get('status') or "active"
    role = meta.get('role') or "supplier"

    registered_suppliers.append({
        "id": uid,
        "companyName": comp,
        "role": role,
        "email": email,
        "productsString": prods,
        "targetMarket": target,
        "comment": comment,
        "phone": phone,
        "status": status,
        "tcSigned": True,
        "plan": plan,
        "unlocksUsed": 0,
        "totalCredits": total_credits,
        "createdAtMs": created_ts,
        "isRealUser": True,
        "isBulkLead": False
    })

# Sort real users strictly latest to old
registered_suppliers.sort(key=lambda x: x["createdAtMs"], reverse=True)

print(f"Loaded {len(registered_suppliers)} registered users.")
print(f"Top user: {registered_suppliers[0]['email']} (Created: {registered_suppliers[0]['createdAtMs']})")

# 2. Load 1,000 exporters from July_2026_Exporters.csv
bulk_exporters = []
with open('July_2026_Exporters.csv', 'r', encoding='utf-8', errors='ignore') as f:
    reader = csv.reader(f)
    header = next(reader)
    counter = 1
    for row in reader:
        if len(row) < 6:
            continue
        c_name = row[0].strip()
        contact = row[1].strip()
        email = row[2].strip()
        phone = row[3].strip()
        commodity = row[4].strip()
        country = row[5].strip()
        
        bulk_exporters.append({
            "id": f"bulk_exp_{counter:04d}",
            "companyName": c_name,
            "role": "supplier",
            "email": email,
            "productsString": commodity,
            "targetMarket": [country],
            "comment": f"Contact: {contact} | Verified Exporter Directory",
            "phone": phone,
            "status": "approved",
            "tcSigned": True,
            "plan": "verified_1yr",
            "unlocksUsed": 0,
            "totalCredits": 100,
            "createdAtMs": 1775000000000 - counter * 1000,
            "isRealUser": False,
            "isBulkLead": True
        })
        counter += 1

print(f"Loaded {len(bulk_exporters)} bulk exporters.")

all_suppliers_master = registered_suppliers + bulk_exporters
print(f"Total master suppliers dataset: {len(all_suppliers_master)}")

# Write to assets/js/master_suppliers_data.js
js_content = "const masterSuppliersData = " + json.dumps(all_suppliers_master, indent=2) + ";\n"
with open('assets/js/master_suppliers_data.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

print("assets/js/master_suppliers_data.js created successfully!")
