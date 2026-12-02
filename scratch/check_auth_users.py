import subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')

print("=== Checking Auth Users in apd-globaltrade-prod ===")
try:
    res = subprocess.check_output(['npx.cmd', 'firebase', 'auth:export', 'scratch/check_users_temp.json', '--project', 'apd-globaltrade-prod'], text=True)
    print("Export result:", res)
    import json
    with open('scratch/check_users_temp.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        users = data.get('users', [])
        print(f"Total Auth users in apd-globaltrade-prod: {len(users)}")
        for u in users:
            email = u.get('email', '')
            if 'xyz' in email.lower() or 'test' in email.lower():
                print("  FOUND USER:", email, u.get('localId'))
except Exception as e:
    print("Error checking apd-globaltrade-prod:", e)
