
// import stubbed for syntax check
// import stubbed for syntax check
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

function withTimeout(promise, ms = 1500) {
  return Promise.race([
    promise,
    new Promise((_, reject) => setTimeout(() => reject(new Error("Timeout")), ms))
  ]);
}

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

  const userEmail = (user.email || "").toLowerCase().trim();
  let s = {
    companyName: (userEmail === "ashishchaturvedi@ymail.com") ? "APD Global Enterprise" : "Verified Exporter",
    email: userEmail,
    plan: (userEmail === "ashishchaturvedi@ymail.com") ? "enterprise_1yr" : "free",
    status: "approved",
    totalCredits: (userEmail === "ashishchaturvedi@ymail.com") ? 999 : 0,
    allProducts: ["Sugar ICUMSA 45", "Basmati Rice", "Maize", "Soybeans", "Pigeon Peas", "Indian Spices", "Edible Oil", "Wheat", "Chickpeas"],
    product: "Sugar ICUMSA 45, Basmati Rice, Maize, Soybeans, Pigeon Peas, Indian Spices, Edible Oil, Wheat, Chickpeas"
  };

  // 1. Resilient matching from masterSuppliersData
  if (typeof masterSuppliersData !== 'undefined' && Array.isArray(masterSuppliersData)) {
    const matched = masterSuppliersData.find(m => (m.id && m.id === user.uid) || ((m.email || '').toLowerCase() === userEmail));
    if (matched) s = { ...s, ...matched };
  }

  // 2. Resilient matching from apd_recent_signups in localStorage
  try {
    const recent = JSON.parse(localStorage.getItem('apd_recent_signups') || '[]');
    const localMatch = recent.find(r => (r.id && r.id === user.uid) || ((r.email || '').toLowerCase() === userEmail));
    if (localMatch) s = { ...s, ...localMatch };
  } catch(e){}

  // 3. Match from Firestore
  try {
    const snap = await withTimeout(getDoc(doc(db, "suppliers", user.uid)), 1500);
    if (snap.exists()) {
      s = { ...s, ...snap.data() };
    }
  } catch (err) {
    console.warn("Supplier profile fetch note:", err.message);
  }

  // Ensure ashishchaturvedi@ymail.com is always Global Enterprise (1-Year Plan)
  if (userEmail === "ashishchaturvedi@ymail.com") {
    s.plan = "enterprise_1yr";
    s.status = "approved";
    s.companyName = s.companyName || "APD Global Enterprise";
    s.totalCredits = 999;
  }

  currentSupplier = s;
    const companyName = s.companyName || (userEmail.split('@')[0].toUpperCase() + " TRADING CORP");
  const welcomeEl = document.getElementById("welcome");
  if (welcomeEl) welcomeEl.innerText = companyName;

  // Update profile commodity summary
  const prodSummary = document.getElementById("profileCommoditySummary");
  if (prodSummary) {
    const prods = (s.allProducts && s.allProducts.length > 0) ? s.allProducts.join(", ") : (s.productsString || s.product || "Sugar, Rice, Maize, Spices");
    prodSummary.innerText = prods;
    prodSummary.title = prods;
  }

  // Trigger VIP Welcome Modal if newly signed up or first visit
  checkAndShowVipWelcomeModal(companyName);

  // Status
  const statusEl = document.getElementById("status");
  const statusVal = s.status || "active";
  statusEl.innerText = statusVal.toUpperCase();
  statusEl.style.color = (statusVal === "approved" || statusVal === "active") ? "#16a34a" : "#0284c7";

  // Plan (Strictly 1-Year Core Plans)
  const planMap = {
    'enterprise_1yr': '🏆 Global Enterprise ($2,499 / 1 Yr)',
    'elite_12m': '🏆 Global Enterprise ($2,499 / 1 Yr)',
    'elite_1yr': '⭐ Elite Corridor ($999 / 1 Yr)',
    'pro_6m': '⭐ Elite Corridor ($999 / 1 Yr)',
    'verified_1yr': '✨ Verified Supplier ($299 / 1 Yr)',
    'trial_3m': '✨ Verified Supplier ($299 / 1 Yr)',
    'custom_credits': 'Custom Credits',
    'free': 'Standard Account (Browse Only)'
  };

  const PAID_PLANS = ["enterprise_1yr", "elite_12m", "elite_1yr", "pro_6m", "verified_1yr", "trial_3m", "custom_credits", "paid_member"];
  const isPaid = PAID_PLANS.includes(s.plan) || s.plan === "enterprise_1yr" || s.plan === "elite_12m";

  let planDisplay = isPaid ? `⭐ Institutional Member (${planMap[s.plan] || 'Paid Member'})` : "Standard Account (Browse Only)";
  document.getElementById("plan").innerText = planDisplay;

  // Fetch Total Bids with timeout protection
  try {
      const bidsQ = query(collection(db, "bids"), where("supplierId", "==", user.uid));
      const bidsSnap = await withTimeout(getDocs(bidsQ), 1500);
      document.getElementById("totalBids").innerText = bidsSnap.size;
  } catch(e) {
      document.getElementById("totalBids").innerText = "0";
  }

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
          } else {
              badge.innerText = "🔒 Membership Required to Reveal Contacts";
              badge.style.background = "#071427";
              badge.style.border = "1px solid #d4af37";
              badge.style.color = "#facc15";
          }
      }
      renderSupplierMatchedRFQs(s, user.uid, isPaid);
  }
});

document.getElementById("logout").onclick = async ()=>{
  await signOut(auth);
  location.href="/supplier-login.html";
};

