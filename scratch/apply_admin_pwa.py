with open('admin.html', 'r', encoding='utf-8') as f:
    c = f.read()

pwa_meta = """    <link rel="manifest" href="/manifest.json">
    <meta name="theme-color" content="#020617">
    <link rel="apple-touch-icon" href="/assets/icons/icon-192.png">
    <script src="/assets/js/mobile-pwa.js" defer></script>
</head>"""

if '<link rel="manifest"' not in c:
    c = c.replace('</head>', pwa_meta)

admin_mobile_css = """
@media (max-width: 768px) {
  header {
    flex-direction: column !important;
    gap: 12px !important;
    text-align: center !important;
    padding: 12px 15px !important;
  }
  .container {
    margin: 15px auto 85px auto !important;
    padding: 10px !important;
    border-radius: 8px !important;
    -webkit-overflow-scrolling: touch !important;
  }
  table {
    min-width: 650px !important;
  }
}
</style>"""

if '/* ADMIN MOBILE PWA */' not in c:
    c = c.replace('</style>', '/* ADMIN MOBILE PWA */\n' + admin_mobile_css, 1)

with open('admin.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("admin.html updated successfully!")
