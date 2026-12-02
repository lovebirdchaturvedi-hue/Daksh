import datetime

today = datetime.datetime.now().strftime("%Y-%m-%d")

sitemap_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  
  <!-- CORE PLATFORM PAGES -->
  <url>
    <loc>https://www.apdglobaltrade.com/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.95</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/franchise.html</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.90</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/membership.html</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/supplier-login.html</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.80</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/buyer-rfqs.html</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/suppliers.html</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.80</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/create-rfq.html</loc>
    <lastmod>{today}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.75</priority>
  </url>

  <!-- COMMODITY DIRECTORY CATEGORIES (PROGRAMMATIC SEO) -->
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html?cat=rice</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html?cat=sugar</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html?cat=oil</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html?cat=spices</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html?cat=wheat</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.80</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html?cat=pulses</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.80</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html?cat=onions</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.80</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html?cat=steel</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.80</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html?cat=chemicals</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.80</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/public-rfqs.html?cat=textiles</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.80</priority>
  </url>

  <!-- FMCG BRAND DISTRIBUTORSHIP CORRIDORS -->
  <url>
    <loc>https://www.apdglobaltrade.com/franchise.html?brand=bisleri</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/franchise.html?brand=amul</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/franchise.html?brand=mother-dairy</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/franchise.html?brand=pepsico</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/franchise.html?brand=coca-cola</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/franchise.html?brand=nestle</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/franchise.html?brand=itc</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://www.apdglobaltrade.com/franchise.html?brand=britannia</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>

  <!-- TRUST & INSTITUTIONAL COMPLIANCE PAGES -->
  <url><loc>https://www.apdglobaltrade.com/verification-process.html</loc><priority>0.6</priority></url>
  <url><loc>https://www.apdglobaltrade.com/standards.html</loc><priority>0.6</priority></url>
  <url><loc>https://www.apdglobaltrade.com/leadership.html</loc><priority>0.6</priority></url>
  <url><loc>https://www.apdglobaltrade.com/contact.html</loc><priority>0.7</priority></url>
  <url><loc>https://www.apdglobaltrade.com/privacy.html</loc><priority>0.4</priority></url>
  <url><loc>https://www.apdglobaltrade.com/terms.html</loc><priority>0.4</priority></url>
</urlset>
"""

with open('sitemap.xml', 'w', encoding='utf-8') as f:
    f.write(sitemap_content)

print("sitemap.xml updated with all core pages, commodities, and FMCG brand corridors!")
