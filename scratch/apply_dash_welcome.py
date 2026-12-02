import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

dash_path = r'c:\Users\DELL\.gemini\antigravity\playground\vacant-ride\daksh_repo\supplier-dashboard.html'
with open(dash_path, 'r', encoding='utf-8') as f:
  text = f.read()

# 1. Update <head>
if 'Playfair+Display' not in text:
  text = text.replace(
      '<link'
      ' href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Outfit:wght@600;700;800;900&display=swap"'
      ' rel="stylesheet">',
      '<link'
      ' href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Outfit:wght@600;700;800;900&family=Playfair+Display:ital,wght@0,600;0,700;0,800;0,900;1,600;1,700&display=swap"'
      ' rel="stylesheet">\n<script'
      ' src="/assets/js/master_suppliers_data.js"></script>',
  )

# 2. Add custom CSS before </style>
custom_css = '''
/* EXECUTIVE WELCOME & WORLDWIDE EXPANSION STYLING */
.executive-welcome-card {
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.executive-welcome-card:hover {
  box-shadow: 0 20px 45px rgba(2, 6, 23, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.15) !important;
}
.gold-glow-btn {
  background: linear-gradient(135deg, #facc15 0%, #d4af37 50%, #b8860b 100%);
  color: #000 !important;
  font-weight: 900;
  box-shadow: 0 4px 18px rgba(212, 175, 55, 0.45);
  transition: all 0.2s ease;
}
.gold-glow-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(212, 175, 55, 0.65) !important;
}
@media (max-width: 768px) {
  .executive-welcome-card {
    padding: 18px 16px !important;
    margin: 15px auto 14px !important;
  }
  .executive-welcome-card h1 {
    font-size: 20px !important;
  }
  .vip-modal-box {
    padding: 22px 18px !important;
  }
}
</style>'''

text = text.replace('</style>', custom_css, 1)

# 3. Replace the plain <div class="card"> ... </div> with executive welcome card and VIP modal
card_start = text.find('<div class="card">')
card_end = text.find('<!-- AUTOMATCH DASHBOARD')

