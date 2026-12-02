import codecs
import re

with codecs.open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. REMOVE FOUNDER PHOTO PLACEHOLDER
target_photo = '''              <!-- Placeholder text that shows ONLY if image fails to load -->
              <div style="z-index: 2; text-align: center; padding: 20px;">
                  <span style="font-size: 60px; margin-bottom: 10px; display: block;">👔</span>
                  <p style="color: #fff; font-size: 12px; font-weight: 600; letter-spacing: 1px; margin-bottom: 5px;">PHOTO UPLOAD REQUIRED</p>
                  <p style="color: #64748b; font-size: 10px; font-family: monospace;">Save your portrait to:<br>assets/images/founder.jpg</p>
              </div>
              
              <img src="/assets/img/ashish-founder.jpg" alt="Aashiish Chaturvedi - CEO" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 3;" onerror="this.style.display='none'">'''

replacement_photo = '''              <img src="/assets/img/ashish-founder.jpg" alt="Aashiish Chaturvedi - Founder & Global Trade Director" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 3;">
              <div style="position: absolute; bottom: 0; left: 0; right: 0; padding: 20px; background: linear-gradient(0deg, rgba(2,6,23,0.95), transparent); z-index: 4; text-align: left;">
                  <span style="color: #d4af37; font-size: 11px; font-weight: 800; letter-spacing: 1.5px; text-transform: uppercase;">Leadership & Governance</span>
                  <h4 style="color: #fff; font-size: 18px; margin: 3px 0 0 0; font-family: 'Playfair Display', serif;">Aashiish Chaturvedi</h4>
                  <p style="color: #94a3b8; font-size: 12px; margin: 2px 0 0 0;">Founder & Managing Director</p>
              </div>'''

assert target_photo in html, "target_photo not found in index.html"
html = html.replace(target_photo, replacement_photo, 1)
print("1. Founder photo placeholder removed and updated successfully!")

# 2. REMOVE DOMESTIC NEW EXPORTER CARD FROM HOMEPAGE
# Match from <!-- NEW EXPORTER LAUNCHPAD PLAN up to just before CONFUSED section
exp_pattern = r'<!-- ============================================== -->\s*<!-- NEW EXPORTER LAUNCHPAD PLAN.*?<!-- ============================================== -->\s*</div>\s*'
if re.search(exp_pattern, html, flags=re.DOTALL):
    html = re.sub(exp_pattern, '', html, flags=re.DOTALL)
    print("2. New Exporter training card removed from homepage!")
else:
    print("WARNING: exp_pattern not matched in index.html")

# 3. REPLACE "CONFUSED? Start Small" SECTION WITH THE 3 GLOBAL INSTITUTIONAL TIERS
old_confused_section = r'<h3 style="color: #fff; font-size: 32px; font-weight: 800; margin-bottom: 30px;">🤔 <span style="color: #ef4444; text-shadow: 0 0 10px rgba\(239, 68, 68, 0\.8\);">CONFUSED\?</span> Start Small\.</h3>.*?</div>\s*</div>\s*(?=<!-- INSTITUTIONAL FOOTER -->|</div>\s*</section>\s*<!-- VERIFIED SUPPLIER SHOWCASE -->)'

