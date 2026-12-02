import codecs

public_rfqs_html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Live Global Buyer RFQs & Import Tenders | APD Global Trade</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="Browse verified cross-border commodity RFQs: Basmati Rice, Sugar ICUMSA 45, Refined Sunflower Oil, and Industrial requirements. Pre-screened institutional buyers.">
<meta name="keywords" content="Buy Basmati Rice bulk buyer, Sugar ICUMSA 45 RFQ Dubai, Sunflower Oil importer Togo, Global B2B RFQs, Export leads India">

<!-- Open Graph / Schema for Google Search Indexing -->
<meta property="og:title" content="Verified Buyer RFQs & Import Tenders | APD Global Trade">
<meta property="og:description" content="Direct institutional buyer inquiries for agro and industrial commodities. CIF/FOB verified trade corridors.">
<meta property="og:type" content="website">

<!-- STRUCTURED DATA (JSON-LD) FOR GOOGLE PROGRAMMATIC SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "name": "Live Cross-Border Commodity RFQs",
  "description": "Verified institutional import orders for international agricultural and industrial commodities.",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "item": {
        "@type": "Demand",
        "name": "12,500 MT Sugar ICUMSA 45 Togo Import Tender",
        "description": "12,500 MT Refined White Cane Sugar ICUMSA 45. CIF Lome Port, 100% Confirmed LC at sight.",
        "areaServed": "Togo"
      }
    },
    {
      "@type": "ListItem",
      "position": 2,
      "item": {
        "@type": "Demand",
        "name": "10,000 MT 1121 Steam Basmati Rice UAE Procurement",
        "description": "10,000 MT 1121 Steam Basmati Rice. CIF Jebel Ali, SGS quality inspection.",
        "areaServed": "United Arab Emirates"
      }
    },
    {
      "@type": "ListItem",
      "position": 3,
      "item": {
        "@type": "Demand",
        "name": "50,000 MT Refined Sunflower Oil Benin Supply Contract",
        "description": "Annual strategic supply contract for 50,000 MT Refined Sunflower Oil. CIF Cotonou Port.",
        "areaServed": "Benin"
      }
    }
  ]
}
</script>

<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Inter:wght@300;400;500;600;700;800&family=Outfit:wght@400;600;700;800;900&display=swap" rel="stylesheet">

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }

:root {
    --gold: #d4af37;
    --dark: #020617;
    --card-bg: #0b1526;
    --border: rgba(255, 255, 255, 0.08);
}

body {
    font-family: 'Inter', sans-serif;
    background: #060d1a;
    color: #fff;
    min-height: 100vh;
}

/* TOP BAR */
.top-bar {
    background: #020617;
    border-bottom: 1px solid rgba(212,175,55,0.2);
    padding: 10px 5%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12px;
    color: #94a3b8;
}

.top-bar a {
    color: var(--gold);
    text-decoration: none;
    font-weight: 700;
}

/* HEADER */
header {
    background: rgba(2, 6, 23, 0.95);
    border-bottom: 1px solid var(--border);
    padding: 15px 5%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    position: sticky;
    top: 0;
    z-index: 1000;
    backdrop-filter: blur(15px);
}

.logo-wrap {
    display: flex;
    align-items: center;
    gap: 12px;
    text-decoration: none;
}

.logo-badge {
    width: 38px;
    height: 38px;
    border-radius: 50%;
    background: #020617;
    border: 2px solid var(--gold);
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Outfit', sans-serif;
    font-weight: 900;
    color: var(--gold);
}

.logo-text {
    font-family: 'Outfit', sans-serif;
    font-weight: 800;
    font-size: 19px;
    color: #fff;
}

.nav-links {
    display: flex;
    align-items: center;
    gap: 20px;
}

.nav-links a {
    color: #cbd5e1;
    text-decoration: none;
    font-size: 14px;
    font-weight: 600;
    transition: color 0.2s;
}

.nav-links a:hover {
    color: var(--gold);
}

.btn-post-rfq {
    background: #2563eb;
    color: #fff !important;
    padding: 8px 18px;
    border-radius: 50px;
    font-size: 13px !important;
    font-weight: 800 !important;
    text-decoration: none;
}

/* HERO INTRO */
.hero-section {
    padding: 60px 5% 40px 5%;
    text-align: center;
    background: radial-gradient(circle at 50% 0%, rgba(212,175,55,0.08) 0%, transparent 70%);
    border-bottom: 1px solid var(--border);
}

