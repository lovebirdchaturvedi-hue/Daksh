import os
import glob
import re

def main():
    repo_dir = r"C:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo"
    html_files = glob.glob(os.path.join(repo_dir, "*.html"))
    print(f"Total HTML files to inspect: {len(html_files)}")
    
    modified_files = []
    
    # 1. Regex patterns for Tawk.to
    tawk_pattern_1 = re.compile(
        r'<script\s+type=[\'"]text/javascript[\'"]>\s*'
        r'var\s+Tawk_API\s*=\s*Tawk_API\s*\|\|\s*\{\}\s*,\s*Tawk_LoadStart\s*=\s*new\s*Date\(\)\s*;\s*'
        r'\(function\(\)\s*\{[\s\S]*?tawk\.to[\s\S]*?\}\)\(\);\s*'
        r'</script>',
        re.IGNORECASE
    )
    tawk_pattern_fallback = re.compile(
        r'<script[^>]*>[\s\S]*?tawk\.to[\s\S]*?</script>',
        re.IGNORECASE
    )

    # 2. Regex patterns for Tidio
    tidio_src_pattern = re.compile(
        r'<script\s+src=[\'"](?://|https?://)code\.tidio\.co/[^\'"]+[\'"]\s*(?:async)?\s*></script>',
        re.IGNORECASE
    )
    tidio_style_aside = re.compile(
        r'<style\s+id=[\'"]tidio-aside-style[\'"]>[\s\S]*?</style>',
        re.IGNORECASE
    )
    tidio_script_quiet = re.compile(
        r'<script\s+id=[\'"]tidio-quiet-mode[\'"]>[\s\S]*?</script>',
        re.IGNORECASE
    )
    tidio_style_force_left = re.compile(
        r'<style\s+id=[\'"]tidio-force-left[\'"]>[\s\S]*?</style>',
        re.IGNORECASE
    )
    tidio_script_auto_open = re.compile(
        r'<script\s+id=[\'"]tidio-auto-open[\'"]>[\s\S]*?</script>',
        re.IGNORECASE
    )
    tidio_custom_launcher = re.compile(
        r'<div\s+class=[\'"]custom-tidio-launcher[\'"][\s\S]*?</div>\s*</div>',
        re.IGNORECASE
    )
    tidio_comment = re.compile(
        r'<!--\s*TIDIO LIVE CHAT[\s\S]*?-->',
        re.IGNORECASE
    )
    
    # 3. Other third party bot scripts
    salesbot_pattern = re.compile(
        r'<script\s+src=[\'"]/assets/js/sales-bot\.js[^\'"]*[\'"](?:\s+type=[\'"]module[\'"]|\s+defer)*></script>',
        re.IGNORECASE
    )
    aichat_pattern = re.compile(
        r'<script\s+src=[\'"]/assets/js/ai-chatbot\.js[^\'"]*[\'"](?:\s+type=[\'"]module[\'"]|\s+defer)*></script>',
        re.IGNORECASE
    )

    for filepath in html_files:
        filename = os.path.basename(filepath)
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            original_content = f.read()
            
        content = original_content
        
        # Strip Tawk.to
        if 'tawk.to' in content.lower():
            content = tawk_pattern_1.sub('', content)
            if 'tawk.to' in content.lower():
                content = tawk_pattern_fallback.sub('', content)
                
        # Strip Tidio
        if 'tidio' in content.lower():
            content = tidio_comment.sub('', content)
            content = tidio_style_aside.sub('', content)
            content = tidio_script_quiet.sub('', content)
            content = tidio_style_force_left.sub('', content)
            content = tidio_script_auto_open.sub('', content)
            content = tidio_src_pattern.sub('', content)
            content = tidio_custom_launcher.sub('', content)
            # General fallback for any remaining code.tidio.co
            content = re.sub(r'<script[^>]*code\.tidio\.co[^>]*></script>', '', content, flags=re.I)
            
        # Strip sales-bot and ai-chatbot
        if 'sales-bot.js' in content:
            content = salesbot_pattern.sub('', content)
            content = re.sub(r'<script[^>]*sales-bot\.js[^>]*></script>', '', content, flags=re.I)
            
        if 'ai-chatbot.js' in content:
            content = aichat_pattern.sub('', content)
            content = re.sub(r'<script[^>]*ai-chatbot\.js[^>]*></script>', '', content, flags=re.I)

        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            modified_files.append(filename)
            print(f"Cleaned: {filename}")
            
    print(f"\nDone! Modified {len(modified_files)} files.")

if __name__ == "__main__":
    main()
