import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

franchise_html_code = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>FMCG Brand Distributorship & Franchise Allocation | APD Global Trade</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Secure exclusive FMCG distributorship and franchise rights for Bisleri, Amul, Mother Dairy, PepsiCo, Coca-Cola, Nestlé, ITC, and Britannia through APD Global Trade.">

  <!-- PWA Meta Tags -->
  <link rel="manifest" href="/manifest.json">
  <meta name="theme-color" content="#020617">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <meta name="apple-mobile-web-app-title" content="APD Trade">
  <link rel="apple-touch-icon" href="/assets/icons/icon-192.png">
  <link rel="icon" type="image/png" sizes="192x192" href="/assets/icons/icon-192.png">

  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800;900&family=Outfit:wght@400;500;600;700;800;900&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <script src="/assets/js/mobile-pwa.js" defer></script>

  <style>
    :root {
        --gold: #d4af37;
        --gold-bright: #facc15;
        --navy: #071427;
        --dark: #020617;
        --card-bg: #0b1526;
        --border: rgba(255, 255, 255, 0.08);
    }
    
    * {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
    }

    body {
        font-family: 'Inter', sans-serif;
        background: #060d1a;
        color: #e5e7eb;
        overflow-x: hidden;
        min-height: 100vh;
    }

    /* TOP INSTITUTIONAL BAR */
    .top-bar {
        background: #020617;
        border-bottom: 1px solid rgba(212,175,55,0.25);
        padding: 8px 5%;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 12px;
        color: #94a3b8;
        flex-wrap: wrap;
        gap: 8px;
    }
    .top-bar b {
        color: var(--gold);
    }

    /* HEADER */
    header {
        background: rgba(2, 6, 23, 0.95);
        padding: 14px 5%;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-bottom: 1px solid var(--border);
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

    nav {
        display: flex;
        align-items: center;
        gap: 20px;
    }

    nav a {
        color: #cbd5e1;
        text-decoration: none;
        font-size: 13.5px;
        font-weight: 600;
        transition: color 0.2s;
    }

    nav a:hover, nav a.active {
        color: var(--gold);
    }

    .btn-apply-head {
        background: linear-gradient(135deg, var(--gold), #b8860b);
        color: #000 !important;
        font-weight: 900 !important;
        padding: 8px 18px;
        border-radius: 50px;
        text-decoration: none;
        font-size: 12.5px !important;
    }

    /* HERO SECTION */
    .hero {
        padding: 60px 5% 45px 5%;
        text-align: center;
        background: radial-gradient(circle at 50% 0%, rgba(212,175,55,0.12) 0%, transparent 70%);
        border-bottom: 1px solid var(--border);
    }

    .hero-pill {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: rgba(212, 175, 55, 0.12);
        border: 1px solid var(--gold);
        color: var(--gold);
        font-size: 11px;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        padding: 6px 18px;
        border-radius: 50px;
        margin-bottom: 18px;
    }

    .hero h1 {
        font-family: 'Playfair Display', serif;
        font-size: 3rem;
        font-weight: 900;
        color: #fff;
        margin-bottom: 15px;
        line-height: 1.2;
    }

    .hero h1 span {
        color: var(--gold);
    }

    .hero p {
        max-width: 820px;
        margin: auto;
        font-size: 16px;
        color: #94a3b8;
        line-height: 1.7;
        margin-bottom: 30px;
    }

    /* STATS STRIP */
    .hero-stats {
        display: flex;
        justify-content: center;
        gap: 20px;
        flex-wrap: wrap;
        max-width: 900px;
        margin: 0 auto;
    }

    .stat-box {
        background: rgba(15, 23, 42, 0.8);
        border: 1px solid rgba(212, 175, 55, 0.3);
        border-radius: 12px;
        padding: 12px 20px;
        min-width: 180px;
    }

    .stat-num {
        font-family: 'Outfit', sans-serif;
        font-size: 22px;
        font-weight: 900;
        color: #fff;
    }

    .stat-label {
        font-size: 11.5px;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 2px;
    }

    /* CONTAINER */
    .container {
        max-width: 1200px;
        margin: 50px auto 80px auto;
        padding: 0 20px;
    }

    .section-header {
        text-align: center;
        margin-bottom: 45px;
    }

    .section-header h2 {
        font-family: 'Playfair Display', serif;
        font-size: 2.3rem;
        color: #fff;
        margin-bottom: 10px;
    }

    .section-header p {
        color: #94a3b8;
        font-size: 15px;
        max-width: 650px;
        margin: 0 auto;
    }

    /* FMCG BRAND GRID */
    .brands-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(270px, 1fr));
        gap: 25px;
        margin-bottom: 70px;
    }

    .brand-card {
        background: var(--card-bg);
        border: 1px solid var(--border);
        border-radius: 18px;
        padding: 24px;
        display: flex;
        flex-direction: column;
        transition: all 0.3s ease;
        position: relative;
    }

    .brand-card:hover {
        transform: translateY(-6px);
        border-color: rgba(212, 175, 55, 0.45);
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.5), 0 0 20px rgba(212, 175, 55, 0.15);
    }

    .brand-top {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 15px;
    }

    .brand-icon-box {
        width: 48px;
        height: 48px;
        border-radius: 12px;
        background: #020617;
        border: 1px solid rgba(212, 175, 55, 0.3);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 24px;
    }

    .brand-title {
        font-family: 'Outfit', sans-serif;
        font-size: 20px;
        font-weight: 800;
        color: #fff;
    }

    .brand-tag {
        font-size: 11px;
        color: #38bdf8;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    .brand-specs {
        background: rgba(2, 6, 23, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 12px 14px;
        margin-bottom: 16px;
        font-size: 12.5px;
        line-height: 1.8;
    }

    .spec-row {
        display: flex;
        justify-content: space-between;
    }

    .spec-key {
        color: #64748b;
    }

    .spec-val {
        color: #f1f5f9;
        font-weight: 700;
    }

    .brand-products {
        font-size: 12.5px;
        color: #94a3b8;
        line-height: 1.5;
        margin-bottom: 20px;
        flex-grow: 1;
    }

    .btn-select-brand {
        background: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(212, 175, 55, 0.4);
        color: var(--gold);
        font-weight: 800;
        font-size: 13px;
        padding: 10px 16px;
        border-radius: 50px;
        text-align: center;
        cursor: pointer;
        text-decoration: none;
        transition: all 0.2s;
    }

    .btn-select-brand:hover {
        background: var(--gold);
        color: #000;
    }

    /* STEP SWITCHER TABS */
    .step-switcher {
        display: flex;
        max-width: 650px;
        margin: 0 auto 35px auto;
        background: rgba(15, 23, 42, 0.9);
        border: 1px solid rgba(212, 175, 55, 0.3);
        border-radius: 50px;
        padding: 5px;
        gap: 6px;
    }

    .step-btn {
        flex: 1;
        padding: 12px 18px;
        border-radius: 50px;
        border: none;
        background: transparent;
        color: #94a3b8;
        font-weight: 700;
        font-size: 13.5px;
        cursor: pointer;
        transition: all 0.2s;
        text-align: center;
    }

    .step-btn.active {
        background: linear-gradient(135deg, var(--gold), #b8860b);
        color: #000;
        font-weight: 900;
    }

    /* APPLICATION & ALLOCATION PRICING SECTION */
    .allocation-box {
        background: #0f172a;
        border: 1px solid rgba(212, 175, 55, 0.35);
        border-radius: 24px;
        padding: 40px;
        max-width: 800px;
        margin: 0 auto 50px auto;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
    }

    .price-display-wrap {
        display: flex;
        align-items: baseline;
        gap: 12px;
        margin: 15px 0 20px 0;
        flex-wrap: wrap;
    }

    .old-price {
        font-size: 22px;
        color: #64748b;
        text-decoration: line-through;
        font-weight: 500;
    }

    .new-price {
        font-size: 44px;
        font-weight: 900;
        color: #4ade80;
        font-family: 'Outfit', sans-serif;
    }

    .price-period {
        font-size: 14px;
        color: #94a3b8;
    }

    .form-group {
        margin-bottom: 18px;
        text-align: left;
    }

    .form-group label {
        display: block;
        margin-bottom: 6px;
        color: #cbd5e1;
        font-size: 13px;
        font-weight: 600;
    }

    .form-control {
        width: 100%;
        padding: 12px 14px;
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.12);
        background: rgba(2, 6, 23, 0.7);
        color: #fff;
        font-size: 14px;
        outline: none;
        transition: border-color 0.2s;
    }

    .form-control:focus {
        border-color: var(--gold);
    }

    /* TERMS & CONDITIONS BOX */
    .terms-box {
        background: rgba(2, 6, 23, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 18px;
        font-size: 12.5px;
        color: #94a3b8;
        line-height: 1.7;
        margin: 20px 0;
        text-align: left;
        max-height: 220px;
        overflow-y: auto;
    }

    .terms-box b {
        color: #cbd5e1;
    }

    .btn-pay-now {
        background: linear-gradient(135deg, var(--gold), #b8860b);
        color: #000;
        font-weight: 900;
        font-size: 16px;
        padding: 16px;
        border-radius: 50px;
        border: none;
        width: 100%;
        cursor: pointer;
        box-shadow: 0 4px 20px rgba(212, 175, 55, 0.4);
        transition: transform 0.2s;
    }

    .btn-pay-now:hover {
        transform: scale(1.02);
    }

    /* ONBOARDING SUCCESS DOCKET */
    .success-docket {
        background: linear-gradient(135deg, rgba(15, 23, 42, 0.98), rgba(6, 13, 26, 0.98));
        border: 2px solid var(--gold);
        border-radius: 20px;
        padding: 35px 25px;
        text-align: center;
        max-width: 750px;
        margin: 0 auto;
        box-shadow: 0 0 35px rgba(212, 175, 55, 0.25);
    }

    /* RESPONSIVE */
    @media (max-width: 768px) {
        header {
            padding: 12px 4%;
        }
        nav {
            display: none !important;
        }
        .hero {
            padding: 35px 4% 30px 4%;
        }
        .hero h1 {
            font-size: 2rem;
        }
        .hero p {
            font-size: 14px;
        }
        .stat-box {
            min-width: 140px;
            padding: 10px;
        }
        .stat-num {
            font-size: 18px;
        }
        .allocation-box {
            padding: 24px 16px;
            border-radius: 18px;
        }
        .new-price {
            font-size: 34px;
        }
        .step-switcher {
            flex-direction: column;
            border-radius: 20px;
        }
        .step-btn {
            padding: 10px;
            font-size: 12.5px;
        }
    }
  </style>
</head>

<body>

  <!-- TOP INSTITUTIONAL BAR -->
  <div class="top-bar">
      <div>
          <span>🟢 <b>FMCG BRAND CORRIDOR</b> | Authorized Distributorship & Exclusive Territory Allocation Desk</span>
      </div>
      <div>
          <span>Corporate Verification SLA: <b>24-Hour Review</b> | 🔒 Escrow Protected</span>
      </div>
  </div>

  <!-- STICKY HEADER -->
  <header>
      <a href="/" class="logo-wrap">
          <div class="logo-badge">APD</div>
          <div class="logo-text">APD <span style="color:var(--gold);">Global</span> Trade</div>
      </a>
      <nav>
          <a href="/">Home</a>
          <a href="/public-rfqs.html">Live RFQs</a>
          <a href="/franchise.html" class="active">FMCG Distributorships</a>
          <a href="/suppliers.html">Suppliers</a>
          <a href="/membership.html">Membership</a>
          <a href="/contact.html">Contact</a>
          <a href="#bookingSection" class="btn-apply-head">Apply Now (₹21,000)</a>
      </nav>
  </header>

  <!-- HERO SECTION -->
  <section class="hero">
      <div class="hero-pill">
          🏛️ OFFICIAL BRAND ALLOCATION GATEWAY
      </div>
      <h1>Global Franchise & <span>FMCG Distributorship</span></h1>
      <p>
          Secure authorized distributorships, super-stockist rights, and exclusive pin-code territory allocation for India's leading consumer giants: Bisleri, Amul, Mother Dairy, PepsiCo, Coca-Cola, Nestlé, ITC, and Britannia. Complete end-to-end consulting, location viability checks, and direct corporate liaison.
      </p>

      <div class="hero-stats">
          <div class="stat-box">
              <div class="stat-num">8+ Top Brands</div>
              <div class="stat-label">Verified FMCG Corridors</div>
          </div>
          <div class="stat-box">
              <div class="stat-num">5,000+ Codes</div>
              <div class="stat-label">Territory Feasibility Audits</div>
          </div>
          <div class="stat-box">
              <div class="stat-num">8% – 18%</div>
              <div class="stat-label">High-Velocity ROI Margins</div>
          </div>
          <div class="stat-box">
              <div class="stat-num">₹21,000</div>
              <div class="stat-label">Full Allocation Service</div>
          </div>
      </div>
  </section>

  <!-- MAIN CONTAINER -->
  <div class="container">
      
      <!-- SECTION 1: TRADOLOGIE-INSPIRED FMCG BRAND DIRECTORY -->
      <div class="section-header">
          <span style="color:var(--gold); font-size:12px; font-weight:800; letter-spacing:1px; text-transform:uppercase;">
              ⭐ Authorized Brand Corridors
          </span>
          <h2>Explore Top FMCG Distributorships</h2>
          <p>
              Direct dealership and wholesale distribution models with verified space, fleet, and working capital requirements.
          </p>
      </div>

      <div class="brands-grid">
          
          <!-- 1. BISLERI -->
          <div class="brand-card" id="card-bisleri">
              <div class="brand-top">
                  <div class="brand-icon-box">💧</div>
                  <div>
                      <div class="brand-title">Bisleri</div>
                      <div class="brand-tag">Packaged Water & Beverages</div>
                  </div>
              </div>
              <div class="brand-specs">
                  <div class="spec-row"><span class="spec-key">Investment:</span><span class="spec-val">₹5L – ₹15L</span></div>
                  <div class="spec-row"><span class="spec-key">Godown Space:</span><span class="spec-val">1,500 – 2,000 sq.ft.</span></div>
                  <div class="spec-row"><span class="spec-key">Delivery Fleet:</span><span class="spec-val">1–2 Trucks (Tata Ace)</span></div>
                  <div class="spec-row"><span class="spec-key">Profit Margin:</span><span class="spec-val" style="color:#4ade80;">10% – 15%</span></div>
              </div>
              <div class="brand-products">
                  <b>Key Lines:</b> 250ml/500ml/1L/2L bottles, 20L bulk water jars, Vedica Himalayan natural spring water, Limonata, Club Soda.
              </div>
              <button class="btn-select-brand" onclick="selectBrandForApplication('Bisleri')">
                  Apply for Bisleri Distributorship →
              </button>
          </div>

          <!-- 2. AMUL -->
          <div class="brand-card" id="card-amul">
              <div class="brand-top">
                  <div class="brand-icon-box">🥛</div>
                  <div>
                      <div class="brand-title">Amul</div>
                      <div class="brand-tag">Dairy & Ice Cream Giant</div>
                  </div>
              </div>
              <div class="brand-specs">
                  <div class="spec-row"><span class="spec-key">Investment:</span><span class="spec-val">₹3L – ₹10L</span></div>
                  <div class="spec-row"><span class="spec-key">Required Space:</span><span class="spec-val">300 – 1,200 sq.ft.</span></div>
                  <div class="spec-row"><span class="spec-key">Infrastructure:</span><span class="spec-val">Deep Freezers / Cold Room</span></div>
                  <div class="spec-row"><span class="spec-key">Profit Margin:</span><span class="spec-val" style="color:#4ade80;">8% – 18%</span></div>
              </div>
              <div class="brand-products">
                  <b>Key Lines:</b> Fresh Pouch Milk, Amul Butter, Processed Cheese, Ice Cream tubs/cones, Ghee, Paneer, Chocolates, Shakes.
              </div>
              <button class="btn-select-brand" onclick="selectBrandForApplication('Amul')">
                  Apply for Amul Dealership →
              </button>
          </div>

          <!-- 3. MOTHER DAIRY -->
          <div class="brand-card" id="card-mother-dairy">
              <div class="brand-top">
                  <div class="brand-icon-box">🍦</div>
                  <div>
                      <div class="brand-title">Mother Dairy</div>
                      <div class="brand-tag">Dairy & Safal Consumer Foods</div>
                  </div>
              </div>
              <div class="brand-specs">
                  <div class="spec-row"><span class="spec-key">Investment:</span><span class="spec-val">₹4L – ₹12L</span></div>
                  <div class="spec-row"><span class="spec-key">Required Space:</span><span class="spec-val">500 – 1,500 sq.ft.</span></div>
                  <div class="spec-row"><span class="spec-key">Cold Chain:</span><span class="spec-val">Insulated Storage</span></div>
                  <div class="spec-row"><span class="spec-key">Profit Margin:</span><span class="spec-val" style="color:#4ade80;">9% – 16%</span></div>
              </div>
              <div class="brand-products">
                  <b>Key Lines:</b> Full Cream/Toned Milk, Ice Creams, Safal Frozen Green Peas/Sweet Corn/Veggies, Dhara Edible Oils, Fruit Juices.
              </div>
              <button class="btn-select-brand" onclick="selectBrandForApplication('Mother Dairy')">
                  Apply for Mother Dairy Agency →
              </button>
          </div>

          <!-- 4. PEPSICO -->
          <div class="brand-card" id="card-pepsico">
              <div class="brand-top">
                  <div class="brand-icon-box">🥤</div>
                  <div>
                      <div class="brand-title">PepsiCo</div>
                      <div class="brand-tag">Beverages & Snack Foods</div>
                  </div>
              </div>
              <div class="brand-specs">
                  <div class="spec-row"><span class="spec-key">Investment:</span><span class="spec-val">₹6L – ₹18L</span></div>
                  <div class="spec-row"><span class="spec-key">Godown Space:</span><span class="spec-val">1,200 – 2,500 sq.ft.</span></div>
                  <div class="spec-row"><span class="spec-key">Distribution:</span><span class="spec-val">Daily Retail Route Fleet</span></div>
                  <div class="spec-row"><span class="spec-key">Profit Margin:</span><span class="spec-val" style="color:#4ade80;">10% – 18%</span></div>
              </div>
              <div class="brand-products">
                  <b>Key Lines:</b> Pepsi, Mountain Dew, 7UP, Mirinda, Sting Energy Drink, Lay's Potato Chips, Kurkure, Tropicana 100%, Doritos.
              </div>
              <button class="btn-select-brand" onclick="selectBrandForApplication('PepsiCo')">
                  Apply for PepsiCo Distributorship →
              </button>
          </div>

          <!-- 5. COCA-COLA -->
          <div class="brand-card" id="card-coca-cola">
              <div class="brand-top">
                  <div class="brand-icon-box">🥤</div>
                  <div>
                      <div class="brand-title">Coca-Cola</div>
                      <div class="brand-tag">Global Beverage Corporation</div>
                  </div>
              </div>
              <div class="brand-specs">
                  <div class="spec-row"><span class="spec-key">Investment:</span><span class="spec-val">₹6L – ₹18L</span></div>
                  <div class="spec-row"><span class="spec-key">Godown Space:</span><span class="spec-val">1,200 – 2,500 sq.ft.</span></div>
                  <div class="spec-row"><span class="spec-key">Delivery Model:</span><span class="spec-val">Direct Store Delivery (DSD)</span></div>
                  <div class="spec-row"><span class="spec-key">Profit Margin:</span><span class="spec-val" style="color:#4ade80;">10% – 17%</span></div>
              </div>
              <div class="brand-products">
                  <b>Key Lines:</b> Coca-Cola, Thums Up, Sprite, Fanta, Limca, Maaza Mango Drink, Kinley Packaged Drinking Water, Minute Maid.
              </div>
              <button class="btn-select-brand" onclick="selectBrandForApplication('Coca-Cola')">
                  Apply for Coca-Cola Dealership →
              </button>
          </div>

          <!-- 6. NESTLE -->
          <div class="brand-card" id="card-nestle">
              <div class="brand-top">
                  <div class="brand-icon-box">🍜</div>
                  <div>
                      <div class="brand-title">Nestlé</div>
                      <div class="brand-tag">Packaged Food & Nutrition</div>
                  </div>
              </div>
              <div class="brand-specs">
                  <div class="spec-row"><span class="spec-key">Investment:</span><span class="spec-val">₹5L – ₹16L</span></div>
                  <div class="spec-row"><span class="spec-key">Godown Space:</span><span class="spec-val">1,000 – 2,000 sq.ft.</span></div>
                  <div class="spec-row"><span class="spec-key">Channel:</span><span class="spec-val">Super-Stockist / General Trade</span></div>
                  <div class="spec-row"><span class="spec-key">Profit Margin:</span><span class="spec-val" style="color:#4ade80;">8% – 14%</span></div>
              </div>
              <div class="brand-products">
                  <b>Key Lines:</b> Maggi 2-Minute Noodles & Sauces, Nescafé Instant Coffee, KitKat, Munch, Everyday Dairy Whitener, Cerelac.
              </div>
              <button class="btn-select-brand" onclick="selectBrandForApplication('Nestlé')">
                  Apply for Nestlé Super-Stockist →
              </button>
          </div>

          <!-- 7. ITC CONSUMER -->
          <div class="brand-card" id="card-itc">
              <div class="brand-top">
                  <div class="brand-icon-box">🌾</div>
                  <div>
                      <div class="brand-title">ITC Consumer</div>
                      <div class="brand-tag">Staples, Snacks & Personal Care</div>
                  </div>
              </div>
              <div class="brand-specs">
                  <div class="spec-row"><span class="spec-key">Investment:</span><span class="spec-val">₹5L – ₹15L</span></div>
                  <div class="spec-row"><span class="spec-key">Godown Space:</span><span class="spec-val">1,000 – 2,000 sq.ft.</span></div>
                  <div class="spec-row"><span class="spec-key">Network:</span><span class="spec-val">Wholesale & Modern Retail Hub</span></div>
                  <div class="spec-row"><span class="spec-key">Profit Margin:</span><span class="spec-val" style="color:#4ade80;">8% – 15%</span></div>
              </div>
              <div class="brand-products">
                  <b>Key Lines:</b> Aashirvaad Atta, Ghee & Spices, Sunfeast Biscuits, Bingo! Chips, YiPPee! Instant Noodles, Savlon Hygiene.
              </div>
              <button class="btn-select-brand" onclick="selectBrandForApplication('ITC Consumer')">
                  Apply for ITC Distributorship →
              </button>
          </div>

          <!-- 8. BRITANNIA & PARLE -->
          <div class="brand-card" id="card-britannia">
              <div class="brand-top">
                  <div class="brand-icon-box">🍪</div>
                  <div>
                      <div class="brand-title">Britannia & Parle</div>
                      <div class="brand-tag">High-Velocity Biscuits & Foods</div>
                  </div>
              </div>
              <div class="brand-specs">
                  <div class="spec-row"><span class="spec-key">Investment:</span><span class="spec-val">₹4L – ₹12L</span></div>
                  <div class="spec-row"><span class="spec-key">Godown Space:</span><span class="spec-val">800 – 1,500 sq.ft.</span></div>
                  <div class="spec-row"><span class="spec-key">Velocity:</span><span class="spec-val">Daily Turnaround Distribution</span></div>
                  <div class="spec-row"><span class="spec-key">Profit Margin:</span><span class="spec-val" style="color:#4ade80;">7% – 14%</span></div>
              </div>
              <div class="brand-products">
                  <b>Key Lines:</b> Good Day, Marie Gold, Bourbon, Milk Bikis, Winkin Cow, Parle-G, Monaco, Krackjack, Hide & Seek, Rusk.
              </div>
              <button class="btn-select-brand" onclick="selectBrandForApplication('Britannia')">
                  Apply for Britannia / Parle Agency →
              </button>
          </div>

      </div>

      <!-- SECTION 2: APPLICATION & PAYMENT TABS -->
      <div id="bookingSection" style="scroll-margin-top: 100px;">
          
          <div class="step-switcher">
              <button id="btnStep1" class="step-btn active" onclick="switchStep(1)">
                  💳 Step 1: Pay ₹21,000 Allocation Fee
              </button>
              <button id="btnStep2" class="step-btn" onclick="switchStep(2)">
                  📝 Step 2: Legal Agreement Form (Post-Payment)
              </button>
          </div>

          <!-- VIEW 1: BOOKING & PAYMENT (₹21,000) -->
          <div id="viewStep1" class="allocation-box">
              
              <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
                  <span style="background: rgba(212,175,55,0.15); border: 1px solid var(--gold); color: var(--gold); padding: 5px 15px; border-radius: 50px; font-size: 11px; font-weight: 800; text-transform: uppercase;">
                      🏛️ Corporate Allocation Service
                  </span>
                  <span style="color: #4ade80; font-size: 12px; font-weight: 700;">
                      🔒 100% Escrow & Compliance Protected
                  </span>
              </div>

              <h3 style="font-family:'Playfair Display', serif; font-size: 28px; color: #fff; margin-top: 15px; margin-bottom: 5px;">
                  Franchise & FMCG Allocation Consulting
              </h3>
              <p style="color: #94a3b8; font-size: 14px;">
                  Complete end-to-end territory feasibility, corporate documentation, and regional brand management liaison.
              </p>

              <div class="price-display-wrap">
                  <span class="old-price">₹49,000</span>
                  <span class="new-price">₹21,000</span>
                  <span class="price-period">One-Time Allocation & Verification Charge (Inclusive of GST)</span>
              </div>

              <div style="background: rgba(2, 6, 23, 0.7); border: 1px solid rgba(255, 255, 255, 0.08); border-radius: 12px; padding: 18px; margin-bottom: 25px;">
                  <h4 style="color: var(--gold); font-size: 14px; margin-bottom: 10px;">Your ₹21,000 Service Deliverable Includes:</h4>
                  <ul style="list-style: none; padding: 0; line-height: 2; font-size: 13.5px; color: #cbd5e1;">
                      <li>✅ <b>Pin-Code Feasibility & Demand Audit:</b> Verification of territory vacancy with brand sales teams.</li>
                      <li>✅ <b>Corporate File Preparation:</b> Drafting of business docket, MSME compliance, and financial files.</li>
                      <li>✅ <b>Direct ASM Liaison:</b> Formal meeting routing with the Area Sales Manager for physical audit.</li>
                      <li>✅ <b>Warehouse & Fleet Advisory:</b> Setup guidance for pallet racking, cold-chains, and delivery logistics.</li>
                      <li>✅ <b>Immediate Access to Legal Onboarding Agreement Form</b> with complete terms & conditions.</li>
                  </ul>
              </div>

              <!-- PRELIMINARY FORM -->
              <form id="prelimForm" onsubmit="handleInitialBooking(event)">
                  
                  <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px;">
                      
                      <div class="form-group">
                          <label>Applicant Full Name *</label>
                          <input type="text" id="p_name" class="form-control" required placeholder="e.g. Rajesh Kumar Sharma">
                      </div>

                      <div class="form-group">
                          <label>WhatsApp Number (with +91) *</label>
                          <input type="text" id="p_whatsapp" class="form-control" required placeholder="+91 9876543210" pattern="^\\+.*" title="Must include country code starting with +">
                      </div>

                      <div class="form-group">
                          <label>Target FMCG Brand *</label>
                          <select id="p_brand" class="form-control" required>
                              <option value="">Select FMCG Brand</option>
                              <option value="Bisleri">Bisleri (Packaged Water & Beverages)</option>
                              <option value="Amul">Amul (Dairy & Ice Creams)</option>
                              <option value="Mother Dairy">Mother Dairy (Dairy, Ice Cream & Safal)</option>
                              <option value="PepsiCo">PepsiCo (Pepsi, Mountain Dew, Lay's, Kurkure)</option>
                              <option value="Coca-Cola">Coca-Cola (Coke, Thums Up, Sprite, Maaza)</option>
                              <option value="Nestlé">Nestlé (Maggi, Nescafé, KitKat)</option>
                              <option value="ITC Consumer">ITC Consumer (Aashirvaad, Sunfeast, Bingo)</option>
                              <option value="Britannia">Britannia & Parle (Biscuits & Foods)</option>
                              <option value="Other FMCG">Other FMCG / General Super-Stockist</option>
                          </select>
                      </div>

                      <div class="form-group">
                          <label>Distributorship Format *</label>
                          <select id="p_format" class="form-control" required>
                              <option value="Exclusive Territory Distributorship">Exclusive Territory Distributorship</option>
                              <option value="Wholesale Super-Stockist Hub">Wholesale Super-Stockist Hub</option>
                              <option value="Exclusive Brand Retail Parlour / Kiosk">Exclusive Brand Retail Parlour / Kiosk</option>
                              <option value="Master Regional Franchise">Master Regional Franchise</option>
                          </select>
                      </div>

                      <div class="form-group" style="grid-column: 1 / -1;">
                          <label>Proposed City, State & Target Pin Code(s) *</label>
                          <input type="text" id="p_location" class="form-control" required placeholder="e.g. Jaipur, Rajasthan — 302001, 302015">
                      </div>

                  </div>

                  <!-- TERMS ACCORDION SUMMARY -->
                  <div class="terms-box">
                      <b>Summary Terms & Conditions:</b><br>
                      1. <b>Facilitation Role:</b> APD Global Trade provides professional consulting, territory vacancy screening, and direct corporate liaison. Final commercial allotment is governed by the principal brand's regional policies and warehouse audit.<br>
                      2. <b>Security Deposits:</b> The ₹21,000 fee covers APD's institutional application and viability audit. Any direct security deposits (e.g. ₹1L–₹3L) are payable solely to the brand company upon formal allotment.<br>
                      3. <b>Alternative Allocation:</b> In case your primary brand preference is saturated in your selected pin-code, APD will facilitate an equivalent alternative top-tier FMCG brand without additional consulting charges.<br>
                      4. <b>Post-Payment Unlocking:</b> Once payment is submitted, the applicant is immediately routed to the legally binding full Onboarding Agreement Form with complete contractual clauses.
                  </div>

                  <div style="margin-bottom: 25px; text-align: left;">
                      <label style="display: flex; align-items: flex-start; gap: 10px; cursor: pointer;">
                          <input type="checkbox" id="p_agree" required style="margin-top: 4px; width: 18px; height: 18px; cursor: pointer;">
                          <span style="font-size: 13px; color: #cbd5e1; line-height: 1.5;">
                              I agree to the Terms & Conditions and understand that ₹21,000 is the institutional allocation charge. Once paid, I will access the complete legal onboarding agreement form.
                          </span>
                      </label>
                  </div>

                  <!-- PAYMENT ACTION BUTTONS -->
                  <button type="submit" id="btnPayBooking" class="btn-pay-now">
                      PROCEED TO PAY ₹21,000 VIA PHONEPE / UPI →
                  </button>

                  <div style="display:flex; justify-content:center; gap: 15px; margin-top: 15px; flex-wrap: wrap;">
                      <button type="button" onclick="showManualUPI()" style="background:transparent; border:1px solid rgba(212,175,55,0.4); color:var(--gold); font-size:12px; font-weight:700; padding:8px 16px; border-radius:30px; cursor:pointer;">
                          📱 View BHIM / UPI QR (Scan & Pay ₹21,000)
                      </button>
                      <button type="button" onclick="switchStep(2)" style="background:transparent; border:none; color:#38bdf8; font-size:12px; font-weight:700; text-decoration:underline; cursor:pointer;">
                          Already Paid? Complete Step 2 Agreement Form ➔
                      </button>
                  </div>

                  <div id="bookingError" style="color: #ef4444; margin-top: 15px; font-size: 13.5px; display: none; text-align: center;"></div>
              </form>

              <!-- MANUAL UPI QR MODAL -->
              <div id="manualUpiModal" style="display:none; margin-top:30px; background:rgba(2,6,23,0.9); border:1px solid var(--gold); border-radius:16px; padding:25px; text-align:center;">
                  <h4 style="color:var(--gold); font-size:18px; margin-bottom:8px;">Scan & Pay ₹21,000 via any UPI App</h4>
                  <p style="font-size:12.5px; color:#94a3b8; margin-bottom:15px;">Google Pay • PhonePe • Paytm • BHIM • Cred</p>
                  <div style="background:white; padding:12px; display:inline-block; border-radius:12px; border:2px solid var(--gold);">
                      <img src="/assets/img/payment_qr.jpg" alt="APD UPI QR" style="width:220px; height:auto; display:block;">
                  </div>
                  <div style="margin-top:15px; font-size:13px; color:#cbd5e1;">
                      <b>Beneficiary: APD GLOBAL TRADE</b><br>
                      After payment, keep your UTR / Transaction ID ready and click <b>"Step 2: Legal Agreement Form"</b> above to complete your legal application!
                  </div>
                  <button type="button" onclick="document.getElementById('manualUpiModal').style.display='none'" style="margin-top:15px; background:rgba(255,255,255,0.1); border:none; color:#fff; padding:6px 16px; border-radius:20px; cursor:pointer; font-size:12px;">Close QR</button>
              </div>

          </div>

          <!-- VIEW 2: POST-PAYMENT LEGAL ONBOARDING AGREEMENT FORM -->
          <div id="viewStep2" class="allocation-box" style="display: none;">
              
              <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; border-bottom:1px solid rgba(255,255,255,0.08); padding-bottom:15px; margin-bottom:25px;">
                  <div>
                      <span style="background: rgba(34,197,94,0.15); border: 1px solid #22c55e; color: #4ade80; padding: 4px 12px; border-radius: 50px; font-size: 11px; font-weight: 800; text-transform: uppercase;">
                          ✅ Post-Payment Legal Agreement
                      </span>
                      <h3 style="font-family:'Playfair Display', serif; font-size: 24px; color: #fff; margin-top: 8px;">
                          FMCG Distributorship & Franchise Allocation Legal Docket
                      </h3>
                  </div>
                  <div style="font-size: 12px; color: #94a3b8;">
                      Docket Ref: <b style="color:var(--gold);">APD-FMCG-2026-FORM</b>
                  </div>
              </div>

              <!-- FULL CONTRACTUAL TERMS & CONDITIONS -->
              <div style="background: rgba(2, 6, 23, 0.85); border: 1px solid rgba(212, 175, 55, 0.3); border-radius: 14px; padding: 22px; margin-bottom: 30px; text-align: left;">
                  <h4 style="color: var(--gold); font-size: 15px; margin-bottom: 12px; display:flex; align-items:center; gap:8px;">
                      📜 Master Legal Terms & Conditions of Distributorship Allocation
                  </h4>
                  <div style="font-size: 12.5px; color: #cbd5e1; line-height: 1.8; max-height: 280px; overflow-y: auto; padding-right: 10px;">
                      <p><b>Clause 1 (Scope of Corporate Facilitation):</b> APD GLOBAL TRADE (The Facilitator) agrees to provide specialized consulting, location viability audits, corporate file preparation, and direct liaison with the regional Area Sales Manager (ASM) and Trade Executives of the designated FMCG Brand.</p>
                      
                      <p><b>Clause 2 (Exclusive Territory Allocation):</b> Territory allocation is conducted based on vacant commercial pin codes and designated retail clustering. The Principal Brand maintains exclusive authority to sanction territory borders in accordance with national non-compete distribution distance buffers.</p>
                      
                      <p><b>Clause 3 (Principal Security Deposit & Inventory):</b> The ₹21,000 consideration paid to APD Global Trade constitutes an institutional allocation and due-diligence consulting fee. Security deposits required by the brand (typically ₹1,00,000 to ₹3,00,000) and initial inventory purchases remain payable directly to the principal brand upon formal sanction.</p>
                      
                      <p><b>Clause 4 (Alternative Category Allocation Guarantee):</b> In the event that the applicant's primary requested brand is saturated in the designated pin codes, APD Global Trade guarantees facilitation and allocation assistance with an equivalent tier-one FMCG brand within the same product vertical (e.g., Coca-Cola for PepsiCo, Mother Dairy for Amul) without any additional fee.</p>
                      
                      <p><b>Clause 5 (Mandatory Infrastructure & Due Diligence):</b> The applicant represents and warrants that they possess or will establish: (a) Commercial warehouse space adhering to brand guidelines (1,000–2,000 sq.ft.), (b) Active GSTIN and FSSAI licenses, (c) Requisite delivery vehicles for local retail coverage.</p>
                      
                      <p><b>Clause 6 (Non-Refundable Allocation Fee):</b> The ₹21,000 consulting fee is non-refundable once territory research, documentation preparation, and ASM corporate liaison procedures have commenced.</p>
                  </div>
              </div>

              <!-- FULL ONBOARDING FORM -->
              <form id="onboardingForm" onsubmit="handleOnboardingSubmit(event)">
                  
                  <h4 style="color: #fff; font-size: 16px; margin-bottom: 15px; text-align: left; border-bottom: 1px solid rgba(255,255,255,0.06); padding-bottom: 8px;">
                      1. Entity & Statutory Identification
                  </h4>

                  <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; margin-bottom: 25px;">
                      
                      <div class="form-group">
                          <label>Registered Business / Firm Name *</label>
                          <input type="text" id="o_firm" class="form-control" required placeholder="e.g. Sharma FMCG Enterprises">
                      </div>

                      <div class="form-group">
                          <label>Constitution of Firm *</label>
                          <select id="o_constitution" class="form-control" required>
                              <option value="Sole Proprietorship">Sole Proprietorship</option>
                              <option value="Partnership Firm">Partnership Firm</option>
                              <option value="Private Limited Company">Private Limited Company</option>
                              <option value="Limited Liability Partnership (LLP)">Limited Liability Partnership (LLP)</option>
                              <option value="Individual (New Setup)">Individual (New Setup)</option>
                          </select>
                      </div>

                      <div class="form-group">
                          <label>GST Number (GSTIN) *</label>
                          <input type="text" id="o_gst" class="form-control" required placeholder="15-digit GSTIN or 'Applied For'" pattern=".{10,15}">
                      </div>

                      <div class="form-group">
                          <label>Permanent Account Number (PAN) *</label>
                          <input type="text" id="o_pan" class="form-control" required placeholder="10-digit PAN Number" pattern="[A-Z0-9]{10}">
                      </div>

                  </div>

                  <h4 style="color: #fff; font-size: 16px; margin-bottom: 15px; text-align: left; border-bottom: 1px solid rgba(255,255,255,0.06); padding-bottom: 8px;">
                      2. Primary Signatory & Infrastructure
                  </h4>

                  <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; margin-bottom: 25px;">
                      
                      <div class="form-group">
                          <label>Authorized Signatory Name *</label>
                          <input type="text" id="o_signatory" class="form-control" required placeholder="Full Name as on Aadhaar">
                      </div>

                      <div class="form-group">
                          <label>WhatsApp / Mobile Number *</label>
                          <input type="text" id="o_mobile" class="form-control" required placeholder="+91 9876543210">
                      </div>

                      <div class="form-group">
                          <label>Commercial Warehouse Area (Sq. Ft.) *</label>
                          <input type="number" id="o_sqft" class="form-control" required placeholder="e.g. 1500" min="200">
                      </div>

                      <div class="form-group">
                          <label>Warehouse Ownership *</label>
                          <select id="o_ownership" class="form-control" required>
                              <option value="Owned Property">Owned Property</option>
                              <option value="Rented / Leased Agreement">Rented / Leased Agreement</option>
                              <option value="To be Rented Post Approval">To be Rented Post Approval</option>
                          </select>
                      </div>

                      <div class="form-group" style="grid-column: 1 / -1;">
                          <label>Complete Commercial Warehouse Address *</label>
                          <textarea id="o_warehouse_addr" class="form-control" rows="2" required placeholder="Plot / Godown Number, Industrial Area / Street, City, State"></textarea>
                      </div>

                      <div class="form-group">
                          <label>Target Pin Code(s) for Exclusivity *</label>
                          <input type="text" id="o_pincodes" class="form-control" required placeholder="e.g. 302001, 302004, 302015">
                      </div>

                      <div class="form-group">
                          <label>Available Delivery Vehicles *</label>
                          <select id="o_vehicles" class="form-control" required>
                              <option value="1 Light Commercial Vehicle (Tata Ace / Bolero)">1 Vehicle (Tata Ace / Bolero)</option>
                              <option value="2 Commercial Vehicles">2 Commercial Vehicles</option>
                              <option value="3+ Commercial Fleet">3+ Commercial Fleet</option>
                              <option value="Three Wheeler (Piaggio / Bajaj)">Three Wheeler Commercial</option>
                              <option value="Will Purchase / Lease Post Approval">Will Purchase / Lease Post Approval</option>
                          </select>
                      </div>

                  </div>

                  <h4 style="color: #fff; font-size: 16px; margin-bottom: 15px; text-align: left; border-bottom: 1px solid rgba(255,255,255,0.06); padding-bottom: 8px;">
                      3. Fee Settlement & Legal Declaration
                  </h4>

                  <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; margin-bottom: 25px;">
                      
                      <div class="form-group">
                          <label>Payment Mode / Gateway *</label>
                          <select id="o_paymode" class="form-control" required>
                              <option value="PhonePe Online Gateway">PhonePe Online Gateway</option>
                              <option value="Razorpay Online Gateway">Razorpay Online Gateway</option>
                              <option value="UPI / QR Direct Transfer">UPI / QR Direct Transfer</option>
                              <option value="Bank NEFT / RTGS">Bank NEFT / RTGS</option>
                          </select>
                      </div>

                      <div class="form-group">
                          <label>Payment Reference / UTR Number *</label>
                          <input type="text" id="o_utr" class="form-control" required placeholder="12-digit UTR or Order ID">
                      </div>

                      <div class="form-group" style="grid-column: 1 / -1;">
                          <label>Digital Signature (Type Full Legal Name) *</label>
                          <input type="text" id="o_signature" class="form-control" required placeholder="Type your full legal name as digital endorsement">
                      </div>

                  </div>

                  <div style="margin-bottom: 25px; text-align: left;">
                      <label style="display: flex; align-items: flex-start; gap: 10px; cursor: pointer;">
                          <input type="checkbox" id="o_legal_agree" required style="margin-top: 4px; width: 18px; height: 18px; cursor: pointer;">
                          <span style="font-size: 13px; color: #cbd5e1; line-height: 1.5;">
                              <b>I solemnly declare</b> that all representations made herein are accurate. I have read, understood, and accept all Master Legal Terms & Conditions of the APD Global Trade FMCG Distributorship & Franchise Allocation Program.
                          </span>
                      </label>
                  </div>

                  <button type="submit" id="btnSubmitDocket" class="btn-pay-now" style="background: linear-gradient(135deg, #22c55e, #15803d); color: white;">
                      SUBMIT LEGAL ONBOARDING DOCKET & ALLOCATION FILE
                  </button>
                  <div id="docketError" style="color: #ef4444; margin-top: 15px; font-size: 13.5px; display: none; text-align: center;"></div>
              </form>

              <!-- SUCCESS CONFIRMATION CONTAINER -->
              <div id="docketSuccessView" style="display: none; margin-top: 25px;">
                  <div class="success-docket">
                      <div style="font-size: 42px; margin-bottom: 10px;">🎉</div>
                      <h3 style="color: var(--gold); font-family: 'Playfair Display', serif; font-size: 26px; margin-bottom: 8px;">
                          Application Docket Successfully Lodged!
                      </h3>
                      <p style="color: #cbd5e1; font-size: 14px; margin-bottom: 20px;">
                          Your legal agreement and FMCG distributorship application have been registered under Reference ID:
                      </p>
                      <div style="background: rgba(2,6,23,0.8); border: 1px dashed var(--gold); padding: 12px; border-radius: 10px; font-size: 22px; font-weight: 900; color: #4ade80; font-family: monospace; margin-bottom: 25px;" id="dispRefId">
                          APD-FMCG-2026-XXXX
                      </div>
                      <p style="color: #94a3b8; font-size: 13px; line-height: 1.6; margin-bottom: 25px;">
                          Our Senior Institutional Trade Officer and Area Liaison Desk have been notified. A copy of your verified docket has been queued for Area Sales Manager (ASM) territory inspection.
                      </p>
                      <a id="btnWhatsappDesk" href="#" target="_blank" class="btn-pay-now" style="display:inline-block; text-decoration:none; background:#22c55e; color:#fff; width:auto; padding:12px 30px;">
                          💬 Connect with Senior Allotment Officer on WhatsApp →
                      </a>
                  </div>
              </div>

          </div>

      </div>

  </div>

  <!-- FOOTER -->
  <footer style="background: #020617; padding: 50px 8% 40px; border-top: 1px solid rgba(255,255,255,0.05); color: #94a3b8; text-align: left;">
      <div style="max-width: 1200px; margin: 0 auto; display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 30px;">
          <div>
              <h4 style="color: white; margin-bottom: 15px; font-size: 13px; text-transform: uppercase;">Corporate Identity</h4>
              <p style="font-size: 12.5px; line-height: 1.8; color: #cbd5e1;">
                  <b>APD GLOBAL TRADE</b><br>
                  GSTIN: 08ATLPC3583G1ZL<br>
                  IEC Code: ATLPC3583G<br>
                  Reg. Office: Jaipur, Rajasthan, India
              </p>
          </div>
          <div>
              <h4 style="color: white; margin-bottom: 15px; font-size: 13px; text-transform: uppercase;">FMCG Corridors</h4>
              <p style="font-size: 12.5px; line-height: 1.8; color: #cbd5e1;">
                  Bisleri • Amul • Mother Dairy • PepsiCo • Coca-Cola • Nestlé • ITC • Britannia • Parle
              </p>
          </div>
          <div>
              <h4 style="color: white; margin-bottom: 15px; font-size: 13px; text-transform: uppercase;">Direct Trade Desk</h4>
              <p style="font-size: 12.5px; line-height: 1.8; color: #cbd5e1;">
                  WhatsApp Desk: +91 92664 18868<br>
                  Support SLA: 24-Hour Verified Turnaround<br>
                  Institutional Settlement Protected
              </p>
          </div>
      </div>
      <div style="max-width: 1200px; margin: 30px auto 0; padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.05); font-size: 11.5px; color: #64748b; line-height: 1.6;">
          <b>Legal Governance Disclaimer:</b> APD GLOBAL TRADE provides professional trade matchmaking, market feasibility, and corporate allocation consulting. Allocation of brand dealerships and distributorships remains subject to principal company internal vacancy audits and territory due diligence.
      </div>
  </footer>

  <!-- JAVASCRIPT LOGIC & FIREBASE -->
  <script type="module">
    import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.2/firebase-app.js";
    import { getFirestore, collection, addDoc, serverTimestamp } from "https://www.gstatic.com/firebasejs/10.7.2/firebase-firestore.js";

    const firebaseConfig = {
      apiKey: "AIzaSyABA-KRY6bY7K2QZwLhQ2piHjQVLLceiGs",
      authDomain: "apd-globaltrade-prod.firebaseapp.com",
      projectId: "apd-globaltrade-prod",
      storageBucket: "apd-globaltrade-prod.firebasestorage.app",
      messagingSenderId: "226407312435",
      appId: "1:226407312435:web:f8a54b1132af3899170746"
    };

    const app = initializeApp(firebaseConfig);
    const db = getFirestore(app);

    // STEP SWITCHING LOGIC
    window.switchStep = function(stepNum) {
        const v1 = document.getElementById('viewStep1');
        const v2 = document.getElementById('viewStep2');
        const b1 = document.getElementById('btnStep1');
        const b2 = document.getElementById('btnStep2');

        if (stepNum === 1) {
            v1.style.display = 'block';
            v2.style.display = 'none';
            b1.classList.add('active');
            b2.classList.remove('active');
        } else {
            v1.style.display = 'none';
            v2.style.display = 'block';
            b1.classList.remove('active');
            b2.classList.add('active');
            document.getElementById('viewStep2').scrollIntoView({ behavior: 'smooth' });
        }
    };

    window.showManualUPI = function() {
        const m = document.getElementById('manualUpiModal');
        m.style.display = m.style.display === 'none' ? 'block' : 'none';
        if (m.style.display === 'block') {
            m.scrollIntoView({ behavior: 'smooth' });
        }
    };

    // SELECT BRAND AND AUTO-SCROLL
    window.selectBrandForApplication = function(brandName) {
        const selectEl = document.getElementById('p_brand');
        if (selectEl) {
            for (let i = 0; i < selectEl.options.length; i++) {
                if (selectEl.options[i].value.toLowerCase().includes(brandName.toLowerCase())) {
                    selectEl.selectedIndex = i;
                    break;
                }
            }
        }
        window.switchStep(1);
        document.getElementById('bookingSection').scrollIntoView({ behavior: 'smooth' });
    };

    // HANDLE INITIAL BOOKING & PAYMENT OF RS 21,000
    window.handleInitialBooking = async function(e) {
        e.preventDefault();
        const btn = document.getElementById('btnPayBooking');
        const err = document.getElementById('bookingError');

        if (!document.getElementById('p_agree').checked) {
            err.innerText = "Please agree to the Terms & Conditions.";
            err.style.display = "block";
            return;
        }

        btn.innerText = 'Initializing Secure Payment (₹21,000)...';
        btn.disabled = true;
        err.style.display = "none";

        const name = document.getElementById('p_name').value;
        const whatsapp = document.getElementById('p_whatsapp').value;
        const brand = document.getElementById('p_brand').value;
        const format = document.getElementById('p_format').value;
        const location = document.getElementById('p_location').value;

        try {
            // Save initial booking to Firestore
            await addDoc(collection(db, "franchise_applications"), {
                name: name,
                whatsapp: whatsapp,
                brand: brand,
                format: format,
                location: location,
                amount: 21000,
                status: "Pending Payment",
                timestamp: serverTimestamp()
            });

            // Store in sessionStorage so step 2 form is pre-filled
            sessionStorage.setItem('apd_fmcg_prelim', JSON.stringify({
                name, whatsapp, brand, location
            }));

            // Call PhonePe gateway with 21,000
            const res = await fetch('/api/phonepe-init', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    amount: 21000,
                    planName: `FMCG Distributorship (${brand}) Booking`
                })
            });

            const data = await res.json();

            if (data.success && data.url) {
                window.location.href = data.url;
            } else {
                // If payment gateway keys or environment fallback occurs, seamlessly route to Step 2 with manual confirmation
                console.warn("Gateway returned fallback:", data.error);
                err.innerText = "Online gateway standby. You can scan the QR code to pay ₹21,000 and proceed to Step 2.";
                err.style.display = "block";
                window.showManualUPI();
                btn.innerText = 'PROCEED TO PAY ₹21,000 VIA PHONEPE / UPI →';
                btn.disabled = false;
            }
        } catch (error) {
            console.error("Booking error:", error);
            err.innerText = "Network Error. Please try again or pay using the UPI QR below.";
            err.style.display = "block";
            window.showManualUPI();
            btn.innerText = 'PROCEED TO PAY ₹21,000 VIA PHONEPE / UPI →';
            btn.disabled = false;
        }
    };

    // HANDLE POST-PAYMENT LEGAL ONBOARDING DOCKET SUBMISSION
    window.handleOnboardingSubmit = async function(e) {
        e.preventDefault();
        const btn = document.getElementById('btnSubmitDocket');
        const err = document.getElementById('docketError');

        if (!document.getElementById('o_legal_agree').checked) {
            err.innerText = "Please accept the Master Legal Terms & Conditions.";
            err.style.display = "block";
            return;
        }

        btn.innerText = 'Lodging Legal Application Docket...';
        btn.disabled = true;
        err.style.display = "none";

        const refId = 'APD-FMCG-' + Math.floor(100000 + Math.random() * 900000);

        const docketData = {
            referenceId: refId,
            firmName: document.getElementById('o_firm').value,
            constitution: document.getElementById('o_constitution').value,
            gstin: document.getElementById('o_gst').value,
            pan: document.getElementById('o_pan').value,
            signatory: document.getElementById('o_signatory').value,
            mobile: document.getElementById('o_mobile').value,
            warehouseSqFt: document.getElementById('o_sqft').value,
            warehouseOwnership: document.getElementById('o_ownership').value,
            warehouseAddress: document.getElementById('o_warehouse_addr').value,
            pincodes: document.getElementById('o_pincodes').value,
            vehicles: document.getElementById('o_vehicles').value,
            paymentMode: document.getElementById('o_paymode').value,
            paymentUtr: document.getElementById('o_utr').value,
            digitalSignature: document.getElementById('o_signature').value,
            serviceFeePaid: 21000,
            status: "Lodged - Queued for ASM Review",
            timestamp: serverTimestamp()
        };

        try {
            await addDoc(collection(db, "fmcg_onboarding_agreements"), docketData);

            document.getElementById('onboardingForm').style.display = 'none';
            document.getElementById('dispRefId').innerText = refId;
            
            const waText = encodeURIComponent(
                `Hello APD Global Trade Desk, I have completed the ₹21,000 FMCG Distributorship Legal Agreement for ${docketData.firmName}. My Application Docket ID is ${refId}. UTR: ${docketData.paymentUtr}. Please schedule my ASM territory audit.`
            );
            document.getElementById('btnWhatsappDesk').href = `https://wa.me/919266418868?text=${waText}`;

            document.getElementById('docketSuccessView').style.display = 'block';
            document.getElementById('docketSuccessView').scrollIntoView({ behavior: 'smooth' });
        } catch (error) {
            console.error("Docket submission error:", error);
            err.innerText = "Submission Error. Please check fields or contact our WhatsApp Trade Desk.";
            err.style.display = "block";
            btn.innerText = 'SUBMIT LEGAL ONBOARDING DOCKET & ALLOCATION FILE';
            btn.disabled = false;
        }
    };

    // ON PAGE LOAD: CHECK URL PARAMETERS (?brand=bisleri or ?step=2 or ?payment=success)
    document.addEventListener("DOMContentLoaded", function() {
        const urlParams = new URLSearchParams(window.location.search);
        const brandParam = urlParams.get('brand');
        const stepParam = urlParams.get('step');
        const paymentParam = urlParams.get('payment');

        if (brandParam) {
            window.selectBrandForApplication(brandParam);
        }

        if (stepParam === '2' || paymentParam === 'success') {
            window.switchStep(2);
        }

        // Try to pre-fill Step 2 if prelim data exists
        const cached = sessionStorage.getItem('apd_fmcg_prelim');
        if (cached) {
            try {
                const p = JSON.parse(cached);
                if (document.getElementById('o_signatory')) document.getElementById('o_signatory').value = p.name || '';
                if (document.getElementById('o_mobile')) document.getElementById('o_mobile').value = p.whatsapp || '';
                if (document.getElementById('o_warehouse_addr')) document.getElementById('o_warehouse_addr').value = p.location || '';
            } catch(e) {}
        }
    });
  </script>

</body>
</html>
"""

with open('franchise.html', 'w', encoding='utf-8') as f:
    f.write(franchise_html_code)

print("franchise.html completely overhauled with FMCG corridors, 21,000 fee, and post-payment legal onboarding agreement form!")
