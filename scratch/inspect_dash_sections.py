import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('<script type="module">')
end = text.find('</script>', start)
s = text[start:end]

print("=== PART 1: 2000-5000 ===")
print(s[2000:5000])

print("=== PART 2: 5000-8000 ===")
print(s[5000:8000])

print("=== PART 3: 8000-12000 ===")
print(s[8000:12000])

print("=== PART 4: 12000 to END ===")
print(s[12000:])
