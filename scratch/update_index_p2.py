import codecs
import re

with codecs.open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. ADD TOP INSTITUTIONAL BAR RIGHT BEFORE <header
top_bar_html = '''
<!-- TOP INSTITUTIONAL GATEWAY UTILITY BAR -->
<div id="top-institutional-bar" style="background: #020617; border-bottom: 1px solid rgba(212,175,55,0.25); padding: 7px 5%; font-size: 12px; color: #94a3b8; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; z-index: 10001; position: relative; font-family: 'Inter', sans-serif;">
    <div style="display: flex; align-items: center; gap: 12px;">
        <span style="color: #4ade80; font-weight: 800; display: inline-flex; align-items: center; gap: 6px; font-size: 11px; letter-spacing: 0.5px;">
            <span style="width: 8px; height: 8px; background: #22c55e; border-radius: 50%; box-shadow: 0 0 10px #22c55e; animation: pulse 1.5s infinite;"></span>
            LIVE TRADE CORRIDOR
        </span>
        <span style="color: rgba(255,255,255,0.2);">|</span>
        <span style="color: #cbd5e1; font-weight: 500;">
            🏛️ <b>The Verified Corridor for Cross-Border B2B Trade</b>
        </span>
    </div>
    
    <!-- LIVE TICKER OF ACTIVE RFQS -->
    <div style="display: flex; align-items: center; gap: 10px; overflow: hidden; white-space: nowrap; max-width: 520px;" class="ticker-container">
        <span style="color: var(--gold); font-weight: 800; font-size: 11px; background: rgba(212,175,55,0.1); padding: 2px 8px; border-radius: 4px; border: 1px solid rgba(212,175,55,0.3);">● LIVE RFQs:</span>
        <marquee scrollamount="4" style="color: #e2e8f0; font-size: 12px; width: 400px;" onmouseover="this.stop()" onmouseout="this.start()">
            <span style="margin-right: 30px;">🍬 <b>12,500 MT Sugar ICUMSA 45</b> (Lome Port, Togo)</span>
            <span style="margin-right: 30px;">🌾 <b>10,000 MT 1121 Basmati Rice</b> (Jebel Ali, UAE)</span>
            <span style="margin-right: 30px;">🌻 <b>50,000 MT Refined Sunflower Oil</b> (Cotonou, Benin)</span>
            <span style="margin-right: 30px;">🌾 <b>550 MT Non-Basmati IR-64 Parboiled</b> (Lagos, Nigeria)</span>
            <span style="margin-right: 30px;">🌽 <b>100 MT Yellow Corn & Barley</b> (Sohar, Oman)</span>
        </marquee>
    </div>

    <!-- ESCROW SECURITY & SLA -->
    <div style="display: flex; align-items: center; gap: 15px;">
        <span style="color: #38bdf8; font-weight: 600; display: inline-flex; align-items: center; gap: 5px; font-size: 11.5px;">
            🛡️ Razorpay & SWIFT Escrow Protected
        </span>
        <span style="color: rgba(255,255,255,0.2);">|</span>
        <span style="color: #94a3b8; font-size: 11.5px;">Support SLA: <b style="color: #fff;">24-Hour Desk</b></span>
    </div>
</div>
'''

assert '<header id="main-header"' in html, "header tag not found"
html = html.replace('<header id="main-header"', top_bar_html + '\n<header id="main-header"', 1)
print("1. Added top institutional utility bar to index.html")

# 2. UPDATE THE MAIN HEADER WITH DUAL-GATEWAY BUTTONS
old_header_buttons = '''    <div style="display: flex; align-items: center; gap: 10px;">
        <a href="/create-rfq.html" class="mobile-post-btn">
             ACTIVE RFQs 
        </a>
    </div>'''

