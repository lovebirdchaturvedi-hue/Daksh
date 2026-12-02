import codecs
import re

with codecs.open('membership.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. NEW 3 INSTITUTIONAL TIERS HTML FOR MEMBERSHIP.HTML
new_memberships_html = '''<div id="tab-memberships" class="tab-content active">
        <div class="plans" style="grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 30px;">
            
            <!-- TIER 1: VERIFIED SUPPLIER ($299 / YR) -->
            <div class="plan" style="display: flex; flex-direction: column; background: #111827; border: 1px solid rgba(255,255,255,0.08); padding: 40px 35px; border-radius: 20px; text-align: left; position: relative;">
                <div style="color: #38bdf8; font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 8px;">
                    Emerging Exporters
                </div>
                <h3 style="font-size: 26px; margin-bottom: 8px; color: #fff;">Verified Supplier</h3>
                <p style="color: #94a3b8; font-size: 13.5px; margin-bottom: 20px; line-height: 1.5;">
                    Essential institutional verification for emerging manufacturing and trading units.
                </p>
                <div class="price" style="font-size: 42px; color: #fff; margin-bottom: 20px; display: flex; align-items: baseline; gap: 8px;">
                    <span class="show-usd">$299</span>
                    <span class="show-inr">₹24,900</span>
                    <span style="font-size: 14px; color: #64748b; font-weight: 500;">/ Year</span>
                </div>
                <ul style="list-style: none; padding: 0; margin: 0 0 30px 0; flex-grow: 1; color: #cbd5e1; font-size: 13.5px; line-height: 1.9;">
                    <li>✅ <b>Institutional KYC Verified Badge</b></li>
                    <li>✅ Standard B2B Profile & Product Listing</li>
                    <li>✅ Automated Category Match Alerts</li>
                    <li>✅ Access to 500+ Verified Buyers</li>
                    <li style="color: #fca5a5;">⏱️ <i>24-48 Hour Delayed RFQ Queue (Contact info unlocks after delay)</i></li>
                </ul>
                <button class="btn" style="margin-top: auto; background: rgba(255,255,255,0.08); color: #fff; font-weight: 800; padding: 15px; width: 100%; border-radius: 50px; border: 1px solid rgba(255,255,255,0.2); cursor: pointer; transition: 0.3s;" onclick="initiatePayment('Verified Supplier', 299, 24900)">
                    Select Verified Supplier ($299)
                </button>
            </div>

            <!-- TIER 2: ELITE CORRIDOR ($999 / YR) - MOST POPULAR -->
            <div class="plan highlight" style="display: flex; flex-direction: column; background: linear-gradient(135deg, #111827, #0b1d36); border: 2px solid var(--gold); padding: 40px 35px; border-radius: 20px; text-align: left; position: relative; box-shadow: 0 0 35px rgba(212,175,55,0.2);">
                <div class="badge" style="background: var(--gold); color: #000; font-weight: 900; font-size: 11px; margin-bottom: 15px; display: inline-block; padding: 5px 16px; border-radius: 50px; align-self: flex-start; letter-spacing: 1px;">
                    ⭐ MOST POPULAR (ESTABLISHED FACTORIES)
                </div>
                <div style="color: var(--gold); font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 8px;">
                    Established Factories
                </div>
                <h3 style="font-size: 26px; margin-bottom: 8px; color: var(--gold);">Elite Corridor</h3>
                <p style="color: #cbd5e1; font-size: 13.5px; margin-bottom: 20px; line-height: 1.5;">
                    Real-time RFQ unlocks the second buyers publish. Instant WhatsApp & email routing.
                </p>
                <div class="price" style="font-size: 42px; color: #fff; margin-bottom: 20px; display: flex; align-items: baseline; gap: 8px;">
                    <span class="show-usd">$999</span>
                    <span class="show-inr">₹79,900</span>
                    <span style="font-size: 14px; color: #64748b; font-weight: 500;">/ Year</span>
                </div>
                <ul style="list-style: none; padding: 0; margin: 0 0 30px 0; flex-grow: 1; color: #cbd5e1; font-size: 13.5px; line-height: 1.9;">
                    <li style="color: #4ade80; font-weight: 700;">⚡ <b>0-Second Delay: Instant Real-Time RFQs</b></li>
                    <li>✅ <b>Unlocked Direct WhatsApp & Email to Buyers</b></li>
                    <li>✅ Priority Search & Directory Positioning</li>
                    <li>✅ Dedicated Real-Time CRM Dashboard</li>
                    <li>✅ Escrow Trade Settlement Protection</li>
                    <li>✨ Dedicated Fast-Track Deal Matching</li>
                </ul>
                <button class="btn" style="margin-top: auto; background: linear-gradient(135deg, var(--gold), #b8860b); color: #000; font-weight: 900; padding: 16px; width: 100%; border-radius: 50px; border: none; cursor: pointer; transition: transform 0.2s; box-shadow: 0 6px 20px rgba(212,175,55,0.4);" onmouseover="this.style.transform='scale(1.02)'" onmouseout="this.style.transform='scale(1)'" onclick="initiatePayment('Elite Corridor', 999, 79900)">
                    Select Elite Corridor ($999)
                </button>
            </div>

            <!-- TIER 3: GLOBAL ENTERPRISE ($2,499 / YR) -->
            <div class="plan" style="display: flex; flex-direction: column; background: #111827; border: 1px solid rgba(212,175,55,0.4); padding: 40px 35px; border-radius: 20px; text-align: left; position: relative;">
                <div class="badge" style="background: linear-gradient(90deg, #f59e0b, #d97706); color: #000; font-weight: 900; font-size: 11px; margin-bottom: 15px; display: inline-block; padding: 5px 16px; border-radius: 50px; align-self: flex-start; letter-spacing: 1px;">
                    🏆 MULTINATIONAL ENTERPRISE
                </div>
                <div style="color: #f59e0b; font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 8px;">
                    Multinationals / Trading Houses
                </div>
                <h3 style="font-size: 26px; margin-bottom: 8px; color: #fff;">Global Enterprise</h3>
                <p style="color: #94a3b8; font-size: 13.5px; margin-bottom: 20px; line-height: 1.5;">
                    Maximum trade corridor volume, private government tenders, and bespoke sourcing.
                </p>
                <div class="price" style="font-size: 42px; color: #fff; margin-bottom: 20px; display: flex; align-items: baseline; gap: 8px;">
                    <span class="show-usd">$2,499</span>
                    <span class="show-inr">₹1,99,000</span>
                    <span style="font-size: 14px; color: #64748b; font-weight: 500;">/ Year</span>
                </div>
                <ul style="list-style: none; padding: 0; margin: 0 0 30px 0; flex-grow: 1; color: #cbd5e1; font-size: 13.5px; line-height: 1.9;">
                    <li style="color: #facc15; font-weight: 700;">🤝 <b>1-on-1 Dedicated Trade Account Manager</b></li>
                    <li>✅ <b>Priority on Government & Sovereign Tenders</b></li>
                    <li>✅ Manual Institutional Buyer Introductions</li>
                    <li>✅ Custom Tender & Commodity Sourcing</li>
                    <li>✅ Unlimited Direct WhatsApp & Email Unlocks</li>
                    <li>🛡️ VIP Escrow Trade Desk & SWIFT Settlement</li>
                </ul>
                <button class="btn" style="margin-top: auto; background: linear-gradient(135deg, #1e293b, #0f172a); color: #fff; font-weight: 800; padding: 15px; width: 100%; border-radius: 50px; border: 1px solid var(--gold); cursor: pointer; transition: 0.3s;" onclick="initiatePayment('Global Enterprise', 2499, 199000)">
                    Select Global Enterprise ($2,499)
                </button>
            </div>

        </div>
    </div>'''

# Replace the old tab-memberships container
pattern = r'<div id="tab-memberships" class="tab-content active">.*?</div>\s*</div>\s*</div>\s*(?=<div style="height: 80px;">|<!-- PAYMENT PARTNERS SECTION -->)'
assert re.search(pattern, html, flags=re.DOTALL), "pattern for tab-memberships not matched"
html = re.sub(pattern, new_memberships_html, html, count=1, flags=re.DOTALL)
print("1. Replaced old 3m/6m/12m tiers with Verified Supplier ($299), Elite Corridor ($999), Global Enterprise ($2,499)")

# 2. UPDATE URLPARAMS HANDLING IN MEMBERSHIP.HTML FOR NEW PLANS
urlparams_target = '''} else if (urlParams.get('plan') === 'new-exporter' || urlParams.get('buy') === 'new-exporter') {
            setTimeout(() => {
                const method = urlParams.get('method') || 'razorpay';
                initiatePayment('New Exporter Launchpad (Training + Doc Support)', 360, 30000, method);
            }, 500);
        }'''

urlparams_replacement = '''} else if (urlParams.get('plan') === 'verified-supplier') {
            setTimeout(() => {
                initiatePayment('Verified Supplier', 299, 24900);
            }, 500);
        } else if (urlParams.get('plan') === 'elite-corridor') {
            setTimeout(() => {
                initiatePayment('Elite Corridor', 999, 79900);
            }, 500);
        } else if (urlParams.get('plan') === 'global-enterprise') {
            setTimeout(() => {
                initiatePayment('Global Enterprise', 2499, 199000);
            }, 500);
        } else if (urlParams.get('plan') === 'new-exporter' || urlParams.get('buy') === 'new-exporter') {
            setTimeout(() => {
                const method = urlParams.get('method') || 'razorpay';
                initiatePayment('New Exporter Launchpad (Training + Doc Support)', 360, 30000, method);
            }, 500);
        }'''

assert urlparams_target in html, "urlparams_target not found in membership.html"
html = html.replace(urlparams_target, urlparams_replacement, 1)
print("2. Added URL parameter routing for verified-supplier, elite-corridor, global-enterprise")

# 3. UPDATE PROFORMA INVOICE GENERATOR BUTTON IN MEMBERSHIP.HTML TO PASS USD PROPERLY
# Check generateInvoice()
old_invoice_call = 'window.open(`/invoice.html?plan=${encodeURIComponent(selectedPlan.name)}&amount=${selectedPlan.usd}`'
# Let's inspect generateInvoice() in membership.html
idx_inv = html.find('function generateInvoice')
if idx_inv != -1:
    print("generateInvoice snippet:", html[idx_inv:idx_inv+300])

with codecs.open('membership.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved membership.html successfully!")
