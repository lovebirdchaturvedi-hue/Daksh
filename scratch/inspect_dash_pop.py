import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('<script type="module">')
end = text.find('</script>', start)
s = text[start:end]

print(s[4000:7500])
