import json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('scratch/check_users_temp.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

users = data.get('users', [])
print(f"Total exported users: {len(users)}")
for u in users:
    print(f"  UID: {u.get('localId')} | Email: {u.get('email')} | Created: {u.get('createdAt')}")
