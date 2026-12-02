import subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')

cmd = ['git', 'show', 'HEAD~2:admin.html']
old_admin = subprocess.check_output(cmd).decode('utf-8', errors='ignore')

print("Old admin length:", len(old_admin))
pos = old_admin.find('loadSuppliers')
print(old_admin[pos:pos+2500])
