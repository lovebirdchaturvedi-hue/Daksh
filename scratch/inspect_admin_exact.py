import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('admin.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's inspect line 90 to 130 (Toolbar)
lines = text.splitlines()
print("=== TOOLBAR SECTION ===")
for i in range(90, 130):
    if i < len(lines):
        print(f"{i+1}: {lines[i]}")

print("\n=== PLANMAP SECTION ===")
for i in range(295, 330):
    if i < len(lines):
        print(f"{i+1}: {lines[i]}")

print("\n=== ROW BUTTONS SECTION ===")
for i in range(340, 375):
    if i < len(lines):
        print(f"{i+1}: {lines[i]}")