// Render matched RFQs with hidden main details and NO target price (No free unlocks)
function renderSupplierMatchedRFQs(s, uid, isPaid) {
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

    // Helper: matches commodity string with search words (supports root stems, e.g. millet/millets, pea/peas, bean/beans)
    function matchesQuery(commodityText, targetWords) {
        const text = commodityText.toLowerCase();
        return targetWords.some(w => {
            if (text.includes(w)) return true;
            if (w.endsWith('s') && w.length > 4 && text.includes(w.slice(0, -1))) return true;
            if (!w.endsWith('s') && text.includes(w + 's')) return true;
            return false;
        });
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
            const phoneDisplay = isUnlocked ? `+971 52 384 7129` : `+971 52 *** **** [Locked]`;
            const emailDisplay = isUnlocked ? `procurement@${rfq.country.toLowerCase().replace(/\s+/g,'')}trade.com` : `trade-desk@***.com [Locked]`;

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

                <!-- MAIN BUYER DETAILS (STRICTLY LOCKED UNLESS PAID MEMBER) -->
                <div id="details-${rfqId}" style="background: ${isUnlocked ? '#f0fdf4' : '#fafaf9'}; border: 1px ${isUnlocked ? 'solid #22c55e' : 'dashed #d4af37'}; border-radius: 10px; padding: 14px; margin-bottom: 12px; font-size: 13px; line-height: 1.8;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                        <span style="background: ${isUnlocked ? '#22c55e' : '#071427'}; color: ${isUnlocked ? '#fff' : '#facc15'}; font-size: 11px; font-weight: 800; padding: 2px 8px; border-radius: 4px;">
                            ${isUnlocked ? '✅ UNLOCKED BUYER DOSSIER' : '🔒 BUYER CONTACT DETAILS LOCKED'}
                        </span>
                        ${!isUnlocked ? '<span style="font-size: 11px; color: #dc2626; font-weight: 800;">Requires Paid APD Membership</span>' : ''}
                    </div>
                    <div><b>👤 Buyer Representative:</b> ${buyerDisplayName}</div>
                    <div><b>🏢 Corporate Entity:</b> ${companyDisplayName}</div>
                    <div><b>📞 Direct WhatsApp / Phone:</b> <span style="font-weight: 700; color: ${isUnlocked ? '#16a34a' : '#64748b'};">${phoneDisplay}</span></div>
                    <div><b>📧 Official Email:</b> <span style="font-weight: 700; color: ${isUnlocked ? '#2563eb' : '#64748b'};">${emailDisplay}</span></div>
                </div>

                <!-- ACTION BUTTONS -->
                <div style="display: flex; gap: 8px; flex-wrap: wrap; align-items: center;">
                    ${isUnlocked ? `
                        <a href="https://wa.me/971523847129?text=Hello%20${encodeURIComponent(rfq.commodity)}%20Quote%20from%20APD%20Supplier" target="_blank" style="flex: 1; min-width: 160px; background: #22c55e; color: #fff; text-align: center; padding: 12px 14px; border-radius: 8px; font-weight: 800; text-decoration: none; font-size: 13px;">
                            💬 Contact Buyer on WhatsApp
                        </a>
                        <button onclick="openQuoteModal('${rfqId}')" style="flex: 1; min-width: 140px; background: #071427; color: #facc15; border: 1px solid #d4af37; padding: 12px 14px; border-radius: 8px; font-weight: 800; cursor: pointer; font-size: 13px;">
                            📝 Submit Official Quote
                        </button>
                    ` : `
                        <a href="/membership.html" style="flex: 1; min-width: 200px; background: linear-gradient(135deg, #d4af37, #b8860b); color: #000; text-align: center; border: none; padding: 12px 18px; border-radius: 8px; font-weight: 900; text-decoration: none; font-size: 13px; box-shadow: 0 4px 12px rgba(212,175,55,0.3); display: flex; align-items: center; justify-content: center; gap: 6px;">
                            <span>⭐</span> Upgrade to Membership to Unlock Buyer WhatsApp & Email
                        </a>
                        <a href="/membership.html" style="background: #f1f5f9; color: #0f172a; border: 1px solid #cbd5e1; padding: 12px 16px; border-radius: 8px; font-weight: 700; text-decoration: none; font-size: 13px;">
                            📝 Submit Quote
                        </a>
                    `}
                </div>
            `;

            container.appendChild(card);
        });
    }

    renderCardsForFilter();
}

// VIP Welcome Modal Handlers
window.closeVipWelcomeModal = function() {
  const modal = document.getElementById('vipWelcomeModal');
  if (modal) modal.style.display = 'none';
  sessionStorage.setItem('apd_vip_modal_dismissed', 'true');
  const rfqSec = document.getElementById('automatchSection');
  if (rfqSec) rfqSec.scrollIntoView({ behavior: 'smooth' });
};

function checkAndShowVipWelcomeModal(companyName) {
  const urlParams = new URLSearchParams(window.location.search);
  const isNewSignup = urlParams.get('signup') === 'success' || urlParams.get('welcome') === '1';
  const alreadySeen = sessionStorage.getItem('apd_vip_modal_dismissed');

  if (isNewSignup || (!alreadySeen && (!currentSupplier || currentSupplier.plan === 'free'))) {
    const modal = document.getElementById('vipWelcomeModal');
    const modalComp = document.getElementById('modalCompanyName');
    if (modalComp && companyName) modalComp.innerText = companyName;
    if (modal) {
      modal.style.display = 'flex';
    }
  }
}
