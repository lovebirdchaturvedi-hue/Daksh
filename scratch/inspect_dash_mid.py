with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('<script type="module">')
end = text.find('</script>', start)
s = text[start:end]
print('Total length:', len(s))
print(s[2500:6000])
