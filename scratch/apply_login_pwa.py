import re

pwa_meta = """    <link rel="manifest" href="/manifest.json">
    <meta name="theme-color" content="#020617">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
    <meta name="apple-mobile-web-app-title" content="APD Trade">
    <link rel="apple-touch-icon" href="/assets/icons/icon-192.png">
    <link rel="icon" type="image/png" sizes="192x192" href="/assets/icons/icon-192.png">
    <script src="/assets/js/mobile-pwa.js" defer></script>
</head>"""

old_responsive = """/* RESPONSIVE */
@media (max-width: 960px) {
    .split-container {
        flex-direction: column;
    }
    .left-pane {
        padding: 40px 6%;
    }
    .right-pane {
        padding: 40px 6%;
    }
}"""

new_responsive = """/* RESPONSIVE & MOBILE PWA APP POLISH */
@media (max-width: 960px) {
    .split-container {
        flex-direction: column-reverse !important;
    }
    .left-pane {
        padding: 30px 5% !important;
        border-right: none !important;
        border-top: 1px solid rgba(255,255,255,0.08) !important;
    }
    .left-title {
        font-size: 1.6rem !important;
        line-height: 1.3 !important;
    }
    .right-pane {
        padding: 25px 4% 40px 4% !important;
        width: 100% !important;
        box-sizing: border-box !important;
    }
    .auth-card {
        padding: 24px 18px !important;
        border-radius: 16px !important;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5) !important;
    }
    .auth-title {
        font-size: 22px !important;
    }
    .role-toggle {
        margin-bottom: 20px !important;
    }
    .role-btn {
        padding: 10px !important;
        font-size: 13px !important;
    }
    .portal-topbar {
        padding: 8px 12px !important;
        font-size: 11px !important;
        justify-content: center !important;
        text-align: center !important;
    }
    .portal-topbar > div:last-child {
        display: none !important;
    }
}"""

for filename in ['supplier-login.html', 'login.html']:
    with open(filename, 'r', encoding='utf-8') as f:
        c = f.read()

    if '</head>' in c and '<link rel="manifest"' not in c:
        c = c.replace('</head>', pwa_meta)

    if old_responsive in c:
        c = c.replace(old_responsive, new_responsive)

    # Add pwa install trigger to topbar
    old_topbar_link = '<a href="/">← Return to APD Global Trade Homepage</a>'
    new_topbar_link = '<a href="/">← Return to APD Global Trade Homepage</a> <button class="pwa-install-trigger" style="display:none; background:rgba(212,175,55,0.18); border:1px solid var(--gold); color:var(--gold); font-size:11px; font-weight:800; padding:2px 10px; border-radius:20px; cursor:pointer; margin-left:10px;">📲 Install App</button>'
    if old_topbar_link in c and 'pwa-install-trigger' not in c:
        c = c.replace(old_topbar_link, new_topbar_link)

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(c)

    print(f"Updated {filename} successfully!")
