import re

with open('public-rfqs.html', 'r', encoding='utf-8') as f:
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

c = c.replace('</head>', pwa_meta)

# 2. Inject mobile responsive styles into style block
mobile_css = """
/* ============================================================ */
/* ULTRA-PREMIUM MOBILE OPTIMIZATIONS (APP EXPERIENCE)         */
/* ============================================================ */
.header-mobile-btns {
    display: none;
}

@media (max-width: 768px) {
    header {
        padding: 10px 4% !important;
    }
    .nav-links {
        display: none !important;
    }
    .header-mobile-btns {
        display: flex !important;
        align-items: center;
        gap: 8px;
    }
    .top-bar {
        font-size: 11px !important;
        padding: 6px 4% !important;
        justify-content: center !important;
        text-align: center !important;
    }
    .top-bar > div:last-child {
        display: none !important;
    }
    .hero-section {
        padding: 25px 4% 20px 4% !important;
    }
    .hero-title {
        font-size: 1.75rem !important;
        line-height: 1.25 !important;
    }
    .hero-desc {
        font-size: 13.5px !important;
        line-height: 1.5 !important;
        margin-bottom: 18px !important;
    }
    .fomo-stats-bar {
        padding: 10px 14px !important;
        gap: 10px !important;
        font-size: 11px !important;
        border-radius: 14px !important;
        margin-bottom: 20px !important;
    }
    /* Smooth swipeable horizontal category pills */
    .filter-tabs {
        display: flex !important;
        flex-wrap: nowrap !important;
        overflow-x: auto !important;
        -webkit-overflow-scrolling: touch !important;
        justify-content: flex-start !important;
        padding: 4px 5px 12px 5px !important;
        margin-bottom: 20px !important;
        gap: 6px !important;
        scrollbar-width: none;
    }
    .filter-tabs::-webkit-scrollbar {
        display: none;
    }
    .tab-btn {
        flex-shrink: 0 !important;
        padding: 7px 14px !important;
        font-size: 12px !important;
        border-radius: 20px !important;
    }
    .container {
        padding: 0 10px 90px 10px !important;
    }
    .rfq-card {
        padding: 18px 14px !important;
        border-radius: 16px !important;
        margin-bottom: 18px !important;
    }
    .rfq-title {
        font-size: 18px !important;
        line-height: 1.3 !important;
    }
    .fomo-urgency-strip {
        padding: 7px 10px !important;
        font-size: 11px !important;
    }
    .specs-grid {
        grid-template-columns: repeat(2, 1fr) !important;
        gap: 10px !important;
        padding: 12px !important;
    }
    .spec-item {
        font-size: 12px !important;
    }
    .gated-paywall {
        padding: 16px 14px !important;
        flex-direction: column !important;
        align-items: stretch !important;
        gap: 14px !important;
    }
    .buyer-masked-info {
        min-width: 0 !important;
        width: 100% !important;
    }
    .paywall-actions {
        width: 100% !important;
        flex-direction: column !important;
    }
    .btn-unlock-gold, .btn-login-unlock {
        width: 100% !important;
        text-align: center !important;
        box-sizing: border-box !important;
        padding: 12px 16px !important;
        font-size: 13px !important;
    }
    #liveMatchToast {
        bottom: 76px !important;
        left: 10px !important;
        right: 10px !important;
        max-width: calc(100% - 20px) !important;
        padding: 12px 14px !important;
        font-size: 12px !important;
    }
}
</style>"""

c = c.replace('</style>', mobile_css)

# 3. Inject header-mobile-btns into header
mobile_header_btns = """    <div class="nav-links">
        <a href="/">Home</a>
        <a href="/public-rfqs.html" style="color:var(--gold);">Live Orders</a>
        <a href="/membership.html">Plans & Pricing</a>
        <a href="/supplier-login.html">Supplier Login</a>
        <a href="/create-rfq.html" class="btn-post-rfq">+ Post RFQ</a>
    </div>
    <div class="header-mobile-btns">
        <a href="/supplier-login.html" style="color:var(--gold); font-size:12px; font-weight:700; text-decoration:none; border:1px solid rgba(212,175,55,0.4); padding:6px 12px; border-radius:20px;">🏢 Login</a>
        <a href="/create-rfq.html" style="background:#2563eb; color:#fff; font-size:12px; font-weight:800; text-decoration:none; padding:6px 14px; border-radius:20px;">+ Post RFQ</a>
    </div>"""

c = c.replace("""    <div class="nav-links">
        <a href="/">Home</a>
        <a href="/public-rfqs.html" style="color:var(--gold);">Live Orders</a>
        <a href="/membership.html">Plans & Pricing</a>
        <a href="/supplier-login.html">Supplier Login</a>
        <a href="/create-rfq.html" class="btn-post-rfq">+ Post RFQ</a>
    </div>""", mobile_header_btns)

with open('public-rfqs.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("public-rfqs.html successfully updated with PWA & mobile optimizations!")
