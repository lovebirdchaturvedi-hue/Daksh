with open('membership.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Line 810-820:")
for i in range(809, min(len(lines), 825)):
    print(f"{i+1}: {lines[i].strip()}")

print("\nLine 1620-1640:")
for i in range(1619, min(len(lines), 1645)):
    print(f"{i+1}: {lines[i].strip()}")
