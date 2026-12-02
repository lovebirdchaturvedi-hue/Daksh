with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('<script type="module">')
end = text.find('</script>', start)
print('Script length:', end - start)
print(text[start:start+3000])
