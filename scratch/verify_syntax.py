import re
import subprocess
import codecs

files_to_check = ['index.html', 'membership.html']

for filename in files_to_check:
    print(f"\nChecking syntax for {filename}...")
    with codecs.open(filename, 'r', encoding='utf-8') as f:
        html = f.read()
    
    # Extract scripts
    scripts = re.findall(r'<script.*?>\s*(.*?)\s*</script>', html, re.DOTALL | re.IGNORECASE)
    print(f"Found {len(scripts)} script blocks in {filename}")
    
    has_error = False
    for i, s in enumerate(scripts):
        if not s.strip():
            continue
        test_file = f'scratch/test_{filename.replace(".", "_")}_{i}.js'
        with codecs.open(test_file, 'w', encoding='utf-8') as tf:
            tf.write(s)
        
        # Check node syntax
        res = subprocess.run(['node', '-c', test_file], capture_output=True, text=True)
        if res.returncode != 0:
            print(f"❌ Syntax Error in {filename} script #{i}:\n{res.stderr}")
            has_error = True
    
    if not has_error:
        print(f"✅ All scripts in {filename} passed node syntax validation without errors!")