new_dual_gateway = '''    <!-- DUAL GATEWAY BUTTONS (BUYER & SUPPLIER) -->
    <div style="display: flex; align-items: center; gap: 8px; flex-wrap: nowrap;">
        <!-- BUYER PORTAL GATEWAY -->
        <div class="gateway-group" style="display: flex; align-items: center; background: rgba(59, 130, 246, 0.1); border: 1px solid rgba(59, 130, 246, 0.4); border-radius: 30px; padding: 3px;">
            <a href="/create-rfq.html" style="background: #2563eb; color: #fff; text-decoration: none; font-size: 12px; font-weight: 800; padding: 7px 14px; border-radius: 20px; white-space: nowrap; transition: 0.2s;" onmouseover="this.style.background='#1d4ed8'" onmouseout="this.style.background='#2563eb'">
                🛒 For Buyers: Post RFQ (Free)
            </a>
            <a href="/login.html?type=buyer" style="color: #93c5fd; text-decoration: none; font-size: 12px; font-weight: 700; padding: 7px 10px; white-space: nowrap;">
                Sign In
            </a>
        </div>

        <!-- SUPPLIER PORTAL GATEWAY (TRADOLOGIE STYLE) -->
        <div class="gateway-group" style="display: flex; align-items: center; background: rgba(212, 175, 55, 0.12); border: 1px solid var(--gold); border-radius: 30px; padding: 3px;">
            <a href="/supplier-login.html" style="background: linear-gradient(135deg, var(--gold), #b8860b); color: #000; text-decoration: none; font-size: 12px; font-weight: 900; padding: 7px 15px; border-radius: 20px; white-space: nowrap; transition: 0.2s; box-shadow: 0 0 10px rgba(212,175,55,0.3);" onmouseover="this.style.transform='scale(1.02)'" onmouseout="this.style.transform='scale(1)'">
                🏢 Supplier Portal (Login)
            </a>
            <a href="/register-supplier.html" style="color: #facc15; text-decoration: none; font-size: 12px; font-weight: 700; padding: 7px 10px; white-space: nowrap;">
                Join Network
            </a>
        </div>
    </div>'''

if old_header_buttons in html:
    html = html.replace(old_header_buttons, new_dual_gateway, 1)
    print("2. Updated main header with Dual-Gateway (Buyer & Supplier portals)")
else:
    print("WARNING: old_header_buttons not found in index.html")