executive_card_html = '''<!-- ============================================================ -->
<!-- TOP-NOTCH EXECUTIVE WELCOME & WORLDWIDE EXPANSION CARD -->
<!-- ============================================================ -->
<div class="card executive-welcome-card" style="max-width: 960px; margin: 25px auto 16px; background: linear-gradient(135deg, #071427 0%, #0d1b2e 50%, #15253d 100%); border: 1.5px solid #d4af37; border-radius: 16px; padding: 26px 30px; box-shadow: 0 15px 35px rgba(2, 6, 23, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.1); color: #fff; position: relative; overflow: hidden; box-sizing: border-box;">
  
  <!-- Ambient background watermark glow -->
  <div style="position: absolute; top: -60px; right: -60px; width: 220px; height: 220px; background: radial-gradient(circle, rgba(212,175,55,0.18) 0%, rgba(212,175,55,0) 70%); pointer-events: none; border-radius: 50%;"></div>

  <!-- Top Credibility & Statutory Compliance Strip -->
  <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 16px; border-bottom: 1px solid rgba(212, 175, 55, 0.25); padding-bottom: 14px;">
    <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;">
      <span style="background: rgba(212, 175, 55, 0.15); border: 1px solid rgba(212, 175, 55, 0.4); color: #facc15; padding: 4px 12px; border-radius: 20px; font-size: 11px; font-weight: 800; letter-spacing: 0.5px; text-transform: uppercase; display: inline-flex; align-items: center; gap: 6px;">
        <span>🏛️</span> GOVT. COMPLIANT B2B TRADE HUB · IEC: ATLPC3583G · GST: 08ATLPC3583G1ZL
      </span>
      <span style="background: rgba(34, 197, 94, 0.15); border: 1px solid rgba(34, 197, 94, 0.35); color: #4ade80; padding: 4px 10px; border-radius: 20px; font-size: 11px; font-weight: 700; display: inline-flex; align-items: center; gap: 5px;">
        <span style="width: 6px; height: 6px; background: #22c55e; border-radius: 50%; box-shadow: 0 0 6px #22c55e;"></span> LIVE GLOBAL TRADE DESK ACTIVE
      </span>
    </div>
    <div style="color: #94a3b8; font-size: 11px; font-weight: 600;">
      MSME: RJ-11-0054169 · SAN: 8004730707000001
    </div>
  </div>

  <!-- Main Executive Greeting & Expansion Proposition -->
  <div style="margin-bottom: 20px;">
    <h1 style="color: #fff; font-size: 25px; font-weight: 900; margin: 0 0 8px 0; letter-spacing: -0.2px; font-family: 'Playfair Display', Georgia, serif; line-height: 1.3;">
      Welcome to APD Global Trade Hub, <span id="welcome" style="color: #facc15;">Partner</span> 🌟
    </h1>
    <p style="color: #cbd5e1; font-size: 14.5px; line-height: 1.6; margin: 0; max-width: 820px;">
      Expand your agricultural & commodity exports across <strong style="color: #fff;">45+ premier international corridors</strong> — including the <strong>UAE (Dubai/Jebel Ali)</strong>, <strong>Saudi Arabia (Jeddah/Dammam)</strong>, <strong>Europe (Rotterdam)</strong>, <strong>USA</strong>, and <strong>Southeast Asia</strong>. Connect directly with vetted institutional buyers backed by verified Letters of Intent (LOI) and <strong>0% platform brokerage</strong>.
    </p>
  </div>

  <!-- Exporter Profile Stats & Current Tier Grid -->
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(212, 175, 55, 0.2); border-radius: 12px; padding: 14px 18px; margin-bottom: 20px;">
    <div>
      <span style="color: #94a3b8; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; display: block; margin-bottom: 3px;">Account Status</span>
      <span id="status" style="background:#dcfce7; color:#16a34a; font-weight:800; padding:3px 10px; border-radius:12px; font-size:11px; display: inline-block;">CHECKING…</span>
    </div>
    <div>
      <span style="color: #94a3b8; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; display: block; margin-bottom: 3px;">Membership Tier</span>
      <span id="plan" style="color:#facc15; font-weight:800; font-size:12.5px; display: block;">Checking…</span>
    </div>
    <div>
      <span style="color: #94a3b8; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; display: block; margin-bottom: 3px;">Active Quotations</span>
      <span style="color: #fff; font-weight: 700; font-size: 12.5px;">
        <b id="totalBids" style="color: #38bdf8; font-size: 14px;">0</b> Submitted
        <a href="/supplier-bids.html" style="font-size: 10.5px; margin-left: 8px; background: #d4af37; color: #000; padding: 2px 7px; border-radius: 4px; text-decoration: none; font-weight: 800;">View My Bids</a>
      </span>
    </div>
    <div>
      <span style="color: #94a3b8; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; display: block; margin-bottom: 3px;">Your Core Commodities</span>
      <span id="profileCommoditySummary" style="color: #e2e8f0; font-size: 12px; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; display: block;" title="Selected Commodities">Sugar, Rice, Maize, Spices...</span>
    </div>
  </div>

  <!-- HIGH-CONFIDENCE UPGRADE CALLOUT STRIP -->
  <div style="background: linear-gradient(135deg, rgba(212, 175, 55, 0.12), rgba(15, 23, 42, 0.8)); border: 1.5px solid #d4af37; border-radius: 12px; padding: 18px 22px; display: flex; justify-content: space-between; align-items: center; gap: 18px; flex-wrap: wrap;">
    <div style="flex: 1; min-width: 280px;">
      <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 5px;">
        <span style="font-size: 18px;">👑</span>
        <h3 style="color: #facc15; font-size: 15.5px; font-weight: 800; margin: 0;">Expand Your Business Worldwide — Upgrade to an Institutional Plan</h3>
      </div>
      <p style="color: #cbd5e1; font-size: 13px; line-height: 1.5; margin: 0;">
        Unlock direct unmasked buyer WhatsApp & phone contacts, full corporate purchasing dossiers, and submit competitive export quotes directly to vetted global importers with zero brokerage cuts.
      </p>
      <div style="display: flex; gap: 14px; margin-top: 8px; font-size: 11.5px; color: #94a3b8; flex-wrap: wrap;">
        <span>✓ 1,500+ Verified Buyer RFQs</span>
        <span>✓ Direct Importer Dossiers</span>
        <span>✓ 0% Platform Commission</span>
        <span>✓ Dedicated Trade Desk</span>
      </div>
    </div>
    <div>
      <a href="/membership.html" class="gold-glow-btn" style="padding: 13px 22px; border-radius: 8px; text-decoration: none; font-size: 13.5px; display: inline-flex; align-items: center; gap: 8px; white-space: nowrap;">
        <span>⭐</span> Upgrade Plan & Expand Globally →
      </a>
      <div style="text-align: center; color: #94a3b8; font-size: 11px; margin-top: 5px;">Starting from $299/Yr · 100% Direct Margins</div>
    </div>
  </div>

</div>

<!-- VIP ONBOARDING WELCOME MODAL (APPEARS UPON SIGNUP) -->
<div id="vipWelcomeModal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(2, 6, 23, 0.85); backdrop-filter: blur(10px); z-index: 999999; justify-content: center; align-items: center; padding: 15px; box-sizing: border-box; overflow-y: auto;">
  <div class="vip-modal-box" style="background: linear-gradient(145deg, #071427 0%, #0d1b2e 50%, #15253d 100%); border: 2px solid #d4af37; border-radius: 20px; max-width: 650px; width: 100%; padding: 32px 36px; box-shadow: 0 25px 60px rgba(0,0,0,0.8), 0 0 40px rgba(212,175,55,0.25); position: relative; color: #fff; box-sizing: border-box;">
    
    <!-- Close button -->
    <button onclick="closeVipWelcomeModal()" style="position: absolute; top: 16px; right: 18px; background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2); color: #cbd5e1; font-size: 18px; width: 34px; height: 34px; border-radius: 50%; cursor: pointer; display: flex; align-items: center; justify-content: center; transition: 0.2s;" onmouseover="this.style.background='rgba(239,68,68,0.8)'; this.style.color='#fff';" onmouseout="this.style.background='rgba(255,255,255,0.1)'; this.style.color='#cbd5e1';">✕</button>

    <!-- Header Icon -->
    <div style="width: 56px; height: 56px; background: linear-gradient(135deg, rgba(212,175,55,0.25), rgba(250,204,21,0.1)); border: 2px solid #d4af37; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 26px; margin: 0 auto 14px auto; box-shadow: 0 0 20px rgba(212,175,55,0.35);">👑</div>

    <!-- Title & Tag -->
    <div style="text-align: center;">
      <span style="background: rgba(212, 175, 55, 0.15); border: 1px solid rgba(212, 175, 55, 0.4); color: #facc15; font-size: 11px; font-weight: 800; padding: 3px 12px; border-radius: 20px; text-transform: uppercase; letter-spacing: 1px;">Official Exporter Onboarding</span>
      <h2 style="color: #fff; font-family: 'Playfair Display', Georgia, serif; font-size: 23px; font-weight: 900; margin: 12px 0 6px 0;">
        Welcome to APD Global Trade Hub, <span id="modalCompanyName" style="color: #facc15;">Partner</span>!
      </h2>
      <p style="color: #cbd5e1; font-size: 13.5px; line-height: 1.5; margin: 0 0 20px 0;">
        Your supplier profile is live! You now have direct visibility into verified buyer requirements across <strong>45+ international corridors</strong> below.
      </p>
    </div>

    <!-- 4 Confidence Pillars -->
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 10px; margin-bottom: 22px;">
      <div style="background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(212,175,55,0.25); border-radius: 10px; padding: 12px 14px;">
        <div style="color: #facc15; font-weight: 800; font-size: 13px; margin-bottom: 3px;">🌍 Expand Worldwide</div>
        <div style="color: #94a3b8; font-size: 11.5px; line-height: 1.4;">Direct access to institutional foodstuff & commodity importers across UAE, Saudi Arabia, USA, and Europe.</div>
      </div>
      <div style="background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(212,175,55,0.25); border-radius: 10px; padding: 12px 14px;">
        <div style="color: #facc15; font-weight: 800; font-size: 13px; margin-bottom: 3px;">📞 Direct Buyer Phone & WhatsApp</div>
        <div style="color: #94a3b8; font-size: 11.5px; line-height: 1.4;">Unmask direct purchasing contacts without middleman delays or broker commission cuts.</div>
      </div>
      <div style="background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(212,175,55,0.25); border-radius: 10px; padding: 12px 14px;">
        <div style="color: #facc15; font-weight: 800; font-size: 13px; margin-bottom: 3px;">💰 0% Brokerage · Keep 100% Margin</div>
        <div style="color: #94a3b8; font-size: 11.5px; line-height: 1.4;">All contracts are directly between you and the verified buyer on standard CIF, FOB, or LC terms.</div>
      </div>
      <div style="background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(212,175,55,0.25); border-radius: 10px; padding: 12px 14px;">
        <div style="color: #facc15; font-weight: 800; font-size: 13px; margin-bottom: 3px;">🏛️ Govt. Statutory Guarantee</div>
        <div style="color: #94a3b8; font-size: 11.5px; line-height: 1.4;">Fully compliant with IEC: ATLPC3583G, GST: 08ATLPC3583G1ZL, MSME: RJ-11-0054169.</div>
      </div>
    </div>

    <!-- CTA Buttons -->
    <div style="display: flex; flex-direction: column; gap: 10px;">
      <a href="/membership.html" class="gold-glow-btn" style="font-size: 14px; padding: 13px 20px; border-radius: 8px; text-decoration: none; text-align: center; display: flex; align-items: center; justify-content: center; gap: 8px; text-transform: uppercase; letter-spacing: 0.5px;">
        <span>⭐</span> Upgrade Plan to Expand Worldwide (1-Year Plans) →
      </a>
      <button onclick="closeVipWelcomeModal()" style="background: transparent; color: #94a3b8; border: 1px solid rgba(148, 163, 184, 0.3); padding: 9px 16px; border-radius: 8px; font-weight: 600; font-size: 12px; cursor: pointer; transition: 0.2s;" onmouseover="this.style.color='#fff'; this.style.borderColor='#94a3b8';" onmouseout="this.style.color='#94a3b8'; this.style.borderColor='rgba(148,163,184,0.3)';">
        Browse Matched RFQs Below ↓
      </button>
    </div>

  </div>
</div>
'''

