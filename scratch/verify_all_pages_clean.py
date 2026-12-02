import os, glob, sys
sys.stdout.reconfigure(encoding='utf-8')

html_files = glob.glob('*.html')
print(f"Total HTML files to verify: {len(html_files)}")

required_legal = {
    "IEC": "ATLPC3583G",
    "GST": "08ATLPC3583G1ZL",
    "MSME": "RJ-11-0054169",
    "PHONE": "+91 99903 32340",
    "EMAIL": "sales@apdglobaltrade.com"
}

# Check membership.html specifically
with open('membership.html', 'r', encoding='utf-8') as f:
    mem_text = f.read()

print("\n--- Auditing membership.html ---")
for k, v in required_legal.items():
    present = v in mem_text
    print(f"  {k} ({v}): {'[OK] INTACT' if present else '[ERROR] MISSING'}")

# Check testimonials in membership.html
testimonials_check = ["Li Na", "Garlic & Ginger Export Manager"]
for t in testimonials_check:
    print(f"  Testimonial '{t}': {'[OK] INTACT' if t in mem_text else '[ERROR] MISSING'}")

# Check banking partners in membership.html
banking_check = ["Global Banking Partners", "Global SWIFT Account", "USD Account", "EUR Account", "GBP Account"]
for b in banking_check:
    print(f"  Banking '{b}': {'[OK] INTACT' if b in mem_text else '[ERROR] MISSING'}")

# Check 3 core plans in membership.html
plans_check = ["Verified Supplier", "Elite Corridor", "Global Enterprise"]
for p in plans_check:
    print(f"  Plan '{p}': {'[OK] INTACT' if p in mem_text else '[ERROR] MISSING'}")

# Check admin.html
with open('admin.html', 'r', encoding='utf-8') as f:
    admin_text = f.read()

print("\n--- Auditing admin.html ---")
print(f"  Nexus removed: {'[OK] YES' if 'nexus' not in admin_text.lower() else '[ERROR] STILL PRESENT'}")
print(f"  Buyer plan removed: {'[OK] YES' if 'buyer_1yr' not in admin_text.lower() else '[ERROR] STILL PRESENT'}")
print(f"  Global Enterprise ($2,499 / 1 Yr): {'[OK] INTACT' if 'enterprise_1yr' in admin_text else '[ERROR] MISSING'}")
print(f"  Elite Corridor ($999 / 1 Yr): {'[OK] INTACT' if 'elite_1yr' in admin_text else '[ERROR] MISSING'}")
print(f"  Verified Supplier ($299 / 1 Yr): {'[OK] INTACT' if 'verified_1yr' in admin_text else '[ERROR] MISSING'}")
print(f"  Quick Assign Toolbar present: {'[OK] INTACT' if 'quickAssignPlanToEmail' in admin_text else '[ERROR] MISSING'}")
print(f"  Zero-hang withTimeout present: {'[OK] INTACT' if 'withTimeout' in admin_text else '[ERROR] MISSING'}")

# Check supplier-dashboard.html
with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    dash_text = f.read()

print("\n--- Auditing supplier-dashboard.html ---")
print(f"  Nexus removed: {'[OK] YES' if 'nexus' not in dash_text.lower() else '[ERROR] STILL PRESENT'}")
print(f"  Zero-hang withTimeout present: {'[OK] INTACT' if 'withTimeout' in dash_text else '[ERROR] MISSING'}")
print(f"  ashishchaturvedi configured to enterprise_1yr: {'[OK] INTACT' if 'enterprise_1yr' in dash_text and 'ashishchaturvedi@ymail.com' in dash_text else '[ERROR] MISSING'}")

# Check supplier-rfqs.html
with open('supplier-rfqs.html', 'r', encoding='utf-8') as f:
    rfqs_text = f.read()

print("\n--- Auditing supplier-rfqs.html ---")
print(f"  Nexus removed from PAID_PLANS: {'[OK] YES' if 'nexus' not in rfqs_text else '[ERROR] STILL PRESENT'}")
print(f"  Top real buyer (Al Bait Al Mubarak) present: {'[OK] INTACT' if 'Al Bait Al Mubarak' in rfqs_text else '[ERROR] MISSING'}")
print(f"  Zero-hang synchronous render present: {'[OK] INTACT' if 'renderRfqsList(activeRfqs' in rfqs_text else '[ERROR] MISSING'}")
