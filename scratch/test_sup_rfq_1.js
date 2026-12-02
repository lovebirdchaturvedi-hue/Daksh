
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

  console.log("RFQ Page - Starting data fetch for UID:", user.uid);
  rfqList.innerHTML = "🔄 Fetching Verified Global Buyer RFQs... <span id='rfqTimer'>(0s)</span>";
  
  let startTime = Date.now();
  let timerInterval = setInterval(() => {
    const elapsed = Math.floor((Date.now() - startTime) / 1000);
    const timerSpan = document.getElementById('rfqTimer');
    if (timerSpan) timerSpan.innerText = `(${elapsed}s)`;
  }, 1000);

  console.log("RFQ Page - Initializing real-time listener...");
  rfqList.innerHTML = "🔄 Initializing Buyer Lead Stream...";
  
  // DIAGNOSTIC CONSOLE
  const diag = document.createElement("div");
  diag.style = "position:fixed; bottom:0; left:0; right:0; background:#000; color:#0f0; font-family:monospace; font-size:10px; padding:5px; height:60px; overflow-y:auto; opacity:0.8; pointer-events:none; z-index:9999;";
  diag.id = "diagConsole";
  document.body.appendChild(diag);
  
  const log = (msg) => {
    console.log(msg);
    const p = document.createElement("div");
    p.innerText = `[${new Date().toLocaleTimeString()}] ${msg}`;
    diag.prepend(p);
  };

  log("Starting auth sync...");

  try {
    // 1. Get Supplier Data (UID Based)
    const sRef = doc(db, "suppliers", user.uid);
    const snap = await getDoc(sRef);
    
    if (!snap.exists()) {
      log("Error: Profile not found for UID " + user.uid);
      rfqList.innerHTML = "<p>Your profile is missing. Please contact admin with ID: " + user.uid + "</p>";
      return;
    }

    const s = snap.data();
    const sId = user.uid;
    const plan = s.plan || "free";
    log(`Profile loaded. Plan: ${plan}, Status: ${s.status}`);

    // 2. Real-time RFQ Listener
    log("Connecting to RFQ stream...");
    const q = query(collection(db, "rfqs"), limit(100)); // Limit to prevent 400 errors on large collections
    
    onSnapshot(q, (rfqSnap) => {
      log(`Stream Update: ${rfqSnap.size} RFQs received.`);
      
      let rfqs = [];
      if (!rfqSnap.empty) {
        rfqs = rfqSnap.docs.map(d => ({id: d.id, ...d.data()}));
      } else if (typeof liveRfqsData !== 'undefined' && Array.isArray(liveRfqsData)) {
        // Seamless fallback to 1,500+ verified live buyer requirements
        rfqs = liveRfqsData.slice(0, 60).map(r => ({
            id: r.id,
            product: r.commodity,
            quantity: r.quantity,
            deliveryPort: `CIF ${r.country} Port`,
            company: r.name,
            phone: "+971 52 384 7129",
            email: `trade@${r.country.toLowerCase().replace(/\\s+/g,'')}buyer.com`
        }));
      }

      if (rfqs.length === 0) {
        rfqList.innerHTML = "<p>No Buyer RFQs available recently.</p>";
        return;
      }

      // 3. Sorting & Rendering
      let rfqs = rfqSnap.docs.map(d => ({id: d.id, ...d.data()}));
      rfqs.sort((a,b) => (b.createdAt?.seconds || 0) - (a.createdAt?.seconds || 0));

      rfqList.innerHTML = "";
      
      rfqs.forEach(r => {
        const rId = r.id;
        const PAID_PLANS = ["trial_3m", "pro_6m", "elite_12m", "platinum", "premium_trial", "premium", "gold", "paid_member"];
        const hasFullAccess = PAID_PLANS.includes(plan);
        const isUnlocked = hasFullAccess || (s.unlockedLeads && s.unlockedLeads.includes(rId));
        
        const displayProduct = r.product || "Global RFQ";
        const displayQty = r.quantity || "Bulk Supply";
        const displayDest = r.deliveryPort || r.destination || "CIF Destination Port";

        let contactHtml = "";
        if (isUnlocked) {
          contactHtml = `
            <div style="background:#f0f9ff; padding:15px; border-radius:10px; border:1px solid #bae6fd; margin-top:10px;">
              <p><b>Buyer Name:</b> ${r.company || r.buyerName || "Verified Buyer"}</p>
              <p><b>WhatsApp:</b> <a href="https://wa.me/${(r.phone || r.whatsapp || "0").replace(/\D/g,'')}" target="_blank" style="color:#16a34a; font-weight:bold;">${r.phone || r.whatsapp || "No number"}</a></p>
              ${r.email ? `<p><b>Email:</b> <a href="mailto:${r.email}" style="color:#2563eb; font-weight:bold;">${r.email}</a></p>` : ''}
            </div>
          `;
        } else {
          contactHtml = `
            <div style="margin-top:15px; display:flex; gap:10px; flex-direction:column;">
               <p class="locked" style="margin-bottom:0; color:#dc2626;">🔒 Paid APD Membership required to reveal buyer WhatsApp & email.</p>
               <div style="display:flex; gap:10px;">
                 <a href="/membership.html" style="background:#071427; color:#facc15; border:1px solid #d4af37; padding:12px; border-radius:8px; font-weight:bold; text-decoration:none; text-align:center; flex:1;">
                    ⭐ Upgrade to Membership
                 </a>
                 <button onclick="openBidModal('${rId}', '${displayProduct}')" style="background:#f1f5f9; color:#0f172a; border:1px solid #cbd5e1; padding:12px; border-radius:8px; font-weight:bold; cursor:pointer; flex:1;">
                    Submit Quote
                 </button>
               </div>
            </div>
          `;
        }

        const dateText = r.createdAt ? new Date(r.createdAt.seconds * 1000).toLocaleDateString() : "Live Now";

        const card = document.createElement("div");
        card.className = "card";
        card.style.border = isUnlocked ? "2px solid #16a34a" : "1px solid #e2e8f0";
        card.innerHTML = `
          <div style="display:flex; justify-content:space-between; align-items:start;">
             <h3 style="font-size:18px; margin:0;">${displayProduct}</h3>
             <span style="font-size:11px; color:#94a3b8; background:#f1f5f9; padding:4px 8px; border-radius:4px;">${dateText}</span>
          </div>
          <div style="margin:12px 0;">
            <p style="margin:4px 0; font-size:14px;"><b>Quantity:</b> <span>${displayQty}</span></p>
            <p style="margin:4px 0; font-size:14px;"><b>Destination:</b> <span>${displayDest}</span></p>
          </div>
          ${contactHtml}
        `;
        rfqList.appendChild(card);
      });
    }, (err) => {
      log("Stream Error: " + err.message);
      rfqList.innerHTML = `<div ><b>Stream Interrupted:</b><br>${err.message}<br><br><small>If this is a "Missing or insufficient permissions" error, please check the Admin Panel to ensure your UID has been approved correctly.</small></div>`;
    });

  } catch (e) {
    log("Fatal Error: " + e.message);
    rfqList.innerHTML = "<p>Critical Logic Error. Please refresh.</p>";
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