text = text[:card_start] + executive_card_html + text[card_end:]

# 4. In script, add the resilient matching, modal handling, and company injection
old_script_start = text.find('onAuthStateChanged(auth, async (user) => {')
old_script_block = '''  currentUid = user.uid;

  // Account ID badge
  const existingSync = document.getElementById("syncInfoBadge");
  if (!existingSync) {
    const syncInfo = document.createElement("p");
    syncInfo.id = "syncInfoBadge";
    syncInfo.style.fontSize = "11px";
    syncInfo.style.color = "#64748b";
    syncInfo.style.marginTop = "15px";
    syncInfo.innerHTML = `Account ID: <b style="color:#071427">${user.uid}</b>`;
    document.querySelector(".card").appendChild(syncInfo);
  }

  document.getElementById("welcome").innerText = "Welcome, Supplier";

  const userEmail = (user.email || "").toLowerCase().trim();
  let s = {
    companyName: (userEmail === "ashishchaturvedi@ymail.com") ? "APD Global Enterprise" : "Supplier",
    email: userEmail,
    plan: (userEmail === "ashishchaturvedi@ymail.com") ? "enterprise_1yr" : "free",
    status: "approved",
    totalCredits: (userEmail === "ashishchaturvedi@ymail.com") ? 999 : 0,
    allProducts: ["Basmati Rice", "Refined Sugar", "Indian Spices", "Pulses & Grains", "Edible Oil", "FMCG Goods"],
    product: "Basmati Rice, Refined Sugar, Indian Spices, Pulses & Grains, Edible Oil, FMCG Goods"
  };

  try {
    const snap = await withTimeout(getDoc(doc(db, "suppliers", user.uid)), 1500);
    if (snap.exists()) {
      s = { ...s, ...snap.data() };
    }
  } catch (err) {
    console.warn("Supplier profile fetch note:", err.message);
  }'''

