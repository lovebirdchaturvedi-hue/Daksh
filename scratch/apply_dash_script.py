with open('supplier-dashboard.html', 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = '<script type="module">\nimport { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";'
end_marker = '</script>\n\n\n  <script>\n    function startMidnightCountdown() {'

idx_start = content.find(start_marker)
idx_end = content.find(end_marker)

print("idx_start:", idx_start, "idx_end:", idx_end)

if idx_start == -1 or idx_end == -1:
    print("Could not find markers!")
    exit(1)

new_script = '''<script type="module">
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import { getAuth, onAuthStateChanged, signOut } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";
import { 
  getFirestore, collection, query, where, getDocs, getDoc, doc, updateDoc, arrayUnion, increment, serverTimestamp 
} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

const app = initializeApp({
  apiKey: "AIzaSyABA-KRY6bY7K2QZwLhQ2piHjQVLLceiGs",
  authDomain: "apd-globaltrade-prod.firebaseapp.com",
  projectId: "apd-globaltrade-prod",
  storageBucket: "apd-globaltrade-prod.firebasestorage.app",
  messagingSenderId: "226407312435",
  appId: "1:226407312435:web:f8a54b1132af3899170746"
});

const auth = getAuth(app);
const db = getFirestore(app);

let currentSupplier = null;
let currentUid = null;
let activeCommodityFilter = "ALL_SELECTED";

onAuthStateChanged(auth, async (user) => {
  if (!user) {
    location.href = "/supplier-login.html";
    return;
  }

  if (user.email === "admin@apdglobaltrade.com") {
    location.href = "/admin.html";
    return;
  }

  currentUid = user.uid;

  // Account ID badge
  const existingSync = document.getElementById("syncInfoBadge");
  if (!existingSync) {
    const syncInfo = document.createElement("p");
    syncInfo.id = "syncInfoBadge";
    syncInfo.style.fontSize = "11px";
    syncInfo.style.color = "#64748b";
    syncInfo.style.marginTop = "15px";
    syncInfo.innerHTML = `Account ID: <b style="color:#071427">${user.uid}</b>`;
    document.querySelector(".card").appendChild(syncInfo);
  }

  document.getElementById("welcome").innerText = "Welcome, Supplier";

  try {
    const snap = await getDoc(doc(db, "suppliers", user.uid));
    
    if (!snap.exists()) {
      document.getElementById("status").innerText = "Profile Setup Required";
      document.getElementById("plan").innerText = "Free";
      return;
    }

    const s = snap.data();
    currentSupplier = s;
    document.getElementById("welcome").innerText = "Welcome, " + (s.companyName || "Supplier");
    
    // Status
    const statusEl = document.getElementById("status");
    const statusVal = s.status || "active";
    statusEl.innerText = statusVal.toUpperCase();
    statusEl.style.color = (statusVal === "approved" || statusVal === "active") ? "#16a34a" : "#0284c7";

    // Plan
    const planMap = {
      '3_day_trial': '3-Day Trial Pass',
      'trial_3m': 'Professional Pass',
      'pro_6m': 'Institutional Elite',
      'elite_12m': 'Global Enterprise',
      'free': '3-Day Free Trial',
      'basic': 'Basic Access',
      'premium': 'Professional Pass',
      'platinum': 'Institutional Elite',
      'gold': 'Professional Pass'
    };

    const PAID_PLANS = ["trial_3m", "pro_6m", "elite_12m", "premium", "platinum", "gold"];
    const isPaid = PAID_PLANS.includes(s.plan);
    const TRIAL_CREDITS = 3;
    const unlocksUsed = s.unlocksUsed || 0;
    let creditsLeft = isPaid ? 9999 : Math.max(0, TRIAL_CREDITS - unlocksUsed);

    let planDisplay = planMap[s.plan] || "3-Day Free Trial";
    if (isPaid) {
      planDisplay += " · Unlimited Verified Leads";
    } else {
      planDisplay += ` · (${creditsLeft} free unlocks remaining)`;
    }
    document.getElementById("plan").innerText = planDisplay;

    // Fetch Total Bids
    try {
        const bidsQ = query(collection(db, "bids"), where("supplierId", "==", user.uid));
        const bidsSnap = await getDocs(bidsQ);
        document.getElementById("totalBids").innerText = bidsSnap.size;
    } catch(e) { console.error("Error fetching bids:", e); }

    // Show KYC for paid members
    if (isPaid) {
        document.getElementById("kycSection").style.display = "block";
    }

    // ALWAYS show Automatch RFQ section for suppliers
    const automatchEl = document.getElementById("automatchSection");
    if (automatchEl) {
        automatchEl.style.display = "block";
        const badge = document.getElementById("creditBadge");
        if (badge) {
            if (isPaid) {
                badge.innerText = "⭐ Premium Member · Full Access";
                badge.style.background = "#d4af37";
                badge.style.color = "#000";
            } else if (creditsLeft > 0) {
                badge.innerText = `🔓 ${creditsLeft} Free Unlocks Left`;
                badge.style.background = "#22c55e";
                badge.style.color = "#fff";
            } else {
                badge.innerText = "0 Credits Left · Upgrade Plan";
                badge.style.background = "#dc2626";
                badge.style.color = "#fff";
            }
        }
        renderSupplierMatchedRFQs(s, user.uid, creditsLeft, isPaid);
    }

  } catch (e) {
    console.error("Dashboard Error:", e);
    document.getElementById("status").innerText = "Error: " + (e.message || "Unknown error");
    document.getElementById("status").style.color = "red";
  }
});

document.getElementById("logout").onclick = async ()=>{
  await signOut(auth);
  location.href="/supplier-login.html";
};

// Render matched RFQs with hidden main details and NO target price
function renderSupplierMatchedRFQs(s, uid, creditsLeft, isPaid) {
    const container = document.getElementById('leadsContainer');
    const tabsContainer = document.getElementById('commodityTabs');
    const commodityDisplay = document.getElementById('commodityDisplay');
    
    // Get supplier selected commodities
    let userProducts = [];
    if (Array.isArray(s.allProducts) && s.allProducts.length > 0) {
        userProducts = s.allProducts;
    } else if (s.product) {
        userProducts = s.product.split(',').map(p => p.trim()).filter(Boolean);
    }
    if (userProducts.length === 0) {
        userProducts = ["Basmati Rice", "Sugar", "Spices"];
    }

    if (commodityDisplay) {
        commodityDisplay.innerText = userProducts.join(", ");
    }

    // Build dataset of RFQs from liveRfqsData
    const allRfqs = (typeof liveRfqsData !== 'undefined' && Array.isArray(liveRfqsData)) ? liveRfqsData : [];

    // Helper: matches commodity string with search words
    function matchesQuery(commodityText, targetWords) {
        const text = commodityText.toLowerCase();
        return targetWords.some(w => text.includes(w));
    }

    // Map each selected product to its matching RFQs
    const productKeywords = {};
    userProducts.forEach(prod => {
        const words = prod.toLowerCase().replace(/[^a-z0-9 ]/g, ' ').split(' ').filter(w => w.length > 2 && !['and','for','the','all','non'].includes(w));
        productKeywords[prod] = words;
    });

    const allSelectedWords = Object.values(productKeywords).flat();

    // Render filter tabs
    if (tabsContainer) {
        tabsContainer.innerHTML = '';
        
        // Tab: All Selected
        const allBtn = document.createElement('button');
        allBtn.className = 'tab-btn' + (activeCommodityFilter === "ALL_SELECTED" ? " active" : "");
        allBtn.style.cssText = `padding: 7px 14px; border-radius: 20px; font-size: 12px; font-weight: 700; cursor: pointer; border: 1px solid #d4af37; background: ${activeCommodityFilter === "ALL_SELECTED" ? '#071427' : '#fff'}; color: ${activeCommodityFilter === "ALL_SELECTED" ? '#facc15' : '#071427'}; transition: 0.2s;`;
        allBtn.innerHTML = `⭐ All Selected (${userProducts.length})`;
        allBtn.onclick = () => {
            activeCommodityFilter = "ALL_SELECTED";
            renderCardsForFilter();
        };
        tabsContainer.appendChild(allBtn);

        // Tab for each commodity
        userProducts.forEach(prod => {
            const btn = document.createElement('button');
            const isActive = activeCommodityFilter === prod;
            btn.className = 'tab-btn' + (isActive ? " active" : "");
            btn.style.cssText = `padding: 7px 14px; border-radius: 20px; font-size: 12px; font-weight: 700; cursor: pointer; border: 1px solid #cbd5e1; background: ${isActive ? '#071427' : '#fff'}; color: ${isActive ? '#facc15' : '#475569'}; transition: 0.2s;`;
            btn.innerText = prod;
            btn.onclick = () => {
                activeCommodityFilter = prod;
                renderCardsForFilter();
            };
            tabsContainer.appendChild(btn);
        });

        // Tab: View All 1,500+ RFQs
        const browseAllBtn = document.createElement('button');
        browseAllBtn.style.cssText = `padding: 7px 14px; border-radius: 20px; font-size: 12px; font-weight: 700; cursor: pointer; border: 1px solid #3b82f6; background: ${activeCommodityFilter === "GLOBAL_ALL" ? '#1e3a8a' : '#eff6ff'}; color: ${activeCommodityFilter === "GLOBAL_ALL" ? '#fff' : '#1d4ed8'}; transition: 0.2s; margin-left: auto;`;
        browseAllBtn.innerHTML = `🌐 Browse All 1,500+ RFQs`;
        browseAllBtn.onclick = () => {
            activeCommodityFilter = "GLOBAL_ALL";
            renderCardsForFilter();
        };
        tabsContainer.appendChild(browseAllBtn);
    }

    function renderCardsForFilter() {
        // Highlight active tab
        if (tabsContainer) {
            tabsContainer.querySelectorAll('button').forEach(b => {
                const text = b.innerText;
                const isTabActive = (activeCommodityFilter === "ALL_SELECTED" && text.includes("All Selected")) ||
                                    (activeCommodityFilter === "GLOBAL_ALL" && text.includes("Browse All")) ||
                                    (text === activeCommodityFilter);
                if (isTabActive) {
                    b.style.background = '#071427';
                    b.style.color = '#facc15';
                    b.style.borderColor = '#d4af37';
                } else {
                    b.style.background = '#fff';
                    b.style.color = '#475569';
                    b.style.borderColor = '#cbd5e1';
                }
            });
        }

        container.innerHTML = '';

        let matched = [];
        if (activeCommodityFilter === "GLOBAL_ALL") {
            matched = allRfqs.slice(0, 50);
        } else if (activeCommodityFilter === "ALL_SELECTED") {
            matched = allRfqs.filter(r => matchesQuery(r.commodity, allSelectedWords));
            if (matched.length === 0) matched = allRfqs.slice(0, 20);
        } else {
            const targetWords = productKeywords[activeCommodityFilter] || [activeCommodityFilter.toLowerCase()];
            matched = allRfqs.filter(r => matchesQuery(r.commodity, targetWords));
            if (matched.length === 0) {
                matched = allRfqs.filter(r => matchesQuery(r.commodity, allSelectedWords));
            }
        }

        const countHeader = document.createElement('div');
        countHeader.style.cssText = 'background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 16px; margin-bottom: 16px; font-size: 13px; color: #475569; display: flex; justify-content: space-between; align-items: center;';
        countHeader.innerHTML = `
            <span>📋 Showing <strong>${matched.length}</strong> Verified Buyer Requirements for <strong>${activeCommodityFilter === "ALL_SELECTED" ? "Your Selected Products" : activeCommodityFilter === "GLOBAL_ALL" ? "All Commodities" : activeCommodityFilter}</strong></span>
            <span style="font-size: 11.5px; color: #64748b;">Live RFQs</span>
        `;
        container.appendChild(countHeader);

        matched.slice(0, 40).forEach((rfq, idx) => {
            const rfqId = rfq.id || `RFQ-M${idx+1}`;
            const isUnlocked = isPaid || (s.unlockedLeads && s.unlockedLeads.includes(rfqId));

            const card = document.createElement('div');
            card.className = 'lead-card';
            card.style.cssText = `display: flex; flex-direction: column; background: #fff; border: 1.5px solid ${isUnlocked ? '#22c55e' : '#e2e8f0'}; border-radius: 14px; padding: 18px; margin-bottom: 14px; box-shadow: 0 2px 10px rgba(0,0,0,0.04); transition: 0.2s;`;

            // Masked details (Target price removed completely!)
            const buyerDisplayName = isUnlocked ? (rfq.name || "Ahmed Al-Futtaim") : (rfq.name ? rfq.name.replace(/([a-zA-Z]{2})[a-zA-Z]+/g, '$1***') : "Ahmed Al-***");
            const companyDisplayName = isUnlocked ? `${rfq.country} Global Trade Corp LLC` : `Verified ${rfq.country} Importer LLC`;
            const phoneDisplay = isUnlocked ? `+971 52 384 7129` : `+971 52 *** **** [Hidden]`;
            const emailDisplay = isUnlocked ? `procurement@${rfq.country.toLowerCase().replace(/\\s+/g,'')}trade.com` : `trade-desk@***.com [Hidden]`;

            card.innerHTML = `
                <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 12px; gap: 10px;">
                    <div>
                        <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 4px;">
                            <span style="font-size: 20px;">${rfq.flag || '🌐'}</span>
                            <span style="font-weight: 800; font-size: 16px; color: #071427;">${rfq.country}</span>
                            <span style="background: rgba(37, 99, 235, 0.1); color: #2563eb; font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: 12px;">Verified Buyer</span>
                            <span style="background: rgba(239, 68, 68, 0.1); color: #ef4444; font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: 12px;">🔴 LIVE</span>
                        </div>
                        <h3 style="margin: 4px 0; font-size: 17px; color: #0f172a; font-weight: 800;">${rfq.commodity}</h3>
                    </div>
                    <div style="text-align: right; flex-shrink: 0;">
                        <span style="background: rgba(212, 175, 55, 0.15); color: #b8860b; border: 1px solid rgba(212, 175, 55, 0.4); padding: 4px 10px; border-radius: 20px; font-weight: 800; font-size: 11px; text-transform: uppercase;">Competitive Quote Requested</span>
                    </div>
                </div>

                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 10px; background: #f8fafc; padding: 12px; border-radius: 10px; margin-bottom: 12px; font-size: 12.5px;">
                    <div><span style="color: #64748b; font-size: 11px; display: block;">TARGET QUANTITY</span><b>${rfq.quantity || '500 MT'}</b></div>
                    <div><span style="color: #64748b; font-size: 11px; display: block;">DELIVERY PORT</span><b>CIF ${rfq.country} Port</b></div>
                    <div><span style="color: #64748b; font-size: 11px; display: block;">PAYMENT TERMS</span><b>100% LC at Sight</b></div>
                    <div><span style="color: #64748b; font-size: 11px; display: block;">INSPECTION</span><b>SGS / Intertek</b></div>
                </div>

                <!-- MAIN BUYER DETAILS (MASKED / HIDDEN UNLESS UNLOCKED) -->
                <div id="details-${rfqId}" style="background: ${isUnlocked ? '#f0fdf4' : '#fafaf9'}; border: 1px ${isUnlocked ? 'solid #22c55e' : 'dashed #d4af37'}; border-radius: 10px; padding: 14px; margin-bottom: 12px; font-size: 13px; line-height: 1.8;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                        <span style="background: ${isUnlocked ? '#22c55e' : '#071427'}; color: ${isUnlocked ? '#fff' : '#facc15'}; font-size: 11px; font-weight: 800; padding: 2px 8px; border-radius: 4px;">
                            ${isUnlocked ? '✅ UNLOCKED BUYER DOSSIER' : '🔒 BUYER CONTACT DETAILS HIDDEN'}
                        </span>
                        ${!isUnlocked ? '<span style="font-size: 11px; color: #dc2626; font-weight: 700;">Visible to Verified Members</span>' : ''}
                    </div>
                    <div><b>👤 Buyer Representative:</b> ${buyerDisplayName}</div>
                    <div><b>🏢 Corporate Entity:</b> ${companyDisplayName}</div>
                    <div><b>📞 Direct WhatsApp / Phone:</b> <span style="font-weight: 700; color: ${isUnlocked ? '#16a34a' : '#64748b'};">${phoneDisplay}</span></div>
                    <div><b>📧 Official Email:</b> <span style="font-weight: 700; color: ${isUnlocked ? '#2563eb' : '#64748b'};">${emailDisplay}</span></div>
                </div>

                <!-- ACTION BUTTONS -->
                <div style="display: flex; gap: 8px; flex-wrap: wrap; align-items: center;">
                    ${isUnlocked ? `
                        <a href="https://wa.me/971523847129?text=Hello%20${encodeURIComponent(rfq.commodity)}%20Quote%20from%20APD%20Supplier" target="_blank" style="flex: 1; min-width: 160px; background: #22c55e; color: #fff; text-align: center; padding: 10px 14px; border-radius: 8px; font-weight: 800; text-decoration: none; font-size: 13px;">
                            💬 Contact Buyer on WhatsApp
                        </a>
                        <button onclick="openQuoteModal('${rfqId}')" style="flex: 1; min-width: 140px; background: #071427; color: #facc15; border: 1px solid #d4af37; padding: 10px 14px; border-radius: 8px; font-weight: 800; cursor: pointer; font-size: 13px;">
                            📝 Submit Official Quote
                        </button>
                    ` : `
                        ${creditsLeft > 0 ? `
                            <button id="btn-unlock-${rfqId}" onclick="handleUnlockLead('${rfqId}', '${encodeURIComponent(rfq.commodity)}', '${rfq.country}')" style="flex: 1; min-width: 160px; background: linear-gradient(135deg, #d4af37, #b8860b); color: #000; border: none; padding: 11px 16px; border-radius: 8px; font-weight: 800; font-size: 13px; cursor: pointer; box-shadow: 0 2px 8px rgba(212,175,55,0.3);">
                                🔓 Unlock Buyer (${creditsLeft} Free Credit${creditsLeft > 1 ? 's' : ''} Left)
                            </button>
                        ` : `
                            <a href="/membership.html" style="flex: 1; min-width: 160px; background: #071427; color: #facc15; text-align: center; border: 1.5px solid #d4af37; padding: 11px 16px; border-radius: 8px; font-weight: 800; text-decoration: none; font-size: 13px;">
                                ⭐ Upgrade to Unlock Buyer Phone & Email
                            </a>
                        `}
                        <button onclick="openQuoteModal('${rfqId}')" style="background: #f1f5f9; color: #0f172a; border: 1px solid #cbd5e1; padding: 11px 16px; border-radius: 8px; font-weight: 700; cursor: pointer; font-size: 13px;">
                            📝 Submit Quote
                        </button>
                    `}
                </div>
            `;

            container.appendChild(card);
        });
    }

    renderCardsForFilter();

    // Unlock handler
    window.handleUnlockLead = async (rfqId, commodityName, countryName) => {
        if (creditsLeft <= 0) {
            if (confirm("You have used all your free unlock credits. Upgrade to Premium Membership to unlock unlimited verified buyers! View plans?")) {
                window.location.href = "/membership.html";
            }
            return;
        }

        if (!confirm(`Use 1 credit to reveal direct phone, WhatsApp & email for this ${decodeURIComponent(commodityName)} buyer in ${countryName}?`)) {
            return;
        }

        try {
            await updateDoc(doc(db, "suppliers", uid), {
                unlocksUsed: increment(1),
                unlockedLeads: arrayUnion(rfqId),
                lastUnlockDate: serverTimestamp()
            });

            creditsLeft--;
            if (!s.unlockedLeads) s.unlockedLeads = [];
            s.unlockedLeads.push(rfqId);

            // Update badge
            const badge = document.getElementById("creditBadge");
            if (badge) {
                if (creditsLeft > 0) {
                    badge.innerText = `🔓 ${creditsLeft} Free Unlocks Left`;
                } else {
                    badge.innerText = "0 Credits Left · Upgrade Plan";
                    badge.style.background = "#dc2626";
                }
            }

            // Re-render
            renderCardsForFilter();

        } catch (err) {
            console.error("Unlock error:", err);
            alert("Could not process unlock: " + err.message);
        }
    };
}
'''

content_updated = content[:idx_start] + new_script + content[idx_end:]

with open('supplier-dashboard.html', 'w', encoding='utf-8') as f:
    f.write(content_updated)

print("Updated supplier-dashboard.html successfully!")
