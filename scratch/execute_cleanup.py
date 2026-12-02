import os
import glob
import re

def clean_file(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    orig_content = content

    # 1. Tawk.to
    content = re.sub(r'<!--Start of Tawk\.to Script-->\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'\s*<!--End of Tawk\.to Script-->', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<script[^>]*>(?:(?!<\/script>)[\s\S])*?tawk\.to(?:(?!<\/script>)[\s\S])*?<\/script>\s*', '', content, flags=re.IGNORECASE)

    # 2. Tidio
    content = re.sub(r'<!--\s*TIDIO LIVE CHAT[\s\S]*?-->\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<style\s+id=[\'"]tidio-aside-style[\'"]>[\s\S]*?</style>\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<script\s+id=[\'"]tidio-quiet-mode[\'"]>[\s\S]*?</script>\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<style\s+id=[\'"]tidio-force-left[\'"]>[\s\S]*?</style>\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<script\s+id=[\'"]tidio-auto-open[\'"]>[\s\S]*?</script>\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<script[^>]*code\.tidio\.co[^>]*></script>\s*', '', content, flags=re.IGNORECASE)

    # 3. Third party bot scripts
    content = re.sub(r'<script[^>]*src=[\'"][^\'"]*sales-bot\.js[^\'"]*[\'"][^>]*></script>\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<script[^>]*src=[\'"][^\'"]*ai-chatbot\.js[^\'"]*[\'"][^>]*></script>\s*', '', content, flags=re.IGNORECASE)

    # 4. Remove waHub if present
    if 'id="waHub"' in content:
        content = re.sub(r'<!-- GLOBAL HELPLINE HUB[\s\S]*?<div id="waHub"[\s\S]*?</div>\s*</div>', '', content, flags=re.IGNORECASE)
        content = re.sub(r'<div class="float-wa" onclick="toggleWaHub\(\)">[\s\S]*?</div>', '', content, flags=re.IGNORECASE)
        content = re.sub(r'\.wa-hub\s*\{[\s\S]*?\.wa-hub-item\s*\{[^}]*\}\s*\}', '', content, flags=re.IGNORECASE)
        content = re.sub(r'function toggleWaHub\(\)\s*\{[\s\S]*?hub\.classList\.toggle\([\'"]active[\'"]\);\s*\}', '', content, flags=re.IGNORECASE)

    if content != orig_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def main():
    repo_dir = r"C:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo"
    html_files = glob.glob(os.path.join(repo_dir, "*.html"))
    modified = []
    for fp in html_files:
        fn = os.path.basename(fp)
        if clean_file(fp):
            modified.append(fn)
            print(f"Cleaned {fn}")
    print(f"\nTotal files cleaned: {len(modified)}")

if __name__ == '__main__':
    main()
