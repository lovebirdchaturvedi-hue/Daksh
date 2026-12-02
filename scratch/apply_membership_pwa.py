import re

with open('membership.html', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. Inject PWA meta tags into head
pwa_meta = """    <link rel="manifest" href="/manifest.json">
    <meta name="theme-color" content="#020617">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
    <meta name="apple-mobile-web-app-title" content="APD Trade">
    <link rel="apple-touch-icon" href="/assets/icons/icon-192.png">
    <link rel="icon" type="image/png" sizes="192x192" href="/assets/icons/icon-192.png">
    <script src="/assets/js/mobile-pwa.js" defer></script>
</head>"""

if '<link rel="manifest"' not in c:
    c = c.replace('</head>', pwa_meta)

# 2. Add responsive grid class
old_plans_div = '<div class="plans" style="grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 30px;">'
new_plans_div = '<div class="plans membership-plans-grid" style="gap: 25px;">'
if old_plans_div in c:
    c = c.replace(old_plans_div, new_plans_div)

# 3. Add responsive styling
extra_css = """
/* MEMBERSHIP MOBILE PWA RESPONSIVENESS */
.membership-plans-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr));
}
@media (max-width: 768px) {
    .membership-plans-grid {
        grid-template-columns: 1fr !important;
        gap: 20px !important;
        padding: 0 4px !important;
    }
    .plan {
        padding: 30px 20px !important;
        border-radius: 16px !important;
    }
    .price {
        font-size: 34px !important;
    }
}
</style>"""

if '/* MEMBERSHIP MOBILE PWA RESPONSIVENESS */' not in c:
    c = c.replace('</style>', extra_css, 1)

with open('membership.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("membership.html updated successfully!")
