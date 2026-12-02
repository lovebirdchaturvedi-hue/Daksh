import re

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Target position right after </section> of marketplace-products
pos = c.find('id="marketplace-products"')
pos_end = c.find('</section>', pos) + len('</section>')

fmcg_section_html = """

    <!-- ============================================================ -->
    <!-- FMCG BRAND DISTRIBUTORSHIP & FRANCHISE CORRIDOR (TRADOLOGIE MODEL) -->
    <!-- ============================================================ -->
    <style>
        .fmcg-brand-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr));
            gap: 22px;
            text-align: left;
            margin-bottom: 40px;
        }
        .fmcg-card {
            background: rgba(15, 23, 42, 0.7);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 22px;
            display: flex;
            flex-direction: column;
            transition: all 0.3s ease;
            position: relative;
        }
        .fmcg-card:hover {
            transform: translateY(-8px);
            border-color: rgba(212, 175, 55, 0.5);
            box-shadow: 0 15px 35px rgba(0,0,0,0.6), 0 0 20px rgba(212, 175, 55, 0.15);
        }
        .fmcg-card-top {
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 12px;
        }
        .fmcg-badge-icon {
            width: 44px;
            height: 44px;
            border-radius: 10px;
            background: #020617;
            border: 1px solid rgba(212, 175, 55, 0.3);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 22px;
        }
        .fmcg-card-title {
            font-family: 'Outfit', sans-serif;
            font-size: 20px;
            font-weight: 800;
            color: #fff;
        }
        .fmcg-card-cat {
            font-size: 11px;
            color: #38bdf8;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .fmcg-metrics {
            background: rgba(2, 6, 23, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 8px;
            padding: 10px 12px;
            margin-bottom: 14px;
            font-size: 12px;
            line-height: 1.8;
        }
        .fmcg-row {
            display: flex;
            justify-content: space-between;
        }
        .fmcg-k { color: #64748b; }
        .fmcg-v { color: #f1f5f9; font-weight: 700; }
        .fmcg-desc {
            font-size: 12.5px;
            color: #94a3b8;
            line-height: 1.5;
            margin-bottom: 18px;
            flex-grow: 1;
        }
        .btn-fmcg-apply {
            background: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(212, 175, 55, 0.4);
            color: var(--gold);
            font-weight: 800;
            font-size: 12.5px;
            padding: 10px 14px;
            border-radius: 50px;
            text-align: center;
            text-decoration: none;
            transition: all 0.2s;
            display: block;
        }
        .btn-fmcg-apply:hover {
            background: var(--gold);
            color: #000;
            transform: scale(1.02);
        }
        .fmcg-allocation-banner {
            background: linear-gradient(135deg, rgba(15, 23, 42, 0.95), rgba(7, 20, 39, 0.95));
            border: 1px dashed var(--gold);
            border-radius: 16px;
            padding: 24px 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 20px;
            text-align: left;
            margin-top: 10px;
        }
        .btn-fmcg-cta {
            background: linear-gradient(135deg, var(--gold), #b8860b);
            color: #000;
            font-weight: 900;
            font-size: 14px;
            padding: 14px 28px;
            border-radius: 50px;
            text-decoration: none;
            box-shadow: 0 4px 15px rgba(212, 175, 55, 0.35);
            transition: transform 0.2s;
            white-space: nowrap;
        }
        .btn-fmcg-cta:hover {
            transform: scale(1.03);
        }
        @media (max-width: 768px) {
            .fmcg-allocation-banner {
                flex-direction: column;
                text-align: center;
                padding: 18px;
            }
            .btn-fmcg-cta {
                width: 100%;
                text-align: center;
                box-sizing: border-box;
            }
        }
    </style>

    <section id="fmcg-corridor-section" style="padding: 90px 6%; background: radial-gradient(circle at 50% 0%, rgba(212,175,55,0.08) 0%, #020617 80%); border-top: 1px solid rgba(255, 255, 255, 0.08); border-bottom: 1px solid rgba(255, 255, 255, 0.08); color: white; text-align: center;">
        <div style="max-width: 1200px; margin: 0 auto;">
            
            <div style="display: inline-flex; align-items: center; gap: 8px; background: rgba(212, 175, 55, 0.12); border: 1px solid var(--gold); color: var(--gold); font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 1.5px; padding: 6px 18px; border-radius: 50px; margin-bottom: 16px;">
                🏪 AUTHORIZED FMCG DISTRIBUTORSHIPS & DEALERSHIPS
            </div>

            <h2 style="font-family: 'Playfair Display', serif; font-size: 2.8rem; font-weight: 900; color: #fff; margin-bottom: 15px; line-height: 1.2;">
                Secure Exclusive Distributorship for <span style="color: var(--gold);">India's Top FMCG Brands</span>
            </h2>

            <p style="color: #94a3b8; font-size: 16px; max-width: 800px; margin: 0 auto 40px auto; line-height: 1.6;">
                Direct pin-code territory allocation, warehouse viability audits, and corporate sales management liaison for Bisleri, Amul, Mother Dairy, PepsiCo, Coca-Cola, Nestlé, ITC, and Britannia. Modeled on Tradologie's institutional B2B dealership network.
            </p>

            <!-- FMCG BRAND CARDS GRID -->
            <div class="fmcg-brand-grid">
                
                <!-- 1. BISLERI -->
                <div class="fmcg-card">
                    <div class="fmcg-card-top">
                        <div class="fmcg-badge-icon">💧</div>
                        <div>
                            <div class="fmcg-card-title">Bisleri</div>
                            <div class="fmcg-card-cat">Packaged Water & Soda</div>
                        </div>
                    </div>
                    <div class="fmcg-metrics">
                        <div class="fmcg-row"><span class="fmcg-k">Investment:</span><span class="fmcg-v">₹5L – ₹15L</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Godown Space:</span><span class="fmcg-v">1,500 – 2,000 sq.ft.</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Fleet:</span><span class="fmcg-v">1–2 Trucks (Tata Ace)</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Profit Margin:</span><span class="fmcg-v" style="color:#4ade80;">10% – 15%</span></div>
                    </div>
                    <div class="fmcg-desc">
                        Official mineral water distribution, 20L bulk jars, Vedica Himalayan natural spring water, and sparkling soda.
                    </div>
                    <a href="/franchise.html?brand=bisleri" class="btn-fmcg-apply">
                        Apply for Bisleri Distributorship →
                    </a>
                </div>

                <!-- 2. AMUL -->
                <div class="fmcg-card">
                    <div class="fmcg-card-top">
                        <div class="fmcg-badge-icon">🥛</div>
                        <div>
                            <div class="fmcg-card-title">Amul</div>
                            <div class="fmcg-card-cat">Dairy & Ice Cream Giant</div>
                        </div>
                    </div>
                    <div class="fmcg-metrics">
                        <div class="fmcg-row"><span class="fmcg-k">Investment:</span><span class="fmcg-v">₹3L – ₹10L</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Required Space:</span><span class="fmcg-v">300 – 1,200 sq.ft.</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Storage:</span><span class="fmcg-v">Deep Freezers / Cold Chain</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Profit Margin:</span><span class="fmcg-v" style="color:#4ade80;">8% – 18%</span></div>
                    </div>
                    <div class="fmcg-desc">
                        Full line dairy dealership: Pouch milk, butter, processed cheese, bulk ice creams, paneer, and chocolates.
                    </div>
                    <a href="/franchise.html?brand=amul" class="btn-fmcg-apply">
                        Apply for Amul Dealership →
                    </a>
                </div>

                <!-- 3. MOTHER DAIRY -->
                <div class="fmcg-card">
                    <div class="fmcg-card-top">
                        <div class="fmcg-badge-icon">🍦</div>
                        <div>
                            <div class="fmcg-card-title">Mother Dairy</div>
                            <div class="fmcg-card-cat">Dairy & Safal Consumer Foods</div>
                        </div>
                    </div>
                    <div class="fmcg-metrics">
                        <div class="fmcg-row"><span class="fmcg-k">Investment:</span><span class="fmcg-v">₹4L – ₹12L</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Required Space:</span><span class="fmcg-v">500 – 1,500 sq.ft.</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Storage:</span><span class="fmcg-v">Insulated Cold Chain</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Profit Margin:</span><span class="fmcg-v" style="color:#4ade80;">9% – 16%</span></div>
                    </div>
                    <div class="fmcg-desc">
                        Milk booths, bulk ice cream distributorships, Safal frozen veggies, and Dhara premium cooking oils.
                    </div>
                    <a href="/franchise.html?brand=mother-dairy" class="btn-fmcg-apply">
                        Apply for Mother Dairy Agency →
                    </a>
                </div>

                <!-- 4. PEPSICO -->
                <div class="fmcg-card">
                    <div class="fmcg-card-top">
                        <div class="fmcg-badge-icon">🥤</div>
                        <div>
                            <div class="fmcg-card-title">PepsiCo</div>
                            <div class="fmcg-card-cat">Beverages & Snack Foods</div>
                        </div>
                    </div>
                    <div class="fmcg-metrics">
                        <div class="fmcg-row"><span class="fmcg-k">Investment:</span><span class="fmcg-v">₹6L – ₹18L</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Godown Space:</span><span class="fmcg-v">1,200 – 2,500 sq.ft.</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Distribution:</span><span class="fmcg-v">Daily Retail Route Fleet</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Profit Margin:</span><span class="fmcg-v" style="color:#4ade80;">10% – 18%</span></div>
                    </div>
                    <div class="fmcg-desc">
                        High velocity beverage & snacks route: Pepsi, 7UP, Mountain Dew, Sting, Lay's, Kurkure, and Tropicana.
                    </div>
                    <a href="/franchise.html?brand=pepsico" class="btn-fmcg-apply">
                        Apply for PepsiCo Distributorship →
                    </a>
                </div>

                <!-- 5. COCA-COLA -->
                <div class="fmcg-card">
                    <div class="fmcg-card-top">
                        <div class="fmcg-badge-icon">🥤</div>
                        <div>
                            <div class="fmcg-card-title">Coca-Cola</div>
                            <div class="fmcg-card-cat">Global Beverage Leader</div>
                        </div>
                    </div>
                    <div class="fmcg-metrics">
                        <div class="fmcg-row"><span class="fmcg-k">Investment:</span><span class="fmcg-v">₹6L – ₹18L</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Godown Space:</span><span class="fmcg-v">1,200 – 2,500 sq.ft.</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Delivery Model:</span><span class="fmcg-v">Direct Store Delivery</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Profit Margin:</span><span class="fmcg-v" style="color:#4ade80;">10% – 17%</span></div>
                    </div>
                    <div class="fmcg-desc">
                        Worldwide market leader: Coca-Cola, Thums Up, Sprite, Fanta, Limca, Maaza, Kinley Water, and Minute Maid.
                    </div>
                    <a href="/franchise.html?brand=coca-cola" class="btn-fmcg-apply">
                        Apply for Coca-Cola Dealership →
                    </a>
                </div>

                <!-- 6. NESTLE -->
                <div class="fmcg-card">
                    <div class="fmcg-card-top">
                        <div class="fmcg-badge-icon">🍜</div>
                        <div>
                            <div class="fmcg-card-title">Nestlé</div>
                            <div class="fmcg-card-cat">Packaged Food & Coffee</div>
                        </div>
                    </div>
                    <div class="fmcg-metrics">
                        <div class="fmcg-row"><span class="fmcg-k">Investment:</span><span class="fmcg-v">₹5L – ₹16L</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Godown Space:</span><span class="fmcg-v">1,000 – 2,000 sq.ft.</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Channel:</span><span class="fmcg-v">Super-Stockist Hub</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Profit Margin:</span><span class="fmcg-v" style="color:#4ade80;">8% – 14%</span></div>
                    </div>
                    <div class="fmcg-desc">
                        Unmatched consumer demand: Maggi Noodles, Nescafé Instant Coffee, KitKat, Munch, and Everyday Dairy Whitener.
                    </div>
                    <a href="/franchise.html?brand=nestle" class="btn-fmcg-apply">
                        Apply for Nestlé Super-Stockist →
                    </a>
                </div>

                <!-- 7. ITC CONSUMER -->
                <div class="fmcg-card">
                    <div class="fmcg-card-top">
                        <div class="fmcg-badge-icon">🌾</div>
                        <div>
                            <div class="fmcg-card-title">ITC Consumer</div>
                            <div class="fmcg-card-cat">Staples & Packaged Foods</div>
                        </div>
                    </div>
                    <div class="fmcg-metrics">
                        <div class="fmcg-row"><span class="fmcg-k">Investment:</span><span class="fmcg-v">₹5L – ₹15L</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Godown Space:</span><span class="fmcg-v">1,000 – 2,000 sq.ft.</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Network:</span><span class="fmcg-v">Wholesale Trade Hub</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Profit Margin:</span><span class="fmcg-v" style="color:#4ade80;">8% – 15%</span></div>
                    </div>
                    <div class="fmcg-desc">
                        Dominant Indian FMCG giant: Aashirvaad Atta, Ghee & Spices, Sunfeast Biscuits, Bingo! Chips, and YiPPee! Noodles.
                    </div>
                    <a href="/franchise.html?brand=itc" class="btn-fmcg-apply">
                        Apply for ITC Distributorship →
                    </a>
                </div>

                <!-- 8. BRITANNIA & PARLE -->
                <div class="fmcg-card">
                    <div class="fmcg-card-top">
                        <div class="fmcg-badge-icon">🍪</div>
                        <div>
                            <div class="fmcg-card-title">Britannia & Parle</div>
                            <div class="fmcg-card-cat">Biscuits & Confectionery</div>
                        </div>
                    </div>
                    <div class="fmcg-metrics">
                        <div class="fmcg-row"><span class="fmcg-k">Investment:</span><span class="fmcg-v">₹4L – ₹12L</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Godown Space:</span><span class="fmcg-v">800 – 1,500 sq.ft.</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Turnover:</span><span class="fmcg-v">High-Velocity Daily</span></div>
                        <div class="fmcg-row"><span class="fmcg-k">Profit Margin:</span><span class="fmcg-v" style="color:#4ade80;">7% – 14%</span></div>
                    </div>
                    <div class="fmcg-desc">
                        High volume biscuit agency: Good Day, Marie Gold, Bourbon, Milk Bikis, Parle-G, Monaco, and Hide & Seek.
                    </div>
                    <a href="/franchise.html?brand=britannia" class="btn-fmcg-apply">
                        Apply for Britannia / Parle Agency →
                    </a>
                </div>

            </div>

            <!-- BOTTOM ALLOCATION CALLOUT -->
            <div class="fmcg-allocation-banner">
                <div>
                    <span style="color: var(--gold); font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 1px;">
                        ⭐ PROMOTIONAL ALLOCATION FEE
                    </span>
                    <div style="font-size: 20px; font-weight: 800; color: #fff; margin-top: 4px;">
                        Territory Viability & Allocation Consulting: <s style="color: #64748b; font-size: 16px;">₹49,000</s> <span style="color: #4ade80; font-size: 24px; font-weight: 900;">₹21,000</span>
                    </div>
                    <div style="font-size: 12.5px; color: #94a3b8; margin-top: 3px;">
                        Includes pin-code demand check, corporate application filing, and post-payment legal onboarding agreement.
                    </div>
                </div>
                <a href="/franchise.html" class="btn-fmcg-cta">
                    Explore All FMCG Distributorships & Apply (₹21,000) →
                </a>
            </div>

        </div>
    </section>
"""

# Insert right after marketplace-products section ends
if 'id="fmcg-corridor-section"' not in c:
    c = c[:pos_end] + fmcg_section_html + c[pos_end:]

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("Inserted FMCG corridor section on index.html successfully!")
