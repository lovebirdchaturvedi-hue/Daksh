import sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

with open('franchise.html', 'r', encoding='utf-8') as f:
    c = f.read()

json_ld = """  <!-- SCHEMA.ORG JSON-LD STRUCTURED DATA FOR GOOGLE SEARCH -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "WebPage",
        "@id": "https://www.apdglobaltrade.com/franchise.html",
        "url": "https://www.apdglobaltrade.com/franchise.html",
        "name": "FMCG Brand Distributorship & Franchise Allocation Corridors",
        "description": "Apply for authorized distributorships, dealerships, and territory pin-code allocations for Bisleri, Amul, Mother Dairy, PepsiCo, Coca-Cola, Nestlé, ITC, and Britannia.",
        "isPartOf": {
          "@type": "WebSite",
          "@id": "https://www.apdglobaltrade.com/#website",
          "url": "https://www.apdglobaltrade.com",
          "name": "APD Global Trade"
        }
      },
      {
        "@type": "ItemList",
        "name": "Authorized FMCG Distributorship & Franchise Opportunities",
        "itemListElement": [
          {
            "@type": "ListItem",
            "position": 1,
            "name": "Bisleri Distributorship",
            "description": "Authorized Bisleri packaged drinking water and bulk can distributorship. Investment: ₹5L - ₹15L, Margin: 10% - 15%."
          },
          {
            "@type": "ListItem",
            "position": 2,
            "name": "Amul Dealership & Franchise",
            "description": "Official Amul dairy, ice cream, and wholesale parlour dealership. Investment: ₹3L - ₹10L, Margin: 8% - 18%."
          },
          {
            "@type": "ListItem",
            "position": 3,
            "name": "Mother Dairy Agency",
            "description": "Mother Dairy liquid milk, ice creams, and Safal foods dealership. Investment: ₹4L - ₹12L, Margin: 9% - 16%."
          },
          {
            "@type": "ListItem",
            "position": 4,
            "name": "PepsiCo Distributorship",
            "description": "PepsiCo beverage and snacks retail route distributorship. Investment: ₹6L - ₹18L, Margin: 10% - 18%."
          },
          {
            "@type": "ListItem",
            "position": 5,
            "name": "Coca-Cola Dealership",
            "description": "Coca-Cola company beverage and direct store delivery dealership. Investment: ₹6L - ₹18L, Margin: 10% - 17%."
          },
          {
            "@type": "ListItem",
            "position": 6,
            "name": "Nestlé Super-Stockist",
            "description": "Nestlé packaged food, instant noodles, and confectionery agency. Investment: ₹5L - ₹16L, Margin: 8% - 14%."
          },
          {
            "@type": "ListItem",
            "position": 7,
            "name": "ITC Consumer Goods Distributorship",
            "description": "ITC staples, snacks, and personal care distribution hub. Investment: ₹5L - ₹15L, Margin: 8% - 15%."
          },
          {
            "@type": "ListItem",
            "position": 8,
            "name": "Britannia & Parle Agency",
            "description": "High-velocity biscuits and confectionery agency. Investment: ₹4L - ₹12L, Margin: 7% - 14%."
          }
        ]
      },
      {
        "@type": "FAQPage",
        "mainEntity": [
          {
            "@type": "Question",
            "name": "How to apply for a Bisleri Distributorship?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "To apply for a Bisleri distributorship, you require a commercial warehouse of 1,500 to 2,000 sq. ft., delivery vehicles such as a Tata Ace, and working capital between ₹5,00,000 and ₹15,00,000. APD Global Trade assists with pin-code territory feasibility, file preparation, and ASM liaison for a consulting charge of ₹21,000."
            }
          },
          {
            "@type": "Question",
            "name": "What is the investment required for an Amul Dealership?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "Amul dealership investment typically ranges from ₹3,00,000 to ₹10,00,000 depending on location, cold room/deep freezer setup, and commercial space (300 to 1,200 sq. ft.). Profit margins range from 8% to 18%."
            }
          },
          {
            "@type": "Question",
            "name": "What does the ₹21,000 APD Franchise Allocation Fee cover?",
            "acceptedAnswer": {
              "@type": "Answer",
              "text": "The one-time ₹21,000 fee covers pin-code feasibility and demand audits with brand teams, formal application file preparation, due diligence vetting, direct Area Sales Manager (ASM) liaison, and immediate access to the legal onboarding agreement docket."
            }
          }
        ]
      }
    ]
  }
  </script>
"""

if '<script type="application/ld+json">' not in c:
    c = c.replace('</head>', json_ld + '\n</head>')

with open('franchise.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("Injected Schema.org JSON-LD into franchise.html successfully!")
