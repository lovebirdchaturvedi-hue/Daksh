import re
import subprocess
import codecs

with codecs.open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

scripts = re.findall(r'<script.*?>\s*(.*?)\s*</script>', html, re.DOTALL | re.IGNORECASE)

with open('scratch/syntax_report.txt', 'w', encoding='utf-8') as out:
    out.write(f"Found {len(scripts)} script blocks in index.html\n")
    for i, s in enumerate(scripts):
        if not s.strip():
            continue
        test_file = f'scratch/test_idx_{i}.js'
        with codecs.open(test_file, 'w', encoding='utf-8') as tf:
            tf.write(s)
        
        # Check if it has import/export (ES module)
        is_module = 'import ' in s or 'export ' in s
        cmd = ['node', '--input-type=module', '-c', test_file] if is_module else ['node', '-c', test_file]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            out.write(f"Script #{i} Error:\n{res.stderr}\nSnippet: {s[:120]}\n\n")
        else:
            out.write(f"Script #{i} OK\n")

print("Wrote syntax report to scratch/syntax_report.txt")
