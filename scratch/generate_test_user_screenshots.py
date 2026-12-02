import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

downloads_dir = os.path.expanduser('~/Downloads')
test_user_dir = os.path.join(downloads_dir, 'Test User')
os.makedirs(test_user_dir, exist_ok=True)

# 1. Clean out all other files from Downloads/Test User
for item in os.listdir(test_user_dir):
    item_path = os.path.join(test_user_dir, item)
    try:
        if os.path.isfile(item_path):
            os.remove(item_path)
            print(f"Deleted old file: {item}")
        elif os.path.isdir(item_path):
            shutil.rmtree(item_path)
    except Exception as e:
        print(f"Error removing {item}: {e}")

# Artifacts directory
artifact_dir = r"C:\Users\DELL\.gemini\antigravity\brain\3f8d91c6-b7b3-4303-84d4-e62f4c4dec7d"
html_source = os.path.abspath('test-supplier-showcase.html')
chrome_exe = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
html_file_url = 'file:///' + html_source.replace('\\', '/')

# Primary photo: Complete portal showing Test Supplier, 1 Unlocked Real Rice Buyer RFQ on top, and subsequent RFQs hidden/blurred
filename = 'APD_Test_Supplier_Portal_RFQ.png'
out_path = os.path.join(test_user_dir, filename)

cmd = [
    chrome_exe,
    '--headless=new',
    '--disable-gpu',
    '--no-sandbox',
    '--hide-scrollbars',
    '--window-size=1240,1650',
    f'--screenshot={out_path}',
    html_file_url
]

res = subprocess.run(cmd, capture_output=True, text=True)
if os.path.exists(out_path):
    size_kb = os.path.getsize(out_path) / 1024
    print(f"SUCCESS: Generated {filename} ({size_kb:.1f} KB)")
    
    # Copy to artifacts directory for inline display in chat
    artifact_copy = os.path.join(artifact_dir, filename)
    shutil.copy2(out_path, artifact_copy)
    print(f"Copied to artifact: {artifact_copy}")
else:
    print(f"ERROR: Failed to generate screenshot: {res.stderr}")
