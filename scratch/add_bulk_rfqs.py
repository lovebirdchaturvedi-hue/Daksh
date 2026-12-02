import json

with open('assets/js/live_rfqs_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

json_str = text.split('=', 1)[1].strip().rstrip(';')
data = json.loads(json_str)
print("Initial RFQ count:", len(data))

new_bulk_rfqs = [
    # --- GREEN GRAMS (MUNG BEANS / MOONG) ---
    {
        "id": "RFQ-BULK-GG01",
        "name": "Arif M***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Green Grams (Whole Green Mung Beans / Moong)",
        "quantity": "500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/44.jpg",
        "posted": "🔴 LIVE (Just Now)"
    },
    {
        "id": "RFQ-BULK-GG02",
        "name": "Nawaf A***",
        "country": "Saudi Arabia",
        "flag": "🇸🇦",
        "commodity": "Green Grams (Polished Mung Beans Machine Cleaned)",
        "quantity": "750 MT",
        "avatar": "https://randomuser.me/api/portraits/men/52.jpg",
        "posted": "🔴 LIVE (12 mins ago)"
    },
    {
        "id": "RFQ-BULK-GG03",
        "name": "Khin M***",
        "country": "Malaysia",
        "flag": "🇲🇾",
        "commodity": "Green Grams (Split Yellow Moong Dal Grade A)",
        "quantity": "300 MT",
        "avatar": "https://randomuser.me/api/portraits/men/33.jpg",
        "posted": "🔴 LIVE (18 mins ago)"
    },
    {
        "id": "RFQ-BULK-GG04",
        "name": "Tuan N***",
        "country": "Vietnam",
        "flag": "🇻🇳",
        "commodity": "Green Grams (Shiny Green Mung Beans for Sprouting)",
        "quantity": "1,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/61.jpg",
        "posted": "🔴 LIVE (25 mins ago)"
    },
    {
        "id": "RFQ-BULK-GG05",
        "name": "Suresh P***",
        "country": "Sri Lanka",
        "flag": "🇱🇰",
        "commodity": "Green Grams (Unpolished Organic Green Moong)",
        "quantity": "400 MT",
        "avatar": "https://randomuser.me/api/portraits/men/70.jpg",
        "posted": "🔴 LIVE (35 mins ago)"
    },
    {
        "id": "RFQ-BULK-GG06",
        "name": "Bilal K***",
        "country": "Oman",
        "flag": "🇴🇲",
        "commodity": "Green Grams (Yellow Moong Dal Washed / Split)",
        "quantity": "350 MT",
        "avatar": "https://randomuser.me/api/portraits/men/15.jpg",
        "posted": "🔴 LIVE (42 mins ago)"
    },
    {
        "id": "RFQ-BULK-GG07",
        "name": "Cheng W***",
        "country": "Singapore",
        "flag": "🇸🇬",
        "commodity": "Green Grams (Premium Sortex Cleaned Mung Beans)",
        "quantity": "600 MT",
        "avatar": "https://randomuser.me/api/portraits/men/29.jpg",
        "posted": "🔴 LIVE (1 hour ago)"
    },
    {
        "id": "RFQ-BULK-GG08",
        "name": "Hassan E***",
        "country": "Egypt",
        "flag": "🇪🇬",
        "commodity": "Green Grams (Feed & Food Grade Green Mung Beans)",
        "quantity": "1,200 MT",
        "avatar": "https://randomuser.me/api/portraits/men/88.jpg",
        "posted": "🔴 LIVE (1 hour ago)"
    },

    # --- MILLETS (BAJRA / SORGHUM / RAGI) ---
    {
        "id": "RFQ-BULK-MIL01",
        "name": "Zubair S***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Pearl Millet (Green Bajra / Machine Cleaned)",
        "quantity": "1,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/41.jpg",
        "posted": "🔴 LIVE (Just Now)"
    },
    {
        "id": "RFQ-BULK-MIL02",
        "name": "Fahad A***",
        "country": "Saudi Arabia",
        "flag": "🇸🇦",
        "commodity": "White Sorghum Millet (Jowar / Feed & Human Grade)",
        "quantity": "2,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/38.jpg",
        "posted": "🔴 LIVE (8 mins ago)"
    },
    {
        "id": "RFQ-BULK-MIL03",
        "name": "Yousuf M***",
        "country": "Oman",
        "flag": "🇴🇲",
        "commodity": "Finger Millet (Red Ragi / Sortex Quality 99% Purity)",
        "quantity": "800 MT",
        "avatar": "https://randomuser.me/api/portraits/men/56.jpg",
        "posted": "🔴 LIVE (14 mins ago)"
    },
    {
        "id": "RFQ-BULK-MIL04",
        "name": "Mansoor B***",
        "country": "Qatar",
        "flag": "🇶🇦",
        "commodity": "Pearl Millet (Bajra Grain for Animal Feed & Flour)",
        "quantity": "3,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/66.jpg",
        "posted": "🔴 LIVE (22 mins ago)"
    },
    {
        "id": "RFQ-BULK-MIL05",
        "name": "Khaled T***",
        "country": "Kuwait",
        "flag": "🇰🇼",
        "commodity": "Yellow Foxtail Millet (Kangni / High Protein)",
        "quantity": "500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/47.jpg",
        "posted": "🔴 LIVE (30 mins ago)"
    },
    {
        "id": "RFQ-BULK-MIL06",
        "name": "Peter V***",
        "country": "South Africa",
        "flag": "🇿🇦",
        "commodity": "Red Sorghum Millet (Bird Feed & Industrial Brewing)",
        "quantity": "2,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/50.jpg",
        "posted": "🔴 LIVE (40 mins ago)"
    },
    {
        "id": "RFQ-BULK-MIL07",
        "name": "Abdullah R***",
        "country": "Yemen",
        "flag": "🇾🇪",
        "commodity": "Pearl Millet (Whole Grey Bajra Bulk Supply)",
        "quantity": "1,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/19.jpg",
        "posted": "🔴 LIVE (1 hour ago)"
    },
    {
        "id": "RFQ-BULK-MIL08",
        "name": "Salim H***",
        "country": "Bahrain",
        "flag": "🇧🇭",
        "commodity": "Finger Millet (Organic Red Ragi Flour Processing)",
        "quantity": "400 MT",
        "avatar": "https://randomuser.me/api/portraits/men/78.jpg",
        "posted": "🔴 LIVE (1 hour ago)"
    },

    # --- PIGEON PEAS (TOOR DAL / TUR) ---
    {
        "id": "RFQ-BULK-PP01",
        "name": "Tariq A***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Pigeon Peas (Desi Toor Dal Oily / Fatka Polished)",
        "quantity": "800 MT",
        "avatar": "https://randomuser.me/api/portraits/men/32.jpg",
        "posted": "🔴 LIVE (Just Now)"
    },
    {
        "id": "RFQ-BULK-PP02",
        "name": "Rashid M***",
        "country": "Saudi Arabia",
        "flag": "🇸🇦",
        "commodity": "Whole Pigeon Peas (Brown Tur / African & Indian Origin)",
        "quantity": "2,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/58.jpg",
        "posted": "🔴 LIVE (15 mins ago)"
    },
    {
        "id": "RFQ-BULK-PP03",
        "name": "Sunil N***",
        "country": "UK",
        "flag": "🇬🇧",
        "commodity": "Pigeon Peas (Yellow Split Toor Dal Sortex Cleaned)",
        "quantity": "500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/60.jpg",
        "posted": "🔴 LIVE (28 mins ago)"
    },
    {
        "id": "RFQ-BULK-PP04",
        "name": "Ibrahim D***",
        "country": "Kenya",
        "flag": "🇰🇪",
        "commodity": "Pigeon Peas (Raw Whole Pigeon Peas Bulk Vessel)",
        "quantity": "5,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/71.jpg",
        "posted": "🔴 LIVE (36 mins ago)"
    },
    {
        "id": "RFQ-BULK-PP05",
        "name": "Adnan Q***",
        "country": "Oman",
        "flag": "🇴🇲",
        "commodity": "Pigeon Peas (Fatka Toor Dal Unpolished Premium)",
        "quantity": "650 MT",
        "avatar": "https://randomuser.me/api/portraits/men/82.jpg",
        "posted": "🔴 LIVE (48 mins ago)"
    },

    # --- MAIZE (CORN) ---
    {
        "id": "RFQ-BULK-MZ01",
        "name": "Duc T***",
        "country": "Vietnam",
        "flag": "🇻🇳",
        "commodity": "Yellow Maize (Animal Feed Grade Corn 14% Moisture)",
        "quantity": "10,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/21.jpg",
        "posted": "🔴 LIVE (Just Now)"
    },
    {
        "id": "RFQ-BULK-MZ02",
        "name": "Bambang W***",
        "country": "Indonesia",
        "flag": "🇮🇩",
        "commodity": "Yellow Corn / Maize (Poultry Feed Grade Bulk)",
        "quantity": "15,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/45.jpg",
        "posted": "🔴 LIVE (11 mins ago)"
    },
    {
        "id": "RFQ-BULK-MZ03",
        "name": "Mahmoud S***",
        "country": "Egypt",
        "flag": "🇪🇬",
        "commodity": "Non-GMO Yellow Maize (Human Consumption & Starch)",
        "quantity": "5,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/39.jpg",
        "posted": "🔴 LIVE (20 mins ago)"
    },
    {
        "id": "RFQ-BULK-MZ04",
        "name": "Jamil R***",
        "country": "Bangladesh",
        "flag": "🇧🇩",
        "commodity": "Yellow Maize (Bulk Breakbulk Vessel Delivery)",
        "quantity": "12,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/63.jpg",
        "posted": "🔴 LIVE (32 mins ago)"
    },
    {
        "id": "RFQ-BULK-MZ05",
        "name": "Faris G***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Cracked Corn / Maize Grits for Animal Feed",
        "quantity": "2,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/74.jpg",
        "posted": "🔴 LIVE (45 mins ago)"
    },

    # --- SOYBEANS (SOYA) ---
    {
        "id": "RFQ-BULK-SB01",
        "name": "Tanawat P***",
        "country": "Thailand",
        "flag": "🇹🇭",
        "commodity": "Non-GMO Yellow Soybeans (Grade #2 Food Grade)",
        "quantity": "5,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/24.jpg",
        "posted": "🔴 LIVE (Just Now)"
    },
    {
        "id": "RFQ-BULK-SB02",
        "name": "Le H***",
        "country": "Vietnam",
        "flag": "🇻🇳",
        "commodity": "De-oiled Soybean Meal (DOC 48% Protein Bulk)",
        "quantity": "8,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/51.jpg",
        "posted": "🔴 LIVE (16 mins ago)"
    },
    {
        "id": "RFQ-BULK-SB03",
        "name": "Sami Y***",
        "country": "Turkey",
        "flag": "🇹🇷",
        "commodity": "Non-GMO Soybeans for Oil Crushing & Soymilk",
        "quantity": "7,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/84.jpg",
        "posted": "🔴 LIVE (27 mins ago)"
    },
    {
        "id": "RFQ-BULK-SB04",
        "name": "Ahmad Z***",
        "country": "Iran",
        "flag": "🇮🇷",
        "commodity": "Yellow Soybeans (Raw Feed & Industrial Grade)",
        "quantity": "10,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/90.jpg",
        "posted": "🔴 LIVE (38 mins ago)"
    },

    # --- LENTILS (MASOOR / RED / BROWN) ---
    {
        "id": "RFQ-BULK-LT01",
        "name": "Kamal E***",
        "country": "Egypt",
        "flag": "🇪🇬",
        "commodity": "Red Lentils (Football Red Masoor Dal Sortex Cleaned)",
        "quantity": "2,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/14.jpg",
        "posted": "🔴 LIVE (Just Now)"
    },
    {
        "id": "RFQ-BULK-LT02",
        "name": "Bariq M***",
        "country": "Algeria",
        "flag": "🇩🇿",
        "commodity": "Split Red Lentils (Masoor Dal Washed Polished)",
        "quantity": "1,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/22.jpg",
        "posted": "🔴 LIVE (14 mins ago)"
    },
    {
        "id": "RFQ-BULK-LT03",
        "name": "Ali B***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Whole Brown Lentils (Pardina / Laird Quality)",
        "quantity": "1,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/68.jpg",
        "posted": "🔴 LIVE (26 mins ago)"
    },
    {
        "id": "RFQ-BULK-LT04",
        "name": "Shahid U***",
        "country": "Bangladesh",
        "flag": "🇧🇩",
        "commodity": "Red Lentils (Crimson Whole Red Lentils Bulk Container)",
        "quantity": "3,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/77.jpg",
        "posted": "🔴 LIVE (41 mins ago)"
    },

    # --- RICE (BASMATI & NON-BASMATI) ---
    {
        "id": "RFQ-BULK-RC01",
        "name": "Tariq Al-Mubarak",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "1121 XXL Steam Basmati Rice (Purity 95%, 8.35mm)",
        "quantity": "10,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/32.jpg",
        "posted": "🔴 LIVE (Top Priority)"
    },
    {
        "id": "RFQ-BULK-RC02",
        "name": "Yasser G***",
        "country": "Saudi Arabia",
        "flag": "🇸🇦",
        "commodity": "Golden Sella Basmati Rice 1121 (Grade A Sortex)",
        "quantity": "8,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/49.jpg",
        "posted": "🔴 LIVE (9 mins ago)"
    },
    {
        "id": "RFQ-BULK-RC03",
        "name": "Kofi A***",
        "country": "Ghana",
        "flag": "🇬🇭",
        "commodity": "IR64 Parboiled Rice 5% Broken (50kg PP Bags)",
        "quantity": "12,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/53.jpg",
        "posted": "🔴 LIVE (21 mins ago)"
    },
    {
        "id": "RFQ-BULK-RC04",
        "name": "Moussa D***",
        "country": "Senegal",
        "flag": "🇸🇳",
        "commodity": "100% Broken White Rice (Brewery & Food Grade Bulk)",
        "quantity": "15,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/65.jpg",
        "posted": "🔴 LIVE (34 mins ago)"
    },
    {
        "id": "RFQ-BULK-RC05",
        "name": "Dmitri K***",
        "country": "Russia",
        "flag": "🇷🇺",
        "commodity": "Traditional Basmati Rice (Raw Aromatic Extra Long Grain)",
        "quantity": "2,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/91.jpg",
        "posted": "🔴 LIVE (47 mins ago)"
    }
]

# Insert new bulk RFQs at top of dataset (after the top rice RFQ-1)
# Keep the first real rice buyer RFQ-1 at the very top
top_rfq = data[0] if len(data) > 0 else None
remaining_rfqs = data[1:] if len(data) > 1 else []

updated_data = [top_rfq] + new_bulk_rfqs + remaining_rfqs

new_content = "const liveRfqsData = " + json.dumps(updated_data, indent=2) + ";\n"

with open('assets/js/live_rfqs_data.js', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Updated RFQ count:", len(updated_data))
print("Successfully injected bulk agricultural RFQs!")