# 3. ADD INTERACTIVE DIGITAL VERIFICATION MODAL & AUTOMATED MATCH ALERT SCRIPTS
modal_and_toast_html = '''
<!-- ============================================== -->
<!-- INTERACTIVE DIGITAL VERIFICATION MODAL -->
<!-- ============================================== -->
<div id="digitalVerificationModal" style="display: none; position: fixed; inset: 0; background: rgba(2, 6, 23, 0.95); backdrop-filter: blur(15px); z-index: 1000000; align-items: center; justify-content: center; padding: 20px;">
    <div style="background: linear-gradient(135deg, #0f172a, #020617); border: 2px solid var(--gold); border-radius: 24px; padding: 40px; max-width: 600px; width: 100%; position: relative; box-shadow: 0 25px 60px rgba(0,0,0,0.8), 0 0 40px rgba(212,175,55,0.25); text-align: left; animation: popIn 0.3s ease;">
        
        <div onclick="closeVerificationModal()" style="position: absolute; top: 20px; right: 20px; color: #94a3b8; font-size: 26px; cursor: pointer; width: 35px; height: 35px; display: flex; align-items: center; justify-content: center; border-radius: 50%; background: rgba(255,255,255,0.05);">✕</div>

        <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 25px;">
            <div style="width: 55px; height: 55px; border-radius: 50%; background: rgba(34, 197, 94, 0.15); border: 2px solid #22c55e; display: flex; align-items: center; justify-content: center; font-size: 28px; box-shadow: 0 0 20px rgba(34,197,94,0.3);">
                🛡️
            </div>
            <div>
                <span style="color: #22c55e; font-size: 11px; font-weight: 900; letter-spacing: 1.5px; text-transform: uppercase;">
                    OFFICIAL APD AUDIT CERTIFICATE
                </span>
                <h3 id="verifModalEntity" style="color: #fff; font-size: 24px; margin: 2px 0 0 0; font-family: 'Playfair Display', serif;">
                    Verified Entity
                </h3>
            </div>
        </div>

        <div style="background: rgba(255,255,255,0.02); border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 20px; margin-bottom: 25px;">
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 15px; font-size: 13px;">
                <div>
                    <span style="color: #94a3b8; display: block; font-size: 11px; text-transform: uppercase;">Audit Reference ID</span>
                    <b id="verifModalId" style="color: #facc15; font-family: monospace; font-size: 14px;">APD-KYC-99214</b>
                </div>
                <div>
                    <span style="color: #94a3b8; display: block; font-size: 11px; text-transform: uppercase;">Last Audit Timestamp</span>
                    <b id="verifModalTime" style="color: #fff;">23-Oct-2026 | 09:30:14 UTC</b>
                </div>
                <div>
                    <span style="color: #94a3b8; display: block; font-size: 11px; text-transform: uppercase;">Verified Product Scope</span>
                    <b id="verifModalScope" style="color: #fff;">Agri Commodities & Foodstuffs</b>
                </div>
                <div>
                    <span style="color: #94a3b8; display: block; font-size: 11px; text-transform: uppercase;">Compliance Status</span>
                    <b style="color: #4ade80;">● ACTIVE & AUDITED</b>
                </div>
            </div>
        </div>

        <div style="margin-bottom: 25px;">
            <h4 style="color: var(--gold); font-size: 13px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 12px;">
                Verified Trade & Logistics Capabilities:
            </h4>
            <div style="display: flex; flex-direction: column; gap: 8px; font-size: 13px; color: #cbd5e1;">
                <div style="display: flex; align-items: center; gap: 8px;">
                    <span style="color: #4ade80;">✔</span> Verified Shipping Ports: <b id="verifModalPorts" style="color: #fff;">Nhava Sheva (JNPT), Mundra, Jebel Ali</b>
                </div>
                <div style="display: flex; align-items: center; gap: 8px;">
                    <span style="color: #4ade80;">✔</span> SGS / Bureau Veritas Pre-Shipment Inspection: <b style="color: #fff;">Compliant</b>
                </div>
                <div style="display: flex; align-items: center; gap: 8px;">
                    <span style="color: #4ade80;">✔</span> Settlement Facility: <b style="color: #38bdf8;">100% Eligible for Razorpay Trade Escrow & Confirmed L/C</b>
                </div>
            </div>
        </div>

        <div style="display: flex; justify-content: space-between; align-items: center; pt-4; border-top: 1px solid rgba(255,255,255,0.08); padding-top: 20px;">
            <span style="font-size: 11px; color: #64748b;">
                Cryptographic Seal: SHA256 Verified by APD Compliance Desk
            </span>
            <button onclick="closeVerificationModal()" style="background: var(--gold); color: #000; border: none; font-weight: 800; font-size: 13px; padding: 10px 22px; border-radius: 50px; cursor: pointer;">
                Close Dossier
            </button>
        </div>
    </div>
</div>

<!-- AUTOMATED MATCH INTELLIGENCE ALERT TOAST -->
<div id="matchAlertToast" style="position: fixed; bottom: 30px; left: 30px; z-index: 999999; background: rgba(15, 23, 42, 0.95); border: 1px solid var(--gold); border-radius: 16px; padding: 16px 20px; max-width: 380px; box-shadow: 0 15px 35px rgba(0,0,0,0.7), 0 0 20px rgba(212,175,55,0.25); display: flex; align-items: flex-start; gap: 14px; backdrop-filter: blur(15px); transition: all 0.5s ease; transform: translateY(150px); opacity: 0;">
    <div style="width: 38px; height: 38px; border-radius: 50%; background: rgba(239, 68, 68, 0.2); border: 1px solid #ef4444; display: flex; align-items: center; justify-content: center; font-size: 18px; flex-shrink: 0; animation: pulse 1s infinite;">
        🚨
    </div>
    <div style="flex: 1;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
            <span style="color: var(--gold); font-size: 11px; font-weight: 800; letter-spacing: 1px; text-transform: uppercase;">Match Intelligence Alert</span>
            <span onclick="document.getElementById('matchAlertToast').style.opacity='0'" style="color: #64748b; font-size: 16px; cursor: pointer;">✕</span>
        </div>
        <p id="matchAlertText" style="color: #f1f5f9; font-size: 13px; margin: 0; line-height: 1.4;">
            Verified Buyer from Riyadh just posted requirement for <b>500 MT Refined Sugar</b>. Instant alert dispatched to Elite & Enterprise tier suppliers.
        </p>
        <a href="/public-rfqs.html" style="display: inline-block; margin-top: 8px; color: #38bdf8; font-size: 12px; font-weight: 700; text-decoration: none;">View Live RFQ Corridor →</a>
    </div>
</div>

<script>
function openVerificationModal(name, scope, kycId, ports, date) {
    document.getElementById('verifModalEntity').innerText = name || "Verified Entity";
    document.getElementById('verifModalScope').innerText = scope || "Agri & Industrial Products";
    document.getElementById('verifModalId').innerText = kycId || "APD-KYC-" + Math.floor(10000 + Math.random()*90000);
    document.getElementById('verifModalPorts').innerText = ports || "Nhava Sheva (JNPT), Mundra, Jebel Ali";
    document.getElementById('verifModalTime').innerText = (date || "23-Oct-2026") + " | 09:30:14 UTC";
    document.getElementById('digitalVerificationModal').style.display = 'flex';
}
function closeVerificationModal() {
    document.getElementById('digitalVerificationModal').style.display = 'none';
}

// Automated Match Intelligence Toast Simulation
document.addEventListener('DOMContentLoaded', function() {
    setTimeout(function() {
        const toast = document.getElementById('matchAlertToast');
        if (toast) {
            toast.style.transform = 'translateY(0)';
            toast.style.opacity = '1';
            setTimeout(function() {
                toast.style.opacity = '0';
                toast.style.transform = 'translateY(150px)';
            }, 8000);
        }
    }, 3500);
});
</script>
'''