new_tiers_section = '''<div style="text-align: center; margin-bottom: 50px;">
            <span style="background: rgba(212,175,55,0.15); border: 1px solid var(--gold); color: var(--gold); padding: 6px 18px; border-radius: 50px; font-size: 12px; font-weight: 800; letter-spacing: 1.5px; text-transform: uppercase;">
                🏛️ Institutional Membership Corridors
            </span>
            <h3 style="color: #fff; font-size: 36px; font-family: 'Playfair Display', serif; font-weight: 800; margin-top: 15px; margin-bottom: 10px;">
                Verified Global <span style="color: var(--gold);">Trade Access</span> Tiers
            </h3>
            <p style="color: #94a3b8; font-size: 16px; max-width: 650px; margin: 0 auto;">
                Structured for international compliance, instant buyer connectivity, and guaranteed cross-border trade execution.
            </p>
        </div>
        
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 30px; max-width: 1200px; margin: 0 auto 40px auto; text-align: left;">
            
            <!-- TIER 1: VERIFIED SUPPLIER -->
            <div style="background: #0f172a; border: 1px solid rgba(255,255,255,0.1); border-radius: 20px; padding: 35px 30px; display: flex; flex-direction: column; position: relative;">
                <div style="color: #38bdf8; font-size: 12px; font-weight: 800; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 10px;">
                    Emerging Exporters
                </div>
                <h4 style="color: #fff; font-size: 26px; font-weight: 800; margin: 0 0 10px 0;">Verified Supplier</h4>
                <div style="display: flex; align-items: baseline; gap: 8px; margin-bottom: 15px;">
                    <span style="font-size: 38px; font-weight: 900; color: #fff;">$299</span>
                    <span style="color: #94a3b8; font-size: 14px;">/ Year</span>
                    <span style="color: #facc15; font-size: 13px; font-weight: 600; margin-left: 5px;">(₹24,900 / yr)</span>
                </div>
                <p style="color: #94a3b8; font-size: 14px; line-height: 1.5; margin-bottom: 25px;">
                    Access to all active global RFQs after a mandatory 24-48-hour delay. Buyer contact unlocks after time expires.
                </p>
                <ul style="list-style: none; padding: 0; margin: 0 0 30px 0; font-size: 14px; color: #cbd5e1; line-height: 2;">
                    <li>✅ Institutional KYC Verified Badge</li>
                    <li>✅ Standard B2B Profile Listing</li>
                    <li>✅ Automated Category Match Alerts</li>
                    <li>✅ Access to 500+ Basic Buying Leads</li>
                    <li>⏱️ 24-48 Hour RFQ Queue Delay</li>
                </ul>
                <a href="/membership.html?plan=verified-supplier" class="btn" style="margin-top: auto; background: rgba(255,255,255,0.06); color: #fff; font-weight: 800; font-size: 15px; padding: 14px; border-radius: 50px; text-decoration: none; text-align: center; border: 1px solid rgba(255,255,255,0.2); transition: all 0.3s;" onmouseover="this.style.background='rgba(255,255,255,0.15)'" onmouseout="this.style.background='rgba(255,255,255,0.06)'">
                    Select Verified Supplier ($299)
                </a>
            </div>

            <!-- TIER 2: ELITE CORRIDOR (MOST POPULAR) -->
            <div style="background: linear-gradient(135deg, #111827, #0b1d36); border: 2px solid var(--gold); border-radius: 20px; padding: 35px 30px; display: flex; flex-direction: column; position: relative; box-shadow: 0 0 30px rgba(212, 175, 55, 0.2);">
                <div style="position: absolute; top: -14px; left: 50%; transform: translateX(-50%); background: var(--gold); color: #000; font-size: 11px; font-weight: 900; padding: 4px 18px; border-radius: 50px; letter-spacing: 1px; text-transform: uppercase;">
                    ⭐ MOST POPULAR FACTORY TIER
                </div>
                <div style="color: var(--gold); font-size: 12px; font-weight: 800; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 10px; margin-top: 5px;">
                    Established Factories
                </div>
                <h4 style="color: #fff; font-size: 26px; font-weight: 800; margin: 0 0 10px 0;">Elite Corridor</h4>
                <div style="display: flex; align-items: baseline; gap: 8px; margin-bottom: 15px;">
                    <span style="font-size: 38px; font-weight: 900; color: #fff;">$999</span>
                    <span style="color: #94a3b8; font-size: 14px;">/ Year</span>
                    <span style="color: #4ade80; font-size: 13px; font-weight: 600; margin-left: 5px;">(₹79,900 / yr)</span>
                </div>
                <p style="color: #cbd5e1; font-size: 14px; line-height: 1.5; margin-bottom: 25px;">
                    Instant real-time access to all RFQs the exact second they are posted by global buyers with direct contact unlocks.
                </p>
                <ul style="list-style: none; padding: 0; margin: 0 0 30px 0; font-size: 14px; color: #cbd5e1; line-height: 2;">
                    <li><b style="color: #4ade80;">⚡ 0-Second Delay (Instant Unlocks)</b></li>
                    <li>✅ Direct WhatsApp & Email Buttons to Buyers</li>
                    <li>✅ Priority Search & Directory Positioning</li>
                    <li>✅ Dedicated CRM Dashboard & Bid History</li>
                    <li>✅ Escrow Trade Settlement Protection</li>
                </ul>
                <a href="/membership.html?plan=elite-corridor" class="btn" style="margin-top: auto; background: linear-gradient(135deg, var(--gold), #b8860b); color: #000; font-weight: 900; font-size: 15px; padding: 15px; border-radius: 50px; text-decoration: none; text-align: center; box-shadow: 0 5px 20px rgba(212,175,55,0.4); transition: transform 0.2s;" onmouseover="this.style.transform='scale(1.02)'" onmouseout="this.style.transform='scale(1)'">
                    Upgrade to Elite Corridor ($999)
                </a>
            </div>

            <!-- TIER 3: GLOBAL ENTERPRISE -->
            <div style="background: #0f172a; border: 1px solid rgba(212,175,55,0.4); border-radius: 20px; padding: 35px 30px; display: flex; flex-direction: column; position: relative;">
                <div style="color: #f59e0b; font-size: 12px; font-weight: 800; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 10px;">
                    Multinationals & Trading Houses
                </div>
                <h4 style="color: #fff; font-size: 26px; font-weight: 800; margin: 0 0 10px 0;">Global Enterprise</h4>
                <div style="display: flex; align-items: baseline; gap: 8px; margin-bottom: 15px;">
                    <span style="font-size: 38px; font-weight: 900; color: #fff;">$2,499</span>
                    <span style="color: #94a3b8; font-size: 14px;">/ Year</span>
                    <span style="color: #f59e0b; font-size: 13px; font-weight: 600; margin-left: 5px;">(₹1,99,000 / yr)</span>
                </div>
                <p style="color: #94a3b8; font-size: 14px; line-height: 1.5; margin-bottom: 25px;">
                    Priority routing on private government tenders, high-volume commodity contracts, and bespoke trade management.
                </p>
                <ul style="list-style: none; padding: 0; margin: 0 0 30px 0; font-size: 14px; color: #cbd5e1; line-height: 2;">
                    <li>🏆 1-on-1 Dedicated Trade Account Manager</li>
                    <li>✅ Priority on Govt Tenders (UAE, Vietnam, Africa)</li>
                    <li>✅ Direct Manual Buyer Introductions</li>
                    <li>✅ Custom Tender & Commodity Sourcing</li>
                    <li>✅ VIP Escrow Settlement & SWIFT Desk</li>
                </ul>
                <a href="/membership.html?plan=global-enterprise" class="btn" style="margin-top: auto; background: linear-gradient(135deg, #1e293b, #0f172a); color: #fff; font-weight: 800; font-size: 15px; padding: 14px; border-radius: 50px; text-decoration: none; text-align: center; border: 1px solid var(--gold); transition: all 0.3s;" onmouseover="this.style.background='rgba(212,175,55,0.1)'" onmouseout="this.style.background='linear-gradient(135deg, #1e293b, #0f172a)'">
                    Apply for Enterprise ($2,499)
                </a>
            </div>

        </div>'''

assert re.search(old_confused_section, html, flags=re.DOTALL), "old_confused_section regex not matched in index.html"
html = re.sub(old_confused_section, new_tiers_section, html, count=1, flags=re.DOTALL)
print("3. Homepage pricing tiers updated to $299, $999, $2499!")

with codecs.open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved intermediate index.html successfully!")
