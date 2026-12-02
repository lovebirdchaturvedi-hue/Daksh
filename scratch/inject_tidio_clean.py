import os
import re

repo_dir = r"C:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo"

tidio_snippet = """
<!-- TIDIO LIVE CHAT (Trial - Positioned Aside on Left, No Auto-Open) -->
<style id="tidio-aside-style">
  #tidio-chat, #tidio-chat-iframe, iframe[title="Tidio Chat"], div[id^="tidio-chat"] {
    left: 20px !important;
    right: auto !important;
  }
  @media (max-width: 768px) {
    #tidio-chat, #tidio-chat-iframe, iframe[title="Tidio Chat"], div[id^="tidio-chat"] {
      left: 15px !important;
      right: auto !important;
      bottom: 80px !important;
    }
  }
</style>
<script id="tidio-quiet-mode">
  document.addEventListener("tidioChat-ready", function() {
    if (window.tidioChatApi && typeof window.tidioChatApi.close === 'function') {
      window.tidioChatApi.close();
    }
  });
</script>
<script src="//code.tidio.co/8visrbojjsul260n5eacseaogagyamer.js" async></script>
"""

count = 0
skipped = 0

for root, dirs, files in os.walk(repo_dir):
    # Only process the top-level repo directory HTML files, skip node_modules, .git, scratch, etc.
    if root != repo_dir:
        continue
    for fname in files:
        if not fname.endswith('.html'):
            continue
        # Skip backup or draft files if any
        if fname in ['header.html', 'footer.html']:
            continue
            
        fpath = os.path.join(root, fname)
        with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            
        if '</body>' not in content:
            skipped += 1
            continue
            
        # Check if 8visrbojjsul260n5eacseaogagyamer.js is already present
        if '8visrbojjsul260n5eacseaogagyamer.js' in content:
            print(f"Already present in {fname}")
            continue
            
        # Clean up any old tidio-aside-style or old tidio scripts if they exist
        content = re.sub(r'<style id="tidio-aside-style">.*?</style>\s*', '', content, flags=re.DOTALL)
        content = re.sub(r'<script id="tidio-quiet-mode">.*?</script>\s*', '', content, flags=re.DOTALL)
        content = re.sub(r'<script src="//code\.tidio\.co/.*?" async></script>\s*', '', content, flags=re.DOTALL)
        
        # Inject right before </body>
        idx = content.rfind('</body>')
        if idx != -1:
            new_content = content[:idx] + tidio_snippet + '\n' + content[idx:]
            with open(fpath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            count += 1
            print(f"Injected into {fname}")

print(f"\nCompleted: Injected into {count} files. Skipped {skipped} files.")