.hero-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(34, 197, 94, 0.1);
    border: 1px solid rgba(34, 197, 94, 0.3);
    color: #4ade80;
    font-size: 11px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    padding: 5px 14px;
    border-radius: 50px;
    margin-bottom: 20px;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.8rem;
    font-weight: 900;
    color: #fff;
    margin-bottom: 15px;
}

.hero-title span {
    color: var(--gold);
}

.hero-desc {
    color: #94a3b8;
    font-size: 16px;
    max-width: 700px;
    margin: 0 auto 30px auto;
    line-height: 1.6;
}

/* CATEGORY TABS */
.filter-tabs {
    display: flex;
    justify-content: center;
    gap: 10px;
    flex-wrap: wrap;
    margin-bottom: 40px;
}

.tab-btn {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid var(--border);
    color: #cbd5e1;
    padding: 10px 20px;
    border-radius: 50px;
    font-size: 13px;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.2s;
}

.tab-btn.active, .tab-btn:hover {
    background: var(--gold);
    color: #020617;
    border-color: var(--gold);
    font-weight: 800;
}

/* CONTAINER */
.container {
    max-width: 1100px;
    margin: 0 auto;
    padding: 0 20px 80px 20px;
}

/* RFQ TEASER CARD ARCHITECTURE */
.rfq-card {
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 25px;
    position: relative;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    transition: transform 0.2s, border-color 0.2s;
}

.rfq-card:hover {
    border-color: rgba(212, 175, 55, 0.3);
}

.rfq-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 15px;
    margin-bottom: 20px;
    padding-bottom: 15px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.rfq-title {
    font-family: 'Outfit', sans-serif;
    font-size: 22px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 6px;
}

.rfq-meta-badges {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
}

.badge-country {
    background: rgba(250, 204, 21, 0.1);
    border: 1px solid rgba(250, 204, 21, 0.3);
    color: #facc15;
    font-size: 11px;
    font-weight: 800;
    padding: 3px 10px;
    border-radius: 6px;
}

.badge-urgent {
    background: rgba(239, 68, 68, 0.15);
    border: 1px solid rgba(239, 68, 68, 0.4);
    color: #f87171;
    font-size: 11px;
    font-weight: 800;
    padding: 3px 10px;
    border-radius: 6px;
}

/* PUBLIC SPECIFICATIONS GRID (FULLY READABLE FOR GOOGLE) */
.specs-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 15px;
    background: rgba(2, 6, 23, 0.6);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 12px;
    padding: 18px 20px;
    margin-bottom: 22px;
}

.spec-item {
    font-size: 13px;
}

.spec-label {
    color: #64748b;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 3px;
    display: block;
}

.spec-val {
    color: #f1f5f9;
    font-weight: 700;
}

/* GATED PAYWALL BARRIER (TRADOLOGIE STYLE) */
.gated-paywall {
    background: linear-gradient(135deg, rgba(15, 23, 42, 0.95), rgba(7, 20, 39, 0.95));
    border: 1px dashed rgba(212, 175, 55, 0.4);
    border-radius: 14px;
    padding: 22px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 20px;
}

.buyer-masked-info {
    flex: 1;
    min-width: 280px;
}

.buyer-entity-name {
    font-size: 15px;
    font-weight: 800;
    color: #38bdf8;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.blurred-contact {
    filter: blur(5px);
    user-select: none;
    opacity: 0.5;
    font-family: monospace;
    font-size: 14px;
    color: #94a3b8;
    margin-bottom: 6px;
}

.paywall-actions {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    align-items: center;
}

.btn-unlock-gold {
    background: linear-gradient(135deg, var(--gold), #b8860b);
    color: #020617;
    font-weight: 900;
    font-size: 13px;
    padding: 12px 24px;
    border-radius: 50px;
    text-decoration: none;
    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.35);
    transition: transform 0.2s;
    white-space: nowrap;
}

.btn-unlock-gold:hover {
    transform: scale(1.03);
}

.btn-login-unlock {
    background: rgba(255, 255, 255, 0.08);
    color: #fff;
    font-weight: 700;
    font-size: 13px;
    padding: 12px 20px;
    border-radius: 50px;
    text-decoration: none;
    border: 1px solid rgba(255, 255, 255, 0.2);
    white-space: nowrap;
}

.btn-login-unlock:hover {
    background: rgba(255, 255, 255, 0.15);
}

