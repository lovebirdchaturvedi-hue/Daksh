import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos_head = c.find('</head>')
print("Chars before </head>:")
print(c[pos_head-500:pos_head])
