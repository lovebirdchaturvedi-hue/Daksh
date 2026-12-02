import os
import re

def clean_content(content):
    # 1. Tawk.to
    # Remove comments if present
    content = re.sub(r'<!--Start of Tawk\.to Script-->\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'\s*<!--End of Tawk\.to Script-->', '', content, flags=re.IGNORECASE)
    # Remove only the script containing tawk.to without crossing script tags
    content = re.sub(r'<script[^>]*>(?:(?!<\/script>)[\s\S])*?tawk\.to(?:(?!<\/script>)[\s\S])*?<\/script>\s*', '', content, flags=re.IGNORECASE)

    # 2. Tidio
    content = re.sub(r'<!--\s*TIDIO LIVE CHAT[\s\S]*?-->\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<style\s+id=[\'"]tidio-aside-style[\'"]>[\s\S]*?</style>\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<script\s+id=[\'"]tidio-quiet-mode[\'"]>[\s\S]*?</script>\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<style\s+id=[\'"]tidio-force-left[\'"]>[\s\S]*?</style>\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<script\s+id=[\'"]tidio-auto-open[\'"]>[\s\S]*?</script>\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<script[^>]*code\.tidio\.co[^>]*></script>\s*', '', content, flags=re.IGNORECASE)

    # 3. Other bots
    content = re.sub(r'<script[^>]*src=[\'"][^\'"]*sales-bot\.js[^\'"]*[\'"][^>]*></script>\s*', '', content, flags=re.IGNORECASE)
    content = re.sub(r'<script[^>]*src=[\'"][^\'"]*ai-chatbot\.js[^\'"]*[\'"][^>]*></script>\s*', '', content, flags=re.IGNORECASE)

    return content

if __name__ == '__main__':
    for fname in ['index.html', 'membership.html', 'plan.html']:
        with open(fname, 'r', encoding='utf-8', errors='ignore') as f:
            orig = f.read()
        cleaned = clean_content(orig)
        print(f"File {fname}: original length {len(orig)}, cleaned length {len(cleaned)}, diff {len(orig) - len(cleaned)}")
        # Check if tawk or tidio remains
        if 'tawk.to' in cleaned.lower():
            print(f"  WARNING: tawk.to still in {fname}")
        if 'tidio' in cleaned.lower():
            print(f"  WARNING: tidio still in {fname}")