new_script_block = '''  currentUid = user.uid;

  const userEmail = (user.email || "").toLowerCase().trim();
  let s = {
    companyName: (userEmail === "ashishchaturvedi@ymail.com") ? "APD Global Enterprise" : "Verified Exporter",
    email: userEmail,
    plan: (userEmail === "ashishchaturvedi@ymail.com") ? "enterprise_1yr" : "free",
    status: "approved",
    totalCredits: (userEmail === "ashishchaturvedi@ymail.com") ? 999 : 0,
    allProducts: ["Sugar ICUMSA 45", "Basmati Rice", "Maize", "Soybeans", "Pigeon Peas", "Indian Spices", "Edible Oil", "Wheat", "Chickpeas"],
    product: "Sugar ICUMSA 45, Basmati Rice, Maize, Soybeans, Pigeon Peas, Indian Spices, Edible Oil, Wheat, Chickpeas"
  };

  // 1. Resilient matching from masterSuppliersData
  if (typeof masterSuppliersData !== 'undefined' && Array.isArray(masterSuppliersData)) {
    const matched = masterSuppliersData.find(m => (m.id && m.id === user.uid) || ((m.email || '').toLowerCase() === userEmail));
    if (matched) s = { ...s, ...matched };
  }

  // 2. Resilient matching from apd_recent_signups in localStorage
  try {
    const recent = JSON.parse(localStorage.getItem('apd_recent_signups') || '[]');
    const localMatch = recent.find(r => (r.id && r.id === user.uid) || ((r.email || '').toLowerCase() === userEmail));
    if (localMatch) s = { ...s, ...localMatch };
  } catch(e){}

  // 3. Match from Firestore
  try {
    const snap = await withTimeout(getDoc(doc(db, "suppliers", user.uid)), 1500);
    if (snap.exists()) {
      s = { ...s, ...snap.data() };
    }
  } catch (err) {
    console.warn("Supplier profile fetch note:", err.message);
  }'''