/* FOOTER CALLOUT */
.escrow-callout {
    background: rgba(2, 6, 23, 0.8);
    border: 1px solid rgba(212,175,55,0.3);
    border-radius: 16px;
    padding: 30px;
    text-align: center;
    margin-top: 50px;
}
</style>
</head>
<body>

<div class="top-bar">
    <div>
        <span>Institutional Corridor | </span>
        <a href="/">← Return to APD Global Trade</a>
    </div>
    <div>
        <span>🛡️ Razorpay & SWIFT Escrow Protection Active | 24-Hour Trade SLA</span>
    </div>
</div>

<header>
    <a href="/" class="logo-wrap">
        <div class="logo-badge">APD</div>
        <div class="logo-text">APD <span style="color:var(--gold);">Global</span> Trade</div>
    </a>
    <div class="nav-links">
        <a href="/">Home</a>
        <a href="/public-rfqs.html" style="color:var(--gold);">Live RFQs</a>
        <a href="/suppliers.html">Suppliers</a>
        <a href="/membership.html">Membership Plans</a>
        <a href="/supplier-login.html">Supplier Login</a>
        <a href="/create-rfq.html" class="btn-post-rfq">+ Post Live RFQ (Free)</a>
    </div>
</header>

<section class="hero-section">
    <div class="hero-pill">
        ● 1,500+ Active Global Trade Requirements
    </div>
    <h1 class="hero-title">
        Live Cross-Border <span>Buyer RFQs</span> & Tenders
    </h1>
    <p class="hero-desc">
        Direct procurement contracts from verified institutional buyers in the Middle East, Africa, Europe, and Asia. Technical specifications are publicly indexed. Direct contact coordinates are gated for verified members.
    </p>

    <!-- CATEGORY FILTERS -->
    <div class="filter-tabs">
        <button class="tab-btn active" onclick="filterRFQs('all')">All Commodities</button>
        <button class="tab-btn" onclick="filterRFQs('rice')">🌾 Basmati & Non-Basmati Rice</button>
        <button class="tab-btn" onclick="filterRFQs('sugar')">🍬 Sugar ICUMSA 45</button>
        <button class="tab-btn" onclick="filterRFQs('oil')">🌻 Edible Oils</button>
        <button class="tab-btn" onclick="filterRFQs('grains')">🌽 Grains & Pulses</button>
        <button class="tab-btn" onclick="filterRFQs('industrial')">🏗️ Industrial & Chemicals</button>
    </div>
</section>

