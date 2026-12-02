with open('index.html', 'r', encoding='utf-8', errors='ignore') as fp:
    c = fp.read()

# 1. Check founder photo
idx_founder = c.find('PHOTO UPLOAD REQUIRED')
print("Founder placeholder index:", idx_founder)

# 2. Check new exporter card
idx_exp = c.find('<!-- NEW EXPORTER LAUNCHPAD PLAN')
print("New exporter card index:", idx_exp)

# 3. Check header
idx_hdr = c.find('<header')
print("Header index:", idx_hdr)

# 4. Check confused section
idx_confused = c.find('CONFUSED?</span> Start Small')
print("Confused section index:", idx_confused)