text = text.replace(old_script_block, new_script_block, 1)

# In line updating company name and commodities
old_welcome_line = (
    'document.getElementById("welcome").innerText = "Welcome, " +'
    ' (s.companyName || "Supplier");'
)
new_welcome_line = '''  const companyName = s.companyName || (userEmail.split('@')[0].toUpperCase() + " TRADING CORP");
  const welcomeEl = document.getElementById("welcome");
  if (welcomeEl) welcomeEl.innerText = companyName;

  // Update profile commodity summary
  const prodSummary = document.getElementById("profileCommoditySummary");
  if (prodSummary) {
    const prods = (s.allProducts && s.allProducts.length > 0) ? s.allProducts.join(", ") : (s.productsString || s.product || "Sugar, Rice, Maize, Spices");
    prodSummary.innerText = prods;
    prodSummary.title = prods;
  }

  // Trigger VIP Welcome Modal if newly signed up or first visit
  checkAndShowVipWelcomeModal(companyName);'''

text = text.replace(old_welcome_line, new_welcome_line, 1)

# Add helper functions for VIP modal before closing script tag
modal_helpers = '''
// VIP Welcome Modal Handlers
window.closeVipWelcomeModal = function() {
  const modal = document.getElementById('vipWelcomeModal');
  if (modal) modal.style.display = 'none';
  sessionStorage.setItem('apd_vip_modal_dismissed', 'true');
  const rfqSec = document.getElementById('automatchSection');
  if (rfqSec) rfqSec.scrollIntoView({ behavior: 'smooth' });
};

function checkAndShowVipWelcomeModal(companyName) {
  const urlParams = new URLSearchParams(window.location.search);
  const isNewSignup = urlParams.get('signup') === 'success' || urlParams.get('welcome') === '1';
  const alreadySeen = sessionStorage.getItem('apd_vip_modal_dismissed');

  if (isNewSignup || (!alreadySeen && (!currentSupplier || currentSupplier.plan === 'free'))) {
    const modal = document.getElementById('vipWelcomeModal');
    const modalComp = document.getElementById('modalCompanyName');
    if (modalComp && companyName) modalComp.innerText = companyName;
    if (modal) {
      modal.style.display = 'flex';
    }
  }
}
'''

# insert modal_helpers before </script>
pos_close_script = text.find('</script>\n\n\n  <script>\n    function startMidnightCountdown()')
if pos_close_script != -1:
  text = (
      text[:pos_close_script]
      + modal_helpers
      + text[pos_close_script:]
  )
else:
  # fallback find first </script>
  first_script_close = text.find('</script>')
  text = (
      text[:first_script_close]
      + modal_helpers
      + text[first_script_close:]
  )

with open(dash_path, 'w', encoding='utf-8') as f:
  f.write(text)

print('Updated supplier-dashboard.html successfully! New length:', len(text))