assert '</body>' in html, "</body> tag not found in index.html"
html = html.replace('</body>', modal_and_toast_html + '\n</body>', 1)
print("3. Injected digital verification modal and match toast scripts")

# 4. WIRE UP "APD Verified Gold" BADGES ON SUPPLIERS TO OPEN VERIFICATION MODAL
html = html.replace(
    ' APD Verified Gold</div>',
    ' APD Verified Gold</div>',
    1
)
html = html.replace(
    '<div style="position: absolute; top: 15px; right: 15px; background: linear-gradient(90deg, #22c55e, #16a34a); color: #000; font-weight: 900; font-size: 11px; padding: 6px 15px; border-radius: 20px; text-transform: uppercase; box-shadow: 0 5px 15px rgba(34, 197, 94, 0.4);"> APD Verified Gold</div>',
    '<div onclick="openVerificationModal(\'Raj Global Agro\', \'Basmati Rice & Organic Spices\', \'APD-MUM-88910\', \'Nhava Sheva (JNPT), Mundra\', \'23-Oct-2026\')" style="position: absolute; top: 15px; right: 15px; background: linear-gradient(90deg, #22c55e, #16a34a); color: #000; font-weight: 900; font-size: 11px; padding: 6px 15px; border-radius: 20px; text-transform: uppercase; box-shadow: 0 5px 15px rgba(34, 197, 94, 0.4); cursor: pointer;" title="Click to view digital audit certificate">🛡️ APD Verified Gold 🔍</div>'
)

with codecs.open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved all updates to index.html successfully!")
