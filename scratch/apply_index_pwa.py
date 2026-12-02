import re

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. PWA meta tags in head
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

# 2. Add mobile styles for top-bar, header gateways, and pricing grid
extra_mobile_css = """
<style>
/* ============================================================ */
/* APD B2B INSTITUTIONAL MOBILE APP RESPONSIVE POLISH          */
/* ============================================================ */
@media (max-width: 900px) {
    .header-gateways {
        display: none !important;
    }
    .header-mobile-quick-actions {
        display: flex !important;
        align-items: center;
        gap: 8px;
    }
}

@media (max-width: 768px) {
    html, body {
        overflow-x: hidden !important;
        max-width: 100vw !important;
    }
    #top-institutional-bar {
        padding: 6px 12px !important;
        font-size: 11px !important;
        justify-content: center !important;
        text-align: center !important;
    }
    #top-institutional-bar .ticker-container,
    #top-institutional-bar > div:last-child {
        display: none !important;
    }
    .tier-pricing-grid {
        grid-template-columns: 1fr !important;
        gap: 20px !important;
        padding: 0 10px !important;
    }
}
</style>
"""

if '/* APD B2B INSTITUTIONAL MOBILE APP RESPONSIVE POLISH */' not in c:
    c = c.replace('</head>', extra_mobile_css + '\n</head>')

# 3. Add header-gateways and header-mobile-quick-actions to header
old_dual_div = '<!-- DUAL GATEWAY BUTTONS (BUYER & SUPPLIER) -->\n    <div style="display: flex; align-items: center; gap: 8px; flex-wrap: nowrap;">'
new_dual_div = """<!-- DUAL GATEWAY BUTTONS (BUYER & SUPPLIER) -->
    <div class="header-gateways" style="display: flex; align-items: center; gap: 8px; flex-wrap: nowrap;">"""

if old_dual_div in c:
    c = c.replace(old_dual_div, new_dual_div)

# Add mobile quick actions after the header-gateways closing tag
old_header_end = """        </div>
    </div>
  </header>"""

new_header_end = """        </div>
    </div>
    
    <!-- MOBILE HEADER QUICK ACTIONS -->
    <div class="header-mobile-quick-actions" style="display: none; align-items: center; gap: 8px;">
        <a href="/public-rfqs.html" style="background: rgba(239, 68, 68, 0.15); border: 1px solid rgba(239, 68, 68, 0.4); color: #fca5a5; font-size: 11px; font-weight: 800; padding: 6px 10px; border-radius: 20px; text-decoration: none; display: flex; align-items: center; gap: 4px;">
            <span style="width: 6px; height: 6px; background: #ef4444; border-radius: 50%;"></span> RFQs
        </a>
        <a href="/supplier-login.html" style="background: linear-gradient(135deg, var(--gold), #b8860b); color: #000; font-size: 11px; font-weight: 900; padding: 6px 12px; border-radius: 20px; text-decoration: none; box-shadow: 0 2px 8px rgba(212,175,55,0.4);">
            🏢 Login
        </a>
    </div>
  </header>"""

if old_header_end in c:
    c = c.replace(old_header_end, new_header_end)

# 4. Update pricing grid class
old_pricing_div = '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 30px; max-width: 1200px; margin: 0 auto 40px auto; text-align: left;">'
new_pricing_div = '<div class="tier-pricing-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr)); gap: 30px; max-width: 1200px; margin: 0 auto 40px auto; text-align: left;">'
if old_pricing_div in c:
    c = c.replace(old_pricing_div, new_pricing_div)

# 5. Add dual gateway buttons and install app button in sideDrawer
side_drawer_target = '<!-- MOBILE DRAWER TOP 4 EXECUTIVE 3D PILL BUTTONS -->'
side_drawer_addition = """<!-- MOBILE APP INSTALL & DUAL GATEWAY IN DRAWER -->
      <div style="background: rgba(15, 23, 42, 0.9); border: 1px solid rgba(212, 175, 55, 0.4); border-radius: 16px; padding: 18px; margin-bottom: 20px; text-align: left;">
          <div style="color: var(--gold); font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px;">
              ⚡ Dual Gateway Portals
          </div>
          <div style="display: flex; flex-direction: column; gap: 10px;">
              <a href="/create-rfq.html" style="background: #2563eb; color: #fff; padding: 10px 16px; border-radius: 10px; font-weight: 800; font-size: 13px; text-decoration: none; display: flex; align-items: center; justify-content: space-between;">
                  <span>🛒 Buyers: Post RFQ</span>
                  <span style="font-size: 11px; opacity: 0.8;">Free →</span>
              </a>
              <a href="/supplier-login.html" style="background: linear-gradient(135deg, var(--gold), #b8860b); color: #000; padding: 10px 16px; border-radius: 10px; font-weight: 900; font-size: 13px; text-decoration: none; display: flex; align-items: center; justify-content: space-between;">
                  <span>🏢 Supplier Portal Login</span>
                  <span style="font-size: 11px; font-weight: 800;">Sign In →</span>
              </a>
              <button class="pwa-install-trigger" style="display: none; background: rgba(255,255,255,0.06); color: #fff; border: 1px solid rgba(255,255,255,0.2); padding: 10px 16px; border-radius: 10px; font-weight: 800; font-size: 13px; cursor: pointer; align-items: center; justify-content: center; gap: 8px;">
                  📲 Install APD Trade App
              </button>
          </div>
      </div>
      
      <!-- MOBILE DRAWER TOP 4 EXECUTIVE 3D PILL BUTTONS -->"""

if side_drawer_target in c and '<!-- MOBILE APP INSTALL & DUAL GATEWAY IN DRAWER -->' not in c:
    c = c.replace(side_drawer_target, side_drawer_addition)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("index.html successfully updated with PWA & mobile layout polish!")