<div class="container">
    
    <div id="rfqFeed">
        
        <!-- TEASER RFQ 1: SUGAR ICUMSA 45 (TOGO) -->
        <article class="rfq-card" data-category="sugar">
            <div class="rfq-header">
                <div>
                    <h2 class="rfq-title">12,500 MT Refined White Cane Sugar ICUMSA 45</h2>
                    <p style="color: #94a3b8; font-size: 13px;">Requirement Code: #APD-RFQ-261022-8491 • Published: Active Spot Negotiation</p>
                </div>
                <div class="rfq-meta-badges">
                    <span class="badge-country">🇹🇬 TOGO (WEST AFRICA)</span>
                    <span class="badge-urgent">URGENT PROCUREMENT</span>
                </div>
            </div>

            <!-- PUBLIC READABLE SPECS (FOR GOOGLE BOT CRAWLERS) -->
            <div class="specs-grid">
                <div class="spec-item">
                    <span class="spec-label">Order Volume</span>
                    <span class="spec-val">12,500 Metric Tons</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Port of Discharge</span>
                    <span class="spec-val">CIF - Lome Port, Togo</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Specification Grade</span>
                    <span class="spec-val">ICUMSA 45 RBU (Polarization: 99.8% Min)</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Packaging Type</span>
                    <span class="spec-val">50 KG Polypropylene Bags with Inner PE</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Payment Terms</span>
                    <span class="spec-val">100% Irrevocable Confirmed L/C at Sight</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Inspection Requirement</span>
                    <span class="spec-val">SGS / Bureau Veritas Pre-Shipment Audit</span>
                </div>
            </div>

            <!-- GATED DATABASE LAYER (CONTACT INFO MASKED) -->
            <div class="gated-paywall">
                <div class="buyer-masked-info">
                    <div class="buyer-entity-name">
                        <span>🏢</span> Verified Institutional Importer (Togo Procurement Authority)
                    </div>
                    <div class="blurred-contact">
                        +228 22 XX XX XX | procurement@agro-import-tg.com
                    </div>
                    <p style="color: #fca5a5; font-size: 12px; margin: 0;">
                        🔒 Direct telephone, email, and WhatsApp routing locked behind membership corridor.
                    </p>
                </div>
                <div class="paywall-actions">
                    <a href="/membership.html?plan=elite-corridor" class="btn-unlock-gold">
                        🔓 Unlock Buyer Contact ($999/yr)
                    </a>
                    <a href="/supplier-login.html" class="btn-login-unlock">
                        Member Sign In
                    </a>
                </div>
            </div>
        </article>

        <!-- TEASER RFQ 2: BASMATI RICE 1121 (UAE) -->
        <article class="rfq-card" data-category="rice">
            <div class="rfq-header">
                <div>
                    <h2 class="rfq-title">10,000 MT Traditional 1121 Steam Basmati Rice (XXL Grain)</h2>
                    <p style="color: #94a3b8; font-size: 13px;">Requirement Code: #APD-RFQ-261022-8331 • Published: Long-term Monthly Supply</p>
                </div>
                <div class="rfq-meta-badges">
                    <span class="badge-country">🇦🇪 UAE (DUBAI SUPPLY CORRIDOR)</span>
                    <span class="badge-urgent">ANNUAL CONTRACT</span>
                </div>
            </div>

            <!-- PUBLIC READABLE SPECS -->
            <div class="specs-grid">
                <div class="spec-item">
                    <span class="spec-label">Order Volume</span>
                    <span class="spec-val">10,000 MT (Split into Monthly Shipments)</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Port of Discharge</span>
                    <span class="spec-val">CIF - Jebel Ali Port, Dubai</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Grain Length & Purity</span>
                    <span class="spec-val">8.35mm AGL • 95% Pure • Moisture < 12.5%</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Packaging Spec</span>
                    <span class="spec-val">20kg / 25kg Non-Woven BOPP Bags</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Payment Security</span>
                    <span class="spec-val">Confirmed Bank L/C or Escrow Trade Settlement</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Required Certifications</span>
                    <span class="spec-val">APEDA, Phytosanitary & Halal Certified</span>
                </div>
            </div>

            <!-- GATED DATABASE LAYER -->
            <div class="gated-paywall">
                <div class="buyer-masked-info">
                    <div class="buyer-entity-name">
                        <span>🏢</span> Tier-1 Food Distribution Group LLC (Dubai)
                    </div>
                    <div class="blurred-contact">
                        +971 4 2XX XXXX | supply-chain@gulf-commodities.ae
                    </div>
                    <p style="color: #fca5a5; font-size: 12px; margin: 0;">
                        🔒 Direct buyer WhatsApp & procurement desk locked.
                    </p>
                </div>
                <div class="paywall-actions">
                    <a href="/membership.html?plan=elite-corridor" class="btn-unlock-gold">
                        🔓 Unlock Buyer Contact ($999/yr)
                    </a>
                    <a href="/supplier-login.html" class="btn-login-unlock">
                        Member Sign In
                    </a>
                </div>
            </div>
        </article>

        <!-- TEASER RFQ 3: REFINED SUNFLOWER OIL (BENIN) -->
        <article class="rfq-card" data-category="oil">
            <div class="rfq-header">
                <div>
                    <h2 class="rfq-title">50,000 MT Refined Sunflower Oil (Grade A Pure)</h2>
                    <p style="color: #94a3b8; font-size: 13px;">Requirement Code: #APD-RFQ-261022-8151 • Published: Government Strategic Reserve</p>
                </div>
                <div class="rfq-meta-badges">
                    <span class="badge-country">🇧🇯 BENIN (PORT COTONOU)</span>
                    <span class="badge-urgent">STRATEGIC TENDER</span>
                </div>
            </div>

            <!-- PUBLIC READABLE SPECS -->
            <div class="specs-grid">
                <div class="spec-item">
                    <span class="spec-label">Contract Quantity</span>
                    <span class="spec-val">50,000 Metric Tons (Annual Contract)</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Port of Delivery</span>
                    <span class="spec-val">CIF - Cotonou Port, Benin</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Quality Standard</span>
                    <span class="spec-val">100% Pure Refined, Non-GMO, FFA < 0.1%</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Packing Formats</span>
                    <span class="spec-val">Flexitanks (Bulk) & 1L/5L PET Bottles</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Payment Structure</span>
                    <span class="spec-val">100% Transferable L/C from Top-25 Global Bank</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Audit Standards</span>
                    <span class="spec-val">ISO 22000, HACCP, SGS Inspection</span>
                </div>
            </div>

            <!-- GATED DATABASE LAYER -->
            <div class="gated-paywall">
                <div class="buyer-masked-info">
                    <div class="buyer-entity-name">
                        <span>🏛️</span> National Food Security Board Consignee (Benin)
                    </div>
                    <div class="blurred-contact">
                        +229 21 XX XX XX | logistics@agro-national.bj
                    </div>
                    <p style="color: #fca5a5; font-size: 12px; margin: 0;">
                        🔒 Priority government tender. Unlocked instantly for Global Enterprise members.
                    </p>
                </div>
                <div class="paywall-actions">
                    <a href="/membership.html?plan=global-enterprise" class="btn-unlock-gold" style="background: linear-gradient(135deg, #f59e0b, #d97706);">
                        🏆 Global Enterprise Access ($2,499)
                    </a>
                    <a href="/supplier-login.html" class="btn-login-unlock">
                        Member Sign In
                    </a>
                </div>
            </div>
        </article>

        <!-- TEASER RFQ 4: NON-BASMATI RICE IR-64 (NIGERIA) -->
        <article class="rfq-card" data-category="rice">
            <div class="rfq-header">
                <div>
                    <h2 class="rfq-title">550 MT Non-Basmati IR-64 Parboiled Rice (5% Broken)</h2>
                    <p style="color: #94a3b8; font-size: 13px;">Requirement Code: #APD-RFQ-261022-7712 • Published: Immediate Spot Order</p>
                </div>
                <div class="rfq-meta-badges">
                    <span class="badge-country">🇳🇬 NIGERIA (PORT LAGOS)</span>
                    <span class="badge-urgent">READY SPOT</span>
                </div>
            </div>

            <div class="specs-grid">
                <div class="spec-item">
                    <span class="spec-label">Order Volume</span>
                    <span class="spec-val">550 MT (22 x 20ft Containers)</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Destination Port</span>
                    <span class="spec-val">CIF - Lagos Apapa Port, Nigeria</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Specification Grade</span>
                    <span class="spec-val">IR-64 Parboiled • 5% Broken Max • Sortex Clean</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Packaging Details</span>
                    <span class="spec-val">50kg Plain Yellow/White PP Bags</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Payment Terms</span>
                    <span class="spec-val">Irrevocable L/C at Sight / Escrow Advance</span>
                </div>
                <div class="spec-item">
                    <span class="spec-label">Inspection Agency</span>
                    <span class="spec-val">COTECNA / SGS Quality Inspection</span>
                </div>
            </div>

            <div class="gated-paywall">
                <div class="buyer-masked-info">
                    <div class="buyer-entity-name">
                        <span>🏢</span> Certified Commodity Importer & Wholesaler (Lagos)
                    </div>
                    <div class="blurred-contact">
                        +234 1 2XX XXXX | procurement@grainstrade-ng.com
                    </div>
                    <p style="color: #fca5a5; font-size: 12px; margin: 0;">
                        🔒 Direct phone and WhatsApp routing locked behind membership corridor.
                    </p>
                </div>
                <div class="paywall-actions">
                    <a href="/membership.html?plan=elite-corridor" class="btn-unlock-gold">
                        🔓 Unlock Buyer Contact ($999/yr)
                    </a>
                    <a href="/supplier-login.html" class="btn-login-unlock">
                        Member Sign In
                    </a>
                </div>
            </div>
        </article>

    </div>

    <!-- DYNAMIC FIREBASE FEED CONTAINER (APPENDS NEW SUBMISSIONS WITH THE SAME GATED STRUCTURE) -->
    <div id="dynamicFirebaseRfqs"></div>

    <!-- ESCROW TRADE SETTLEMENT NOTICE -->
    <div class="escrow-callout">
        <h3 style="color: var(--gold); font-size: 22px; margin-bottom: 10px;">
            🛡️ 100% Escrow Trade Settlement Protection
        </h3>
        <p style="color: #cbd5e1; font-size: 14px; max-width: 750px; margin: 0 auto 20px auto; line-height: 1.6;">
            All transactions initiated through the APD Global Trade portal are eligible for Razorpay & SWIFT Escrow Protection. Buyer funds are securely escrowed upon order confirmation and disbursed to the verified supplier only upon verification of shipping documentation (Bill of Lading, SGS Inspection, Certificate of Origin).
        </p>
        <div style="display: flex; justify-content: center; gap: 20px; flex-wrap: wrap;">
            <a href="/membership.html" style="background: var(--gold); color: #000; padding: 12px 28px; border-radius: 50px; font-weight: 800; font-size: 13px; text-decoration: none;">
                View Institutional Membership Plans
            </a>
            <a href="https://wa.me/919266418868?text=Hi%2C%20I%20want%20to%20learn%20more%20about%20APD%20Escrow%20Protection%20and%20Buyer%20RFQs." target="_blank" style="background: rgba(255,255,255,0.08); color: #fff; padding: 12px 24px; border-radius: 50px; font-weight: 700; font-size: 13px; text-decoration: none; border: 1px solid rgba(255,255,255,0.2);">
                💬 Contact Senior Trade Desk (WhatsApp)
            </a>
        </div>
    </div>

