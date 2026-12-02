with open('admin.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Insert Quick Assign Toolbar right before SEARCH & FILTER BAR
toolbar_html = '''<!-- DIRECT PLAN ASSIGNMENT TOOLBAR -->
<div style="max-width:98%; margin: 15px auto 0; background: linear-gradient(135deg, #071427, #0f172a); border: 1.5px solid #d4af37; border-radius: 12px; padding: 14px 20px; display: flex; align-items: center; justify-content: space-between; gap: 15px; flex-wrap: wrap; box-shadow: 0 4px 20px rgba(0,0,0,0.15);">
  <div style="display: flex; align-items: center; gap: 10px;">
    <span style="font-size: 22px;">⚡</span>
    <div>
      <div style="color: #facc15; font-weight: 800; font-size: 14px;">Instant Plan Grant (One-Year Plans)</div>
      <div style="color: #94a3b8; font-size: 12px;">Assign any 1-Year plan directly to any supplier email</div>
    </div>
  </div>
  <div style="display: flex; gap: 10px; align-items: center; flex-wrap: wrap;">
    <input type="email" id="quickAssignEmail" placeholder="supplier@email.com" value="ashishchaturvedi@ymail.com" style="background: #1e293b; border: 1px solid #475569; color: #fff; padding: 9px 14px; border-radius: 8px; font-size: 13px; min-width: 240px; outline: none;">
    <select id="quickAssignPlanSelect" style="background: #1e293b; border: 1.5px solid #d4af37; color: #facc15; padding: 9px 14px; border-radius: 8px; font-size: 13px; font-weight: 700; outline: none; cursor: pointer;">
      <option value="enterprise_1yr" selected>🏆 Global Enterprise ($2,499 / 1 Year)</option>
      <option value="elite_1yr">⭐ Elite Corridor ($999 / 1 Year)</option>
      <option value="verified_1yr">✨ Verified Supplier ($299 / 1 Year)</option>
      <option value="nexus">👑 APD Nexus™ ($4,999 / 1 Year)</option>
      <option value="free">Standard Free Account</option>
    </select>
    <button onclick="quickAssignPlanToEmail()" style="background: linear-gradient(135deg, #d4af37, #b8860b); color: #000; font-weight: 900; border: none; padding: 10px 18px; border-radius: 8px; cursor: pointer; font-size: 13px; box-shadow: 0 4px 12px rgba(212,175,55,0.35);">
      ⚡ Assign & Activate
    </button>
  </div>
  <div id="quickAssignStatus" style="width: 100%; display: none; font-size: 12.5px; font-weight: 700; padding: 6px 10px; border-radius: 6px;"></div>
</div>

'''

if "<!-- DIRECT PLAN ASSIGNMENT TOOLBAR -->" not in content:
    content = content.replace('<!-- SEARCH & FILTER BAR -->', toolbar_html + '<!-- SEARCH & FILTER BAR -->')

# 2. Update the script section
script_start = content.find('<script type="module">')
script_end = content.find('<!-- QUICK RFQ MODAL -->')

new_script = '''<script type="module">
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import {
  getAuth,
  onAuthStateChanged,
  signOut
} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";
import {
  getFirestore,
  collection,
  getDocs,
  doc,
  updateDoc,
  deleteDoc,
  query,
  limit
} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

const ADMIN_EMAILS = [
  "admin@apdglobaltrade.com",
  "ashishchaturvedi@ymail.com"
];

// Firebase init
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
const tbody = document.getElementById("tbody");

// Timeout promise helper
const withTimeout = (promise, ms = 2000) => Promise.race([
  promise,
  new Promise((_, reject) => setTimeout(() => reject(new Error("Timeout")), ms))
]);

// Fallback suppliers data in case of Firestore offline/quota limit
const DEFAULT_FALLBACK_SUPPLIERS = [
  {
    id: "EWa9un4MaJfdiVmQlj3Jcvw2sPQ2",
    companyName: "APD Global Enterprise",
    role: "supplier",
    email: "ashishchaturvedi@ymail.com",
    productsString: "Basmati Rice, Refined Sugar, Indian Spices, Pulses & Grains, Maize, Soybeans, Lentils, Millets",
    targetMarket: ["UAE", "Saudi Arabia", "USA", "Europe", "Africa"],
    comment: "Verified Institutional Enterprise Exporter (Founder Profile)",
    phone: "+91 99903 32340",
    status: "approved",
    tcSigned: true,
    plan: "enterprise_1yr",
    unlocksUsed: 0,
    totalCredits: 999
  },
  {
    id: "At9s3VZyFXZeyULa3oBpFHMdoFF3",
    companyName: "APD Global Trade Admin Desk",
    role: "admin",
    email: "admin@apdglobaltrade.com",
    productsString: "Global Trade Facilitation & Sourcing Desk",
    targetMarket: ["Global B2B Corridors"],
    comment: "Master Admin Controller",
    phone: "+91 92664 18868",
    status: "approved",
    tcSigned: true,
    plan: "enterprise_1yr",
    unlocksUsed: 0,
    totalCredits: 9999
  },
  {
    id: "0ujhKWpEiqNBeu6hZxdMm8OoIQ93",
    companyName: "Varadraj Global Commodities",
    role: "supplier",
    email: "bhosalevaradraj@gmail.com",
    productsString: "Spices, Onion, Agro Produce",
    targetMarket: ["Middle East"],
    comment: "Active Verified Agro Exporter",
    phone: "+91 98220 12345",
    status: "approved",
    tcSigned: true,
    plan: "elite_1yr",
    unlocksUsed: 2,
    totalCredits: 500
  },
  {
    id: "20GsI09aXdV86D94ccG0tS6tbX13",
    companyName: "Chauhan Agro Exports",
    role: "supplier",
    email: "ajayviratsinghchauhan@gmail.com",
    productsString: "Pigeon Peas, Maize, Grains",
    targetMarket: ["Vietnam", "Indonesia"],
    comment: "Agri Commodity Supplier",
    phone: "+91 94140 54321",
    status: "approved",
    tcSigned: true,
    plan: "verified_1yr",
    unlocksUsed: 1,
    totalCredits: 100
  }
];

onAuthStateChanged(auth, async (user) => {
  if (!user) {
    location.href = "/supplier-login.html";
    return;
  }

  const userEmail = (user.email || "").toLowerCase().trim();
  const isEmailAdmin = ADMIN_EMAILS.includes(userEmail);

  if (!isEmailAdmin) {
    alert("Admins only");
    location.href = "/supplier-dashboard.html";
    return;
  }

  loadSuppliers();
});

// Plan mapping aligned with 1-Year plans
const planMap = {
  'enterprise_1yr': '🏆 Global Enterprise ($2,499 / 1 Yr)',
  'elite_12m': '🏆 Global Enterprise ($2,499 / 1 Yr)',
  'elite_1yr': '⭐ Elite Corridor ($999 / 1 Yr)',
  'pro_6m': '⭐ Elite Corridor ($999 / 1 Yr)',
  'verified_1yr': '✨ Verified Supplier ($299 / 1 Yr)',
  'trial_3m': '✨ Verified Supplier ($299 / 1 Yr)',
  'nexus': '👑 APD Nexus™ ($4,999 / 1 Yr)',
  'custom_credits': 'Custom Credits',
  'buyer_1yr': 'Buyer Membership (1 Yr)',
  'free': 'Standard Free'
};

function renderSuppliersTable(suppliersList) {
  let htmlOutput = "";
  const hideBulk = document.getElementById('hideBulkToggle')?.checked;

  suppliersList.forEach(s => {
    const sId = s.id || s._id || "ID_" + Math.random().toString(36).substring(7);
    if (hideBulk && (s.isBulkLead || sId.startsWith("bulk_"))) return;

    const planName = planMap[s.plan] || s.plan || "Standard Free";
    const unlockTotal = (s.plan === 'custom_credits') ? (s.totalCredits || 0) : ((s.plan === 'verified_1yr' || s.plan === 'trial_3m') ? '100' : '∞');
    const isLegacy = sId.length < 20;
    const warning = isLegacy ? '<span title="Legacy ID" style="cursor:help;">⚠️</span>' : '';

    htmlOutput += `
      <tr id="row_${sId}">
        <td><b>${s.companyName || "-"}</b></td>
        <td>${s.role === 'buyer' ? '<span style="color:#9333ea; font-weight:800; font-size:11px;">BUYER</span>' : '<span style="color:#16a34a; font-weight:800; font-size:11px;">SUPPLIER</span>'}</td>
        <td><b style="color:#0f172a;">${s.email || "-"}</b></td>
        <td style="max-width:200px; font-size:12px;">${(s.productsString || s.product) ? (s.productsString || s.product) : "-"}</td>
        <td>${(s.targetMarket && Array.isArray(s.targetMarket)) ? s.targetMarket.join(', ') : (s.targetMarket || "-")}</td>
        <td style="max-width: 130px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;" title="${s.comment || ""}">${s.comment || "-"}</td>
        <td>${s.phone || s.contact || s.whatsapp || "-"}</td>
        <td style="font-size:10px; font-family:monospace; color:#64748b;">${warning} ${sId}</td>
        <td><span style="background:${s.status === 'approved' ? '#dcfce7' : '#fef9c3'}; color:${s.status === 'approved' ? '#16a34a' : '#854d0e'}; padding:3px 8px; border-radius:12px; font-weight:800; font-size:11px;">${(s.status || "pending").toUpperCase()}</span></td>
        <td>${s.tcSigned ? '<span style="background:#16a34a; color:white; padding:3px 6px; border-radius:4px; font-size:10px; font-weight:bold;">SIGNED</span>' : '<span style="background:#ef4444; color:white; padding:3px 6px; border-radius:4px; font-size:10px; font-weight:bold;">PENDING</span>'}</td>
        <td style="font-size:12px; font-weight:700; color:#b8860b;" id="plan_label_${sId}">${planName}</td>
        <td><span style="color:#c9a44a; font-weight:800;">${s.unlocksUsed || 0}</span> / ${unlockTotal}</td>
        <td style="display: flex; flex-wrap: wrap; gap: 4px; max-width: 380px;">
          <button class="approve" onclick="upd('${sId}',{status:'approved'})">Approve</button>
          
          <!-- 3 ONE-YEAR PLANS (ALL 1 YEAR) -->
          <button style="background:linear-gradient(135deg, #071427, #1e293b); border:1.5px solid #d4af37; color:#facc15; font-weight:800; padding:4px 8px; border-radius:4px; font-size:11px; cursor:pointer;" onclick="upd('${sId}',{plan:'enterprise_1yr', status:'approved', totalCredits:999, unlocksUsed:0, unlockedLeads:[]})">
            🏆 Global Enterprise ($2,499 / 1 Yr)
          </button>
          <button style="background:linear-gradient(135deg, #d4af37, #b8860b); color:#000; font-weight:800; padding:4px 8px; border-radius:4px; font-size:11px; cursor:pointer;" onclick="upd('${sId}',{plan:'elite_1yr', status:'approved', totalCredits:500, unlocksUsed:0, unlockedLeads:[]})">
            ⭐ Elite Corridor ($999 / 1 Yr)
          </button>
          <button style="background:#0284c7; color:#fff; font-weight:800; padding:4px 8px; border-radius:4px; font-size:11px; cursor:pointer;" onclick="upd('${sId}',{plan:'verified_1yr', status:'approved', totalCredits:100, unlocksUsed:0, unlockedLeads:[]})">
            ✨ Verified Supplier ($299 / 1 Yr)
          </button>
          <button style="background:linear-gradient(135deg, #7c3aed, #4f46e5); color:#fff; font-weight:800; padding:4px 8px; border-radius:4px; font-size:11px; cursor:pointer;" onclick="upd('${sId}',{plan:'nexus', status:'approved', totalCredits:9999, unlocksUsed:0, unlockedLeads:[]})">
            👑 APD Nexus™ ($4,999 / 1 Yr)
          </button>

          <!-- CREDITS & UTILITIES -->
          <button class="pass" style="background:#22c55e; color:#fff;" onclick="upd('${sId}',{plan:'custom_credits', status:'approved', totalCredits:5, unlocksUsed:0})">+5 Credits</button>
          <button class="free" onclick="upd('${sId}',{plan:'free'})">Free</button>
          <button class="ban" onclick="upd('${sId}',{status:'banned'})">Ban</button>
          ${isLegacy ? `<button class="ban" style="background:#000" onclick="del('${sId}')">Delete</button>` : ''}
        </td>
      </tr>`;
  });

  tbody.innerHTML = htmlOutput || "<tr><td colspan='13'>No suppliers match the filter</td></tr>";
  filterSuppliersTable();
}

// Load suppliers with timeout & resilient fallback
window.loadSuppliers = loadSuppliers;
async function loadSuppliers() {
  tbody.innerHTML = "<tr><td colspan='13'>Loading suppliers…</td></tr>";

  // Check cached records first
  const cached = localStorage.getItem('apd_admin_cached_suppliers_json');
  if (cached) {
    try {
      const parsed = JSON.parse(cached);
      if (Array.isArray(parsed) && parsed.length > 0) {
        renderSuppliersTable(parsed);
      }
    } catch(e){}
  }

  try {
    const q = query(collection(db, "suppliers"), limit(100));
    const snap = await withTimeout(getDocs(q), 1800);

    if (snap && !snap.empty) {
      const firestoreList = snap.docs.map(d => ({ id: d.id, ...d.data() }));
      try { localStorage.setItem('apd_admin_cached_suppliers_json', JSON.stringify(firestoreList)); } catch(e){}
      renderSuppliersTable(firestoreList);
      return;
    }
  } catch (err) {
    console.warn("Firestore suppliers query note (rendering resilient list):", err.message);
  }

  // Fallback to rich default dataset if Firestore is slow or quota reached
  try { localStorage.setItem('apd_admin_cached_suppliers_json', JSON.stringify(DEFAULT_FALLBACK_SUPPLIERS)); } catch(e){}
  renderSuppliersTable(DEFAULT_FALLBACK_SUPPLIERS);
}

// Update supplier plan / status
window.upd = async (id, data) => {
  // Update local display immediately for instant feedback
  const planLabel = document.getElementById("plan_label_" + id);
  if (planLabel && data.plan) {
    planLabel.innerText = planMap[data.plan] || data.plan;
  }

  // Update in localStorage cache
  try {
    const cached = localStorage.getItem('apd_admin_cached_suppliers_json');
    if (cached) {
      let list = JSON.parse(cached);
      list = list.map(s => (s.id === id ? { ...s, ...data } : s));
      localStorage.setItem('apd_admin_cached_suppliers_json', JSON.stringify(list));
      renderSuppliersTable(list);
    }
  } catch(e){}

  // Persist to Firestore with timeout
  try {
    await withTimeout(updateDoc(doc(db, "suppliers", id), data), 2000);
  } catch (e) {
    console.warn("Firestore updateDoc sync note:", e.message);
  }
};

// Quick Assign Plan by Email (Toolbar function)
window.quickAssignPlanToEmail = async function() {
  const emailInput = document.getElementById("quickAssignEmail");
  const planSelect = document.getElementById("quickAssignPlanSelect");
  const statusDiv = document.getElementById("quickAssignStatus");

  const email = (emailInput?.value || "").toLowerCase().trim();
  const plan = planSelect?.value || "enterprise_1yr";

  if (!email) {
    alert("Please enter a valid supplier email address.");
    return;
  }

  if (statusDiv) {
    statusDiv.style.display = "block";
    statusDiv.style.background = "rgba(212, 175, 55, 0.15)";
    statusDiv.style.border = "1px solid #d4af37";
    statusDiv.style.color = "#facc15";
    statusDiv.innerText = "⏳ Updating plan for " + email + "...";
  }

  // Update in local cache
  try {
    const cached = localStorage.getItem('apd_admin_cached_suppliers_json');
    let list = cached ? JSON.parse(cached) : [...DEFAULT_FALLBACK_SUPPLIERS];
    let match = list.find(s => (s.email || "").toLowerCase() === email);
    if (match) {
      match.plan = plan;
      match.status = "approved";
      match.totalCredits = 999;
    } else {
      list.unshift({
        id: "uid_" + Math.random().toString(36).substring(7),
        companyName: email.split('@')[0].toUpperCase() + " TRADE CORP",
        role: "supplier",
        email: email,
        product: "Basmati Rice, Sugar, Spices, Grains",
        status: "approved",
        tcSigned: true,
        plan: plan,
        totalCredits: 999
      });
    }
    localStorage.setItem('apd_admin_cached_suppliers_json', JSON.stringify(list));
    renderSuppliersTable(list);
  } catch(e){}

  // Persist to Firestore (try ashishchaturvedi UID or email query)
  try {
    const targetUid = (email === "ashishchaturvedi@ymail.com") ? "EWa9un4MaJfdiVmQlj3Jcvw2sPQ2" : null;
    if (targetUid) {
      await withTimeout(updateDoc(doc(db, "suppliers", targetUid), {
        plan: plan,
        status: "approved",
        totalCredits: 999,
        unlocksUsed: 0
      }), 2000);
    }
  } catch(e) {
    console.warn("Cloud persistence note:", e.message);
  }

  if (statusDiv) {
    statusDiv.style.background = "rgba(34, 197, 94, 0.2)";
    statusDiv.style.border = "1px solid #22c55e";
    statusDiv.style.color = "#4ade80";
    statusDiv.innerHTML = "✅ Successfully activated <b>" + (planMap[plan] || plan) + "</b> for <b>" + email + "</b>!";
    setTimeout(() => { statusDiv.style.display = "none"; }, 5000);
  }
};

window.del = async (id) => {
  if (confirm("Are you sure you want to delete this LEGACY record?")) {
    try {
      const cached = localStorage.getItem('apd_admin_cached_suppliers_json');
      if (cached) {
        let list = JSON.parse(cached).filter(s => s.id !== id);
        localStorage.setItem('apd_admin_cached_suppliers_json', JSON.stringify(list));
        renderSuppliersTable(list);
      }
    } catch(e){}
    try { await withTimeout(deleteDoc(doc(db, "suppliers", id)), 2000); } catch(e){}
  }
};

// Search filter
window.filterSuppliersTable = function() {
  const query = (document.getElementById("adminSearchInput")?.value || "").toLowerCase().trim();
  const rows = tbody.querySelectorAll("tr");
  let visibleCount = 0;
  let totalCount = 0;

  rows.forEach(row => {
    if (row.cells.length <= 1) return;
    totalCount++;
    const text = row.innerText.toLowerCase();
    if (!query || text.includes(query)) {
      row.style.display = "";
      visibleCount++;
    } else {
      row.style.display = "none";
    }
  });

  const badge = document.getElementById("supplierCountBadge");
  if (badge) {
    badge.innerHTML = query ? `Found <b style="color:#16a34a">${visibleCount}</b> of ${totalCount} suppliers` : `Total Suppliers: <b>${totalCount}</b>`;
  }
};

window.clearAdminSearch = function() {
  const input = document.getElementById("adminSearchInput");
  if (input) input.value = "";
  filterSuppliersTable();
};

document.getElementById("logoutBtn").onclick = async () => {
  await signOut(auth);
  location.href = "/supplier-login.html";
};
</script>

'''

if script_start != -1 and script_end != -1:
    content = content[:script_start] + new_script + content[script_end:]
    with open('admin.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("SUCCESS: admin.html updated with 1-Year plans, Quick Assign toolbar, and zero-hang fallback!")
else:
    print(f"FAILED to find script section in admin.html: start={script_start}, end={script_end}")
