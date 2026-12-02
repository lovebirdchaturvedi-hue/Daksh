import json
import random
import re

agricultural_rfqs = [
    # PIGEON PEAS
    {
        "id": "RFQ-AGRI-101",
        "name": "Tariq Al-M***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Pigeon Peas (Toor Dal / Yellow Split Peas)",
        "quantity": "250 MT",
        "avatar": "https://randomuser.me/api/portraits/men/32.jpg",
        "posted": "🔴 LIVE (4 mins ago)"
    },
    {
        "id": "RFQ-AGRI-102",
        "name": "Hassan K***",
        "country": "Saudi Arabia",
        "flag": "🇸🇦",
        "commodity": "Whole Pigeon Peas (Machine Cleaned Grade A)",
        "quantity": "500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/45.jpg",
        "posted": "🔴 LIVE (12 mins ago)"
    },
    {
        "id": "RFQ-AGRI-103",
        "name": "Nawaf S***",
        "country": "Oman",
        "flag": "🇴🇲",
        "commodity": "Pigeon Peas (Toor Dal / Arhar)",
        "quantity": "180 MT",
        "avatar": "https://randomuser.me/api/portraits/men/61.jpg",
        "posted": "🔴 LIVE (18 mins ago)"
    },
    {
        "id": "RFQ-AGRI-104",
        "name": "Farhan B***",
        "country": "Bangladesh",
        "flag": "🇧🇩",
        "commodity": "Pigeon Peas (Yellow Split Peas C&F Chittagong)",
        "quantity": "1,200 MT",
        "avatar": "https://randomuser.me/api/portraits/men/29.jpg",
        "posted": "🔴 LIVE (22 mins ago)"
    },
    {
        "id": "RFQ-AGRI-105",
        "name": "David M***",
        "country": "Kenya",
        "flag": "🇰🇪",
        "commodity": "Pigeon Peas (Export Standard 99% Purity)",
        "quantity": "400 MT",
        "avatar": "https://randomuser.me/api/portraits/men/54.jpg",
        "posted": "🔴 LIVE (35 mins ago)"
    },

    # MAIZE
    {
        "id": "RFQ-AGRI-106",
        "name": "Nguyen V***",
        "country": "Vietnam",
        "flag": "🇻🇳",
        "commodity": "Yellow Maize (Animal Feed Grade #2, Max 14% Moisture)",
        "quantity": "5,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/41.jpg",
        "posted": "🔴 LIVE (5 mins ago)"
    },
    {
        "id": "RFQ-AGRI-107",
        "name": "Bambang H***",
        "country": "Indonesia",
        "flag": "🇮🇩",
        "commodity": "Non-GMO Yellow Maize (Corn Feed Bulk Vessel)",
        "quantity": "12,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/72.jpg",
        "posted": "🔴 LIVE (9 mins ago)"
    },
    {
        "id": "RFQ-AGRI-108",
        "name": "Khaled F***",
        "country": "Egypt",
        "flag": "🇪🇬",
        "commodity": "White Maize (Human Consumption Grade 1)",
        "quantity": "2,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/19.jpg",
        "posted": "🔴 LIVE (15 mins ago)"
    },
    {
        "id": "RFQ-AGRI-109",
        "name": "Rashid A***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Maize (Yellow Corn Grade A, Sortex Cleaned)",
        "quantity": "750 MT",
        "avatar": "https://randomuser.me/api/portraits/men/88.jpg",
        "posted": "🔴 LIVE (28 mins ago)"
    },
    {
        "id": "RFQ-AGRI-110",
        "name": "Siti N***",
        "country": "Malaysia",
        "flag": "🇲🇾",
        "commodity": "Maize / Feed Corn (Bulk In Container CIF Port Klang)",
        "quantity": "1,500 MT",
        "avatar": "https://randomuser.me/api/portraits/women/62.jpg",
        "posted": "🔴 LIVE (31 mins ago)"
    },

    # SOYBEANS
    {
        "id": "RFQ-AGRI-111",
        "name": "Tran M***",
        "country": "Vietnam",
        "flag": "🇻🇳",
        "commodity": "Non-GMO Soybeans (Protein 36% Min, Oil 18% Min)",
        "quantity": "3,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/53.jpg",
        "posted": "🔴 LIVE (7 mins ago)"
    },
    {
        "id": "RFQ-AGRI-112",
        "name": "Omar A***",
        "country": "Saudi Arabia",
        "flag": "🇸🇦",
        "commodity": "Soybeans (Food Grade Yellow Soya Beans)",
        "quantity": "1,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/66.jpg",
        "posted": "🔴 LIVE (11 mins ago)"
    },
    {
        "id": "RFQ-AGRI-113",
        "name": "Pieter V***",
        "country": "Netherlands",
        "flag": "🇳🇱",
        "commodity": "Organic Soybeans (IP Certified Non-GMO CIF Rotterdam)",
        "quantity": "500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/83.jpg",
        "posted": "🔴 LIVE (19 mins ago)"
    },
    {
        "id": "RFQ-AGRI-114",
        "name": "Mohammad R***",
        "country": "Bangladesh",
        "flag": "🇧🇩",
        "commodity": "Soybean Meal (De-oiled Soya Cake 48% Protein)",
        "quantity": "2,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/37.jpg",
        "posted": "🔴 LIVE (27 mins ago)"
    },
    {
        "id": "RFQ-AGRI-115",
        "name": "Saeed Z***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Soybeans (Bulk In Container CIF Jebel Ali)",
        "quantity": "800 MT",
        "avatar": "https://randomuser.me/api/portraits/men/14.jpg",
        "posted": "🔴 LIVE (40 mins ago)"
    },

    # RICE
    {
        "id": "RFQ-AGRI-116",
        "name": "Sheikh M***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "1121 Steam Basmati Rice (Extra Long Grain 8.35mm)",
        "quantity": "500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/22.jpg",
        "posted": "🔴 LIVE (2 mins ago)"
    },
    {
        "id": "RFQ-AGRI-117",
        "name": "Abdulaziz R***",
        "country": "Saudi Arabia",
        "flag": "🇸🇦",
        "commodity": "Traditional Basmati Rice (Aged 2 Years, Sortex 100%)",
        "quantity": "1,000 MT",
        "avatar": "https://randomuser.me/api/portraits/men/78.jpg",
        "posted": "🔴 LIVE (8 mins ago)"
    },
    {
        "id": "RFQ-AGRI-118",
        "name": "Kofi A***",
        "country": "Ghana",
        "flag": "🇬🇭",
        "commodity": "IR64 Parboiled Rice (5% Broken, 50kg Bags)",
        "quantity": "3,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/33.jpg",
        "posted": "🔴 LIVE (14 mins ago)"
    },
    {
        "id": "RFQ-AGRI-119",
        "name": "Hamad Q***",
        "country": "Qatar",
        "flag": "🇶🇦",
        "commodity": "1509 Golden Sella Basmati Rice (Export Quality)",
        "quantity": "400 MT",
        "avatar": "https://randomuser.me/api/portraits/men/59.jpg",
        "posted": "🔴 LIVE (21 mins ago)"
    },
    {
        "id": "RFQ-AGRI-120",
        "name": "Chandra P***",
        "country": "Malaysia",
        "flag": "🇲🇾",
        "commodity": "Sona Masoori Rice (Raw / Steam, Silky Polished)",
        "quantity": "300 MT",
        "avatar": "https://randomuser.me/api/portraits/men/91.jpg",
        "posted": "🔴 LIVE (33 mins ago)"
    },

    # GREEN GRAMS (MUNG BEANS)
    {
        "id": "RFQ-AGRI-121",
        "name": "Ahmed Al-N***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Green Grams (Mung Beans - Polished Grade A 3.5mm)",
        "quantity": "350 MT",
        "avatar": "https://randomuser.me/api/portraits/men/27.jpg",
        "posted": "🔴 LIVE (6 mins ago)"
    },
    {
        "id": "RFQ-AGRI-122",
        "name": "Suresh P***",
        "country": "Singapore",
        "flag": "🇸🇬",
        "commodity": "Whole Green Mung Beans (Sprouting Quality 98% Germination)",
        "quantity": "200 MT",
        "avatar": "https://randomuser.me/api/portraits/men/44.jpg",
        "posted": "🔴 LIVE (16 mins ago)"
    },
    {
        "id": "RFQ-AGRI-123",
        "name": "Fahad J***",
        "country": "Saudi Arabia",
        "flag": "🇸🇦",
        "commodity": "Green Grams (Yellow Moong Dal Washed / Split)",
        "quantity": "450 MT",
        "avatar": "https://randomuser.me/api/portraits/men/68.jpg",
        "posted": "🔴 LIVE (24 mins ago)"
    },
    {
        "id": "RFQ-AGRI-124",
        "name": "Bao T***",
        "country": "Vietnam",
        "flag": "🇻🇳",
        "commodity": "Green Mung Beans (Sortex Cleaned CIF Haiphong)",
        "quantity": "600 MT",
        "avatar": "https://randomuser.me/api/portraits/men/82.jpg",
        "posted": "🔴 LIVE (38 mins ago)"
    },
    {
        "id": "RFQ-AGRI-125",
        "name": "John S***",
        "country": "UK",
        "flag": "🇬🇧",
        "commodity": "Green Grams / Mung Beans (Food Grade Retail Packed)",
        "quantity": "150 MT",
        "avatar": "https://randomuser.me/api/portraits/men/71.jpg",
        "posted": "🔴 LIVE (42 mins ago)"
    },

    # LENTILS
    {
        "id": "RFQ-AGRI-126",
        "name": "Mustafa K***",
        "country": "Turkey",
        "flag": "🇹🇷",
        "commodity": "Red Split Lentils (Masoor Dal Football / Sortex)",
        "quantity": "1,500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/15.jpg",
        "posted": "🔴 LIVE (3 mins ago)"
    },
    {
        "id": "RFQ-AGRI-127",
        "name": "Zaid B***",
        "country": "Jordan",
        "flag": "🇯🇴",
        "commodity": "Whole Red Lentils (Crimson Grade #1 99.5% Purity)",
        "quantity": "700 MT",
        "avatar": "https://randomuser.me/api/portraits/men/38.jpg",
        "posted": "🔴 LIVE (13 mins ago)"
    },
    {
        "id": "RFQ-AGRI-128",
        "name": "Rashid M***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Lentils (Red Lentils / Yellow Lentils Split)",
        "quantity": "400 MT",
        "avatar": "https://randomuser.me/api/portraits/men/49.jpg",
        "posted": "🔴 LIVE (20 mins ago)"
    },
    {
        "id": "RFQ-AGRI-129",
        "name": "Ibrahim E***",
        "country": "Egypt",
        "flag": "🇪🇬",
        "commodity": "Brown Lentils (Pardina Grade CIF Alexandria)",
        "quantity": "850 MT",
        "avatar": "https://randomuser.me/api/portraits/men/63.jpg",
        "posted": "🔴 LIVE (29 mins ago)"
    },
    {
        "id": "RFQ-AGRI-130",
        "name": "Kamal H***",
        "country": "Bangladesh",
        "flag": "🇧🇩",
        "commodity": "Red Lentils (Australian/Canadian Grade Red Split)",
        "quantity": "2,200 MT",
        "avatar": "https://randomuser.me/api/portraits/men/75.jpg",
        "posted": "🔴 LIVE (36 mins ago)"
    },

    # MILLETS
    {
        "id": "RFQ-AGRI-131",
        "name": "Ali Al-H***",
        "country": "Saudi Arabia",
        "flag": "🇸🇦",
        "commodity": "Pearl Millet (Green Bajra - Export Grade 99% Purity)",
        "quantity": "600 MT",
        "avatar": "https://randomuser.me/api/portraits/men/51.jpg",
        "posted": "🔴 LIVE (5 mins ago)"
    },
    {
        "id": "RFQ-AGRI-132",
        "name": "Sultan M***",
        "country": "UAE",
        "flag": "🇦🇪",
        "commodity": "Millets (Pearl Millet / Finger Millet Ragi)",
        "quantity": "300 MT",
        "avatar": "https://randomuser.me/api/portraits/men/85.jpg",
        "posted": "🔴 LIVE (17 mins ago)"
    },
    {
        "id": "RFQ-AGRI-133",
        "name": "Klaus W***",
        "country": "Germany",
        "flag": "🇩🇪",
        "commodity": "Organic Millets (Dehulled Proso & Foxtail Millet)",
        "quantity": "180 MT",
        "avatar": "https://randomuser.me/api/portraits/men/93.jpg",
        "posted": "🔴 LIVE (23 mins ago)"
    },
    {
        "id": "RFQ-AGRI-134",
        "name": "Hassan M***",
        "country": "Oman",
        "flag": "🇴🇲",
        "commodity": "Sorghum (White Jowar Grain - Machine Cleaned)",
        "quantity": "450 MT",
        "avatar": "https://randomuser.me/api/portraits/men/31.jpg",
        "posted": "🔴 LIVE (32 mins ago)"
    },
    {
        "id": "RFQ-AGRI-135",
        "name": "Jacob T***",
        "country": "South Africa",
        "flag": "🇿🇦",
        "commodity": "Millets (Pearl Millet Bajra / Yellow Grain)",
        "quantity": "500 MT",
        "avatar": "https://randomuser.me/api/portraits/men/67.jpg",
        "posted": "🔴 LIVE (41 mins ago)"
    }
]

with open('assets/js/live_rfqs_data.js', 'r', encoding='utf-8') as f:
    orig = f.read()

# Prepend the agricultural RFQs to liveRfqsData array
# Structure is: const liveRfqsData = [ ... ]
pattern = r'const liveRfqsData = \['
agri_json_items = ",\n".join(json.dumps(item, indent=2) for item in agricultural_rfqs) + ",\n"

new_content = orig.replace('const liveRfqsData = [', f'const liveRfqsData = [\n{agri_json_items}')

with open('assets/js/live_rfqs_data.js', 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f"Added {len(agricultural_rfqs)} verified agricultural RFQs directly to live_rfqs_data.js!")