</div>

<!-- INTERACTIVE SCRIPTS -->
<script>
function filterRFQs(category) {
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');

    const cards = document.querySelectorAll('.rfq-card');
    cards.forEach(card => {
        if (category === 'all' || card.getAttribute('data-category') === category) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}
</script>

<script type="module">
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import {
  getFirestore, collection, query, where, orderBy, limit, getDocs
} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

const app = initializeApp({
  apiKey: "AIzaSyABA-KRY6bY7K2QZwLhQ2piHjQVLLceiGs",
  authDomain: "apd-globaltrade-prod.firebaseapp.com",
  projectId: "apd-globaltrade-prod"
});

const db = getFirestore(app);
const dynContainer = document.getElementById("dynamicFirebaseRfqs");

async function loadDynamicRFQs() {
    try {
        const snap = await getDocs(
            query(collection(db, "rfqs"), where("status", "==", "open"), limit(10))
        );
        if (!snap.empty) {
            let html = "";
            snap.forEach(d => {
                const r = d.data();
                html += `
                <article class="rfq-card" data-category="all">
                    <div class="rfq-header">
                        <div>
                            <h2 class="rfq-title">${r.product || "Global Commodity Requirement"}</h2>
                            <p style="color: #94a3b8; font-size: 13px;">Requirement Code: #${d.id.substring(0,8).toUpperCase()} • Verified Live RFQ</p>
                        </div>
                        <div class="rfq-meta-badges">
                            <span class="badge-country">${(r.deliveryPort || "GLOBAL CORRIDOR").toUpperCase()}</span>
                            <span class="badge-urgent">LIVE INQUIRY</span>
                        </div>
                    </div>
                    <div class="specs-grid">
                        <div class="spec-item">
                            <span class="spec-label">Order Quantity</span>
                            <span class="spec-val">${r.quantity || "As per container contract"}</span>
                        </div>
                        <div class="spec-item">
                            <span class="spec-label">Destination Port</span>
                            <span class="spec-val">${r.deliveryPort || "FOB / CIF Designated Port"}</span>
                        </div>
                        <div class="spec-item">
                            <span class="spec-label">Packaging Standard</span>
                            <span class="spec-val">${r.packaging || "Export Standard Containerized"}</span>
                        </div>
                        <div class="spec-item">
                            <span class="spec-label">Payment Security</span>
                            <span class="spec-val">100% Confirmed L/C or Escrow</span>
                        </div>
                    </div>
                    <div class="gated-paywall">
                        <div class="buyer-masked-info">
                            <div class="buyer-entity-name">
                                <span>🏢</span> Verified Corporate Importer (${r.deliveryPort || "International"})
                            </div>
                            <div class="blurred-contact">
                                +XX XXX XXX XXXX | trade@verified-procurement.corp
                            </div>
                            <p style="color: #fca5a5; font-size: 12px; margin: 0;">
                                🔒 Direct buyer WhatsApp & procurement desk locked.
                            </p>
                        </div>
                        <div class="paywall-actions">
                            <a href="/membership.html?plan=elite-corridor" class="btn-unlock-gold">
                                🔓 Unlock Buyer Contact ($999/yr)
                            </a>
                            <a href="/supplier-login.html" class="btn-login-unlock">
                                Member Sign In
                            </a>
                        </div>
                    </div>
                </article>
                `;
            });
            dynContainer.innerHTML = html;
        }
    } catch(e) {
        console.log("Dynamic RFQs loaded with static fallbacks.");
    }
}

loadDynamicRFQs();
</script>

</body>
</html>
'''

with codecs.open('public-rfqs.html', 'w', encoding='utf-8') as f:
    f.write(public_rfqs_html)

print("Created public-rfqs.html with complete SEO Teaser & Gated Paywall Architecture!")
