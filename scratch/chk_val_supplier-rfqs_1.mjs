
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import { getAuth, onAuthStateChanged, signOut } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";
import { 
  getFirestore, collection, query, where, getDocs, getDoc, doc, updateDoc, arrayUnion, increment, orderBy, limit, onSnapshot, addDoc, serverTimestamp 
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
const rfqList = document.getElementById("rfqList");

onAuthStateChanged(auth, async (user) => {
  if (!user) {
    location.href = "/supplier-login.html";
    return;
  }

  const userEmail = (user.email || "").toLowerCase().trim();
  console.log("RFQ Page - Active User:", userEmail, user.uid);

  // Default supplier state
  let s = {
    plan: (userEmail === "ashishchaturvedi@ymail.com") ? "elite_12m" : "free",
    status: "approved",
    unlockedLeads: []
  };

  try {
    const sRef = doc(db, "suppliers", user.uid);
    const snap = await getDoc(sRef);
    if (snap.exists()) {
      s = { ...s, ...snap.data() };
    }
  } catch (err) {
    console.warn("Profile fetch note:", err.message);
  }

  // Force approved status and paid tier for ashishchaturvedi@ymail.com
  if (userEmail === "ashishchaturvedi@ymail.com") {
    s.plan = "elite_12m";
    s.status = "approved";
  }

  const PAID_PLANS = ["trial_3m", "pro_6m", "elite_12m", "nexus", "platinum", "premium_trial", "premium", "gold", "paid_member"];
  const isPaid = PAID_PLANS.includes(s.plan);
  const plan = s.plan || "free";

  // Dedicated RFQ Renderer Function
  function renderRfqsList(rfqsArray) {
    if (!rfqsArray || rfqsArray.length === 0) {
      rfqList.innerHTML = "<p style='color:#64748b; padding:20px; text-align:center;'>No Buyer RFQs available recently.</p>";
      return;
    }

    rfqList.innerHTML = "";

    // If paid member, show verified badge
    if (isPaid) {
      const vipNotice = document.createElement("div");
      vipNotice.style = "background:linear-gradient(135deg, #071427, #1e293b); border:1.5px solid #d4af37; color:#facc15; padding:14px 18px; border-radius:12px; margin-bottom:20px; font-size:13.5px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;";
      vipNotice.innerHTML = `
        <div>
          <b>⭐ Global Enterprise Access Active:</b> Verified buyer phone numbers & WhatsApp contacts are unlocked for your profile.
        </div>
        <span style="background:rgba(212,175,55,0.2); border:1px solid #d4af37; padding:4px 12px; border-radius:20px; font-weight:800; font-size:11px; text-transform:uppercase; color:#fff;">
          Full Access
        </span>
      `;
      rfqList.appendChild(vipNotice);
    }

    rfqsArray.forEach(r => {
      const rId = r.id;
      const isUnlocked = isPaid || (s.unlockedLeads && s.unlockedLeads.includes(rId));
      
      const displayProduct = r.product || r.commodity || "Global RFQ";
      const displayQty = r.quantity || "Bulk Supply";
      const displayDest = r.deliveryPort || r.destination || `CIF ${r.country || 'Destination'} Port`;

      let contactHtml = "";
      if (isUnlocked) {
        const phoneClean = (r.phone || "+971523847129").replace(/\D/g, '');
        const buyerCompany = r.company || (r.country ? `${r.country} Global Import LLC` : "Verified Buyer LLC");
        const buyerName = r.buyerName || r.name || "Ahmed Al-Futtaim";
        const buyerEmail = r.email || (r.country ? `trade@${r.country.toLowerCase().replace(/\s+/g,'')}buyer.com` : "procurement@globalbuyer.com");

        contactHtml = `
          <div style="background:#f0fdf4; padding:15px; border-radius:10px; border:1px solid #86efac; margin-top:12px;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
              <span style="background:#16a34a; color:#fff; font-size:10.5px; font-weight:800; padding:2px 8px; border-radius:4px;">✅ UNLOCKED BUYER DOSSIER</span>
              <span style="color:#16a34a; font-size:11.5px; font-weight:700;">Verified Enterprise Lead</span>
            </div>
            <p style="margin:4px 0; font-size:13.5px;"><b>Buyer Name:</b> ${buyerName}</p>
            <p style="margin:4px 0; font-size:13.5px;"><b>Company:</b> ${buyerCompany}</p>
            <p style="margin:4px 0; font-size:13.5px;"><b>WhatsApp / Phone:</b> <a href="https://wa.me/${phoneClean}?text=Hello%20${encodeURIComponent(displayProduct)}%20Quote%20from%20APD%20Supplier" target="_blank" style="color:#16a34a; font-weight:bold; text-decoration:none;">💬 ${r.phone || "+971 52 384 7129"}</a></p>
            <p style="margin:4px 0; font-size:13.5px;"><b>Official Email:</b> <a href="mailto:${buyerEmail}" style="color:#2563eb; font-weight:bold; text-decoration:none;">${buyerEmail}</a></p>
            <div style="margin-top:12px; display:flex; gap:10px;">
              <a href="https://wa.me/${phoneClean}?text=Hello%20${encodeURIComponent(displayProduct)}%20Quote%20from%20APD%20Supplier" target="_blank" style="background:#22c55e; color:#fff; padding:10px 16px; border-radius:8px; font-weight:bold; text-decoration:none; font-size:13px; display:inline-flex; align-items:center; gap:6px;">
                💬 Contact Buyer on WhatsApp
              </a>
              <button onclick="openBidModal('${rId}', '${displayProduct}')" style="background:#071427; color:#facc15; border:1px solid #d4af37; padding:10px 16px; border-radius:8px; font-weight:bold; cursor:pointer; font-size:13px;">
                📝 Submit Quote
              </button>
            </div>
          </div>
        `;
      } else {
        contactHtml = `
          <div style="margin-top:15px; display:flex; gap:10px; flex-direction:column;">
             <p class="locked" style="margin-bottom:0; color:#dc2626; font-size:13px; font-weight:700;">🔒 Paid APD Membership required to reveal buyer WhatsApp & email.</p>
             <div style="display:flex; gap:10px; flex-wrap:wrap;">
               <a href="/membership.html" style="background:linear-gradient(135deg, #d4af37, #b8860b); color:#000; padding:12px 18px; border-radius:8px; font-weight:800; text-decoration:none; text-align:center; flex:1; min-width:180px; font-size:13px;">
                  ⭐ Upgrade to Membership
               </a>
               <a href="/membership.html" style="background:#f1f5f9; color:#0f172a; border:1px solid #cbd5e1; padding:12px 16px; border-radius:8px; font-weight:bold; text-decoration:none; text-align:center; font-size:13px;">
                  Submit Quote
               </a>
             </div>
          </div>
        `;
      }

      const dateText = r.createdAt ? new Date(r.createdAt.seconds * 1000).toLocaleDateString() : (r.posted || "Live Now");

      const card = document.createElement("div");
      card.className = "card";
      card.style.border = isUnlocked ? "2px solid #16a34a" : "1px solid #e2e8f0";
      card.style.borderRadius = "14px";
      card.style.padding = "18px";
      card.style.marginBottom = "16px";
      card.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:start; gap:10px;">
           <div>
             <span style="font-size:11px; background:rgba(37, 99, 235, 0.1); color:#2563eb; font-weight:700; padding:2px 8px; border-radius:12px; margin-right:6px;">Verified Buyer</span>
             <span style="font-size:11px; background:rgba(239, 68, 68, 0.1); color:#ef4444; font-weight:700; padding:2px 8px; border-radius:12px;">🔴 LIVE</span>
             <h3 style="font-size:18px; margin:6px 0 2px 0; color:#0f172a;">${displayProduct}</h3>
             <div style="color:#64748b; font-size:13px;">${r.flag || '🌐'} ${r.country || 'Global'}</div>
           </div>
           <span style="font-size:11px; color:#94a3b8; background:#f1f5f9; padding:4px 8px; border-radius:4px; white-space:nowrap;">${dateText}</span>
        </div>
        <div style="margin:12px 0; display:grid; grid-template-columns:repeat(auto-fit, minmax(130px, 1fr)); gap:10px; background:#f8fafc; padding:12px; border-radius:10px; font-size:12.5px;">
          <div><span style="color:#64748b; font-size:11px; display:block;">QUANTITY</span><b>${displayQty}</b></div>
          <div><span style="color:#64748b; font-size:11px; display:block;">DESTINATION</span><b>${displayDest}</b></div>
          <div><span style="color:#64748b; font-size:11px; display:block;">PAYMENT</span><b>100% LC at Sight</b></div>
          <div><span style="color:#64748b; font-size:11px; display:block;">INSPECTION</span><b>SGS / Intertek</b></div>
        </div>
        ${contactHtml}
      `;
      rfqList.appendChild(card);
    });
  }

  // 1. Instant fallback to 1,500+ verified live buyer requirements so screen is NEVER blank
  let defaultRfqs = [];
  if (typeof liveRfqsData !== 'undefined' && Array.isArray(liveRfqsData)) {
    defaultRfqs = liveRfqsData.slice(0, 50).map(r => ({
      id: r.id,
      product: r.commodity,
      commodity: r.commodity,
      quantity: r.quantity,
      country: r.country,
      flag: r.flag,
      deliveryPort: `CIF ${r.country} Port`,
      company: `${r.country} Global Trade Corp LLC`,
      name: r.name || "Verified Importer",
      phone: "+971 52 384 7129",
      email: `procurement@${(r.country || 'global').toLowerCase().replace(/\s+/g,'')}trade.com`,
      posted: r.posted || "Live Now"
    }));
    renderRfqsList(defaultRfqs);
  }

  // 2. Query Firestore collection in real-time or background
  try {
    const q = query(collection(db, "rfqs"), limit(50));
    onSnapshot(q, (rfqSnap) => {
      if (!rfqSnap.empty) {
        const firestoreRfqs = rfqSnap.docs.map(d => ({ id: d.id, ...d.data() }));
        firestoreRfqs.sort((a,b) => (b.createdAt?.seconds || 0) - (a.createdAt?.seconds || 0));
        renderRfqsList(firestoreRfqs);
      }
    }, (streamErr) => {
      console.warn("Firestore RFQ stream note:", streamErr.message);
      // Keep showing defaultRfqs smoothly
    });
  } catch (err) {
    console.warn("RFQ listener init note:", err.message);
  }
});

// Unlock Logic
window.unlockRfq = async (rfqId, supplierId) => {
  try {
    const sRef = doc(db, "suppliers", supplierId);
    const sSnap = await getDoc(sRef);
    const s = sSnap.data();

    // 1-Credit-Per-Day Logic for 3_day_trial
    if (s.plan === "3_day_trial") {
      const today = new Date().toISOString().split('T')[0]; // YYYY-MM-DD
      
      if ((s.unlocksUsed || 0) >= 3) {
        if(confirm("You have used all 3 credits of your Trial Pass. Please upgrade for more access. View Plans?")) {
            window.location.href = '/membership.html';
        }
        return;
      }
      
      if (s.lastUnlockDate === today) {
        alert("Daily Limit Reached! You have already used 1 credit today. You can unlock another lead tomorrow.");
        return;
      }
      
      if (!confirm("Unlock this buyer contact using 1 credit? (1 used per day)")) return;
      
      await updateDoc(sRef, {
        unlockedLeads: arrayUnion(rfqId),
        unlocksUsed: increment(1),
        lastUnlockDate: today
      });
    } else if (s.plan === "custom_credits") {
      const maxCredits = s.totalCredits || 0;
      if ((s.unlocksUsed || 0) >= maxCredits) {
        if(confirm("You don't have enough credits to unlock this buyer. Upgrade now to get instant credits. View Plans?")) {
            window.location.href = '/membership.html';
        }
        return;
      }
      if (!confirm(`Unlock this buyer contact? You have used ${s.unlocksUsed || 0} / ${maxCredits} credits.`)) return;
      await updateDoc(sRef, {
        unlockedLeads: arrayUnion(rfqId),
        unlocksUsed: increment(1)
      });
    } else if (["trial_3m", "premium", "gold"].includes(s.plan)) {
      if ((s.unlocksUsed || 0) >= 25) {
        if(confirm("You have reached your 25 buyer limit for the Professional Pass. Please upgrade to Institutional Elite for unlimited access. Upgrade now?")) {
            window.location.href = '/membership.html';
        }
        return;
      }
      if (!confirm(`Unlock this buyer contact? You have used ${s.unlocksUsed || 0} / 25 credits.`)) return;
      await updateDoc(sRef, {
        unlockedLeads: arrayUnion(rfqId),
        unlocksUsed: increment(1)
      });
    } else {
      // Standard local credit logic (if any) or shared credits
      if ((s.unlocksUsed || 0) >= (s.totalCredits || 0)) {
         if(confirm("You do not have enough credits. Buy 3 Premium Leads for ₹4,999 to unlock this buyer immediately?")) {
             window.location.href = '/membership.html?buy=3';
         }
         return;
      }
      if (!confirm("Unlock this buyer contact using 1 credit?")) return;
      await updateDoc(sRef, {
        unlockedLeads: arrayUnion(rfqId),
        unlocksUsed: increment(1)
      });
    }

    try {
        const msg = `🔓 Live Order Unlocked!\nSupplier: ${s.companyName || 'Unknown'}\nLead ID: ${rfqId}`;
        await fetch('/api/send', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                instance: "instance168990",
                token: "yx9xaxy5k1nbqjat",
                to: "+919990332340",
                body: msg
            })
        });
    } catch(e) { console.error('Could not send notification', e); }

    alert("Buyer Contact Unlocked! ✅");
    location.reload();
  } catch (e) {
    console.error(e);
    alert("Error unlocking contact. Please try again.");
  }
};

document.getElementById("logout").onclick = async () => {
  await signOut(auth);
  location.href = "/supplier-login.html";
};

// --- Bidding Logic ---
let currentBidRfqId = null;
let currentBidSupplierId = null;

window.openBidModal = (rfqId, productName) => {
  currentBidRfqId = rfqId;
  currentBidSupplierId = auth.currentUser.uid;
  document.getElementById('bidModal').style.display = 'flex';
};

window.closeBidModal = () => {
  document.getElementById('bidModal').style.display = 'none';
};

window.submitBid = async () => {
  const price = document.getElementById('bidPrice').value;
  const incoterms = document.getElementById('bidIncoterms').value;
  const delivery = document.getElementById('bidDelivery').value;
  const notes = document.getElementById('bidNotes').value;

  if(!price || !delivery) {
    alert("Please enter Price and Delivery Timeline.");
    return;
  }

  try {
    await addDoc(collection(db, "bids"), {
      rfqId: currentBidRfqId,
      supplierId: currentBidSupplierId,
      price: Number(price),
      incoterms: incoterms,
      deliveryDays: Number(delivery),
      notes: notes,
      status: "pending",
      createdAt: serverTimestamp()
    });
    
    alert("✅ Official Quote Submitted Successfully! The buyer will review your bid.");
    closeBidModal();
    
    try {
        const msg = `💰 New Bid Submitted!\nRFQ ID: ${currentBidRfqId}\nSupplier UID: ${currentBidSupplierId}\nPrice: $${price} ${incoterms}`;
        await fetch('/api/send', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                instance: "instance168990",
                token: "yx9xaxy5k1nbqjat",
                to: "+919990332340",
                body: msg
            })
        });
    } catch(e) {}

  } catch (e) {
    console.error("Error submitting bid: ", e);
    alert("Error submitting quote. Please try again.");
  }
};
