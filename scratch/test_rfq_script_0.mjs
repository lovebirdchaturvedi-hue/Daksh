
// import stub
// import stub
import { getFirestore, collection, addDoc, getDocs, updateDoc, deleteDoc, doc, serverTimestamp, query, orderBy, limit } 
from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

const ADMIN_EMAILS = [
  "admin@apdglobaltrade.com",
  "ashishchaturvedi@ymail.com"
];

const app = initializeApp({
  apiKey: "AIzaSyABA-KRY6bY7K2QZwLhQ2piHjQVLLceiGs",
  authDomain: "apd-globaltrade-prod.firebaseapp.com",
  projectId: "apd-globaltrade-prod"
});

const auth = getAuth(app);
const db = getFirestore(app);
let allLiveRFQs = [];
let parsedBulkItems = [];

// Auth check
onAuthStateChanged(auth, user => {
  const uEmail = (user?.email || "").toLowerCase().trim();
  if (!user || !ADMIN_EMAILS.includes(uEmail)) {
    location.href = "/supplier-login.html";
    return;
  }
  loadRFQs();
});

// Tab switching
window.switchRfqTab = function(tab) {
  const singleBtn = document.getElementById("tabSingleBtn");
  const bulkBtn = document.getElementById("tabBulkBtn");
  const singleSec = document.getElementById("singleRfqSection");
  const bulkSec = document.getElementById("bulkRfqSection");

  if (tab === 'bulk') {
    singleBtn.classList.remove('active');
    bulkBtn.classList.add('active');
    singleSec.style.display = 'none';
    bulkSec.style.display = 'block';
  } else {
    bulkBtn.classList.remove('active');
    singleBtn.classList.add('active');
    bulkSec.style.display = 'none';
    singleSec.style.display = 'block';
  }
};

// Post Single RFQ
window.postSingleRFQ = async () => {
  const productEl = document.getElementById("product");
  const qtyEl = document.getElementById("quantity");
  const countryEl = document.getElementById("country");
  const buyerEl = document.getElementById("buyerName");
  const emailEl = document.getElementById("email");
  const phoneEl = document.getElementById("phone");
  const termsEl = document.getElementById("paymentTerms");
  const specsEl = document.getElementById("specs");
  const statusDiv = document.getElementById("singlePostStatus");

  if (!productEl.value || !qtyEl.value || !countryEl.value) {
    alert("Please fill in Commodity, Quantity, and Destination.");
    return;
  }

  statusDiv.style.display = "block";
  statusDiv.style.background = "#eff6ff";
  statusDiv.style.color = "#1d4ed8";
  statusDiv.innerText = "⏳ Publishing RFQ to live trade desk...";

  try {
    const payload = {
      product: productEl.value.trim(),
      commodity: productEl.value.trim(),
      quantity: qtyEl.value.trim(),
      country: countryEl.value.trim(),
      destination: countryEl.value.trim(),
      buyerName: buyerEl.value.trim() || "Verified Institutional Importer",
      email: emailEl.value.trim() || "trade-desk@apdglobaltrade.com",
      phone: phoneEl.value.trim() || "+971 52 384 7129",
      whatsapp: phoneEl.value.trim() || "+971 52 384 7129",
      paymentTerms: termsEl.value,
      specifications: specsEl.value.trim() || "Export Quality Standard",
      status: "live",
      createdAtMs: Date.now(),
      createdAt: serverTimestamp()
    };

    const docRef = await addDoc(collection(db, "rfqs"), payload);
    payload.id = docRef.id;
    allLiveRFQs.unshift(payload);

    statusDiv.style.background = "#dcfce7";
    statusDiv.style.color = "#16a34a";
    statusDiv.innerHTML = `✅ Successfully published <b>${payload.commodity}</b>!`;

    productEl.value = qtyEl.value = countryEl.value = buyerEl.value = emailEl.value = phoneEl.value = specsEl.value = "";
    renderRfqTable(allLiveRFQs);
    setTimeout(() => { statusDiv.style.display = "none"; }, 4000);
  } catch (err) {
    statusDiv.style.background = "#fee2e2";
    statusDiv.style.color = "#dc2626";
    statusDiv.innerText = "Error publishing: " + err.message;
  }
};

// Sample CSV Template Loader
window.loadSampleTemplate = function() {
  document.getElementById("bulkCsvTextarea").value = 
`Sugar ICUMSA 45, 12500 MT, Jebel Ali Dubai UAE, Al Khaleej Food Trading LLC, +971523847129, procurement@alkhaleej.ae, 100% LC at Sight, 50KG PP Bags SGS Inspected
Milling Wheat Grade 2, 25000 MT, Dammam Port KSA, Arabian Grains Corp, +966501234567, wheat@arabiangrains.sa, Confirmed LC at Sight, Protein 12.5% max
Basmati Rice 1121 Steam, 500 MT, Sohar Oman, Gulf Import Export SAOC, +96891234567, info@gulfimport.om, 30% TT 70% BL, 25kg non-woven bags
Sunflower Edible Oil, 3000 MT, Rotterdam Netherlands, EuroCommodity BV, +31201234567, sourcing@eurocommodity.nl, Irrevocable DLC, Refined Grade A Flexitanks
Yellow Corn / Maize, 10000 MT, Haiphong Port Vietnam, Indochina Feedstuffs JSC, +84981234567, corn@indochinafeed.vn, LC at Sight, Animal Feed Moisture max 14%
Pigeon Peas / Toor, 2000 MT, Nhava Sheva Mumbai, Global Agro Pulse Corp, +919876543210, pulses@globalpulse.in, 100% LC, Machine Cleaned 99% Purity`;
  parseBulkInput();
};

// File upload handler
window.handleCsvFileSelected = function(e) {
  const file = e.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = function(evt) {
    document.getElementById("bulkCsvTextarea").value = evt.target.result;
    parseBulkInput();
  };
  reader.readAsText(file);
};

// Parse bulk input rows
window.parseBulkInput = function() {
  const raw = document.getElementById("bulkCsvTextarea").value.trim();
  if (!raw) {
    alert("Please paste CSV data or select a file first.");
    return;
  }

  const lines = raw.split(/\r?\n/).map(l => l.trim()).filter(l => l.length > 3);
  parsedBulkItems = [];

  lines.forEach(line => {
    // Skip header line if present
    if (line.toLowerCase().startsWith('commodity,') || line.toLowerCase().startsWith('product,')) return;

    // Split by comma
    const parts = line.split(',').map(p => p.trim());
    if (parts.length >= 2) {
      parsedBulkItems.push({
        commodity: parts[0] || "Commodity",
        product: parts[0] || "Commodity",
        quantity: parts[1] || "Bulk Order",
        country: parts[2] || "Global Port",
        destination: parts[2] || "Global Port",
        buyerName: parts[3] || "Verified Institutional Importer",
        phone: parts[4] || "+971 52 384 7129",
        whatsapp: parts[4] || "+971 52 384 7129",
        email: parts[5] || "procurement@apdglobaltrade.com",
        paymentTerms: parts[6] || "100% LC at Sight",
        specifications: parts[7] || "Standard Export Specifications",
        status: "live",
        createdAtMs: Date.now()
      });
    }
  });

  const previewContainer = document.getElementById("bulkPreviewContainer");
  const previewTbody = document.getElementById("previewTbody");
  const publishBtn = document.getElementById("publishAllBulkBtn");
  const parsedCountLabel = document.getElementById("parsedCountLabel");
  const previewCount = document.getElementById("previewCount");

  if (parsedBulkItems.length > 0) {
    previewContainer.style.display = "block";
    publishBtn.style.display = "inline-block";
    parsedCountLabel.innerText = parsedBulkItems.length;
    previewCount.innerText = parsedBulkItems.length;

    let rowsHtml = "";
    parsedBulkItems.slice(0, 50).forEach((item, idx) => {
      rowsHtml += `<tr>
        <td><b>${idx + 1}</b></td>
        <td><b>${item.commodity}</b></td>
        <td>${item.quantity}</td>
        <td>${item.destination}</td>
        <td>${item.buyerName}</td>
        <td>${item.phone}</td>
        <td>${item.paymentTerms}</td>
      </tr>`;
    });
    if (parsedBulkItems.length > 50) {
      rowsHtml += `<tr><td colspan="7" style="text-align:center; color:#64748b; font-weight:700;">+ ${parsedBulkItems.length - 50} more records ready to publish</td></tr>`;
    }
    previewTbody.innerHTML = rowsHtml;
  } else {
    alert("Could not parse any valid rows. Please check format.");
  }
};

// Publish all parsed bulk items
window.publishAllParsedRFQs = async function() {
  if (parsedBulkItems.length === 0) return;
  const statusDiv = document.getElementById("bulkProgressStatus");
  const publishBtn = document.getElementById("publishAllBulkBtn");

  publishBtn.disabled = true;
  statusDiv.style.display = "block";
  statusDiv.style.background = "#eff6ff";
  statusDiv.style.color = "#1d4ed8";
  statusDiv.innerHTML = `⏳ Publishing <b>${parsedBulkItems.length}</b> RFQs to Live Trade Desk...`;

  let published = 0;
  for (const item of parsedBulkItems) {
    try {
      item.createdAt = serverTimestamp();
      const docRef = await addDoc(collection(db, "rfqs"), item);
      item.id = docRef.id;
      allLiveRFQs.unshift(item);
      published++;
    } catch(err) {
      console.warn("Item publish note:", err.message);
    }
  }

  statusDiv.style.background = "#dcfce7";
  statusDiv.style.color = "#16a34a";
  statusDiv.innerHTML = `✅ Successfully published <b>${published}</b> of <b>${parsedBulkItems.length}</b> RFQs live!`;
  
  publishBtn.disabled = false;
  document.getElementById("bulkCsvTextarea").value = "";
  document.getElementById("bulkPreviewContainer").style.display = "none";
  publishBtn.style.display = "none";
  parsedBulkItems = [];
  renderRfqTable(allLiveRFQs);
};

// Load existing RFQs
async function loadRFQs() {
  const tbody = document.getElementById("rfqsTbody");
  tbody.innerHTML = `<tr><td colspan="8" style="text-align: center; padding: 18px; color: #64748b;">Loading RFQs…</td></tr>`;

  try {
    const q = query(collection(db, "rfqs"), orderBy("createdAt", "desc"), limit(200));
    const snap = await getDocs(q);

    allLiveRFQs = [];
    if (!snap.empty) {
      snap.forEach(d => {
        allLiveRFQs.push({ id: d.id, ...d.data() });
      });
    }
  } catch (err) {
    console.warn("Firestore query note (fallback to live_rfqs_data):", err.message);
    // fallback to live_rfqs_data
    if (typeof allRfqs !== 'undefined' && Array.isArray(allRfqs)) {
      allLiveRFQs = allRfqs.slice(0, 100).map((r, idx) => ({
        id: r.id || `RFQ-M${idx+1}`,
        commodity: r.commodity,
        quantity: r.quantity,
        country: r.country,
        destination: r.country,
        buyerName: r.name || "Verified Importer LLC",
        phone: "+971 52 384 7129",
        paymentTerms: "100% LC at Sight",
        status: "live"
      }));
    }
  }

  renderRfqTable(allLiveRFQs);
}

// Render RFQ table
function renderRfqTable(list) {
  const tbody = document.getElementById("rfqsTbody");
  const countEl = document.getElementById("totalLiveCount");
  if (countEl) countEl.innerText = `${list.length} Orders`;

  if (list.length === 0) {
    tbody.innerHTML = `<tr><td colspan="8" style="text-align: center; padding: 18px;">No RFQs found</td></tr>`;
    return;
  }

  let html = "";
  list.forEach(r => {
    const rId = r.id || "ID_" + Math.random().toString(36).substring(7);
    const st = (r.status || "live").toLowerCase();
    const stColor = st === 'live' ? '#16a34a' : (st === 'draft' ? '#d97706' : '#64748b');

    html += `
      <tr id="row_${rId}">
        <td><b>${r.commodity || r.product || "-"}</b></td>
        <td>${r.quantity || "-"}</td>
        <td>${r.destination || r.country || "-"}</td>
        <td>${r.buyerName || "-"}</td>
        <td>${r.phone || r.whatsapp || "-"}</td>
        <td>${r.paymentTerms || "LC at Sight"}</td>
        <td style="text-align: center;">
          <span style="background: rgba(0,0,0,0.06); color: ${stColor}; padding: 2px 7px; border-radius: 10px; font-weight: 800; font-size: 10px;">${st.toUpperCase()}</span>
        </td>
        <td>
          <button class="live" onclick="setStatus('${rId}','live')">Live</button>
          <button class="draft" onclick="setStatus('${rId}','draft')">Draft</button>
          <button class="hide" onclick="setStatus('${rId}','hidden')">Hide</button>
          <button class="del" onclick="del('${rId}')">Del</button>
        </td>
      </tr>
    `;
  });

  tbody.innerHTML = html;
  filterRfqTable();
}

window.setStatus = async (id, status) => {
  const item = allLiveRFQs.find(r => r.id === id);
  if (item) item.status = status;
  renderRfqTable(allLiveRFQs);

  try {
    await updateDoc(doc(db, "rfqs", id), { status });
  } catch(e) {
    console.warn("Status update note:", e.message);
  }
};

window.del = async (id) => {
  if (confirm("Delete this RFQ from the live trade board?")) {
    allLiveRFQs = allLiveRFQs.filter(r => r.id !== id);
    renderRfqTable(allLiveRFQs);

    try {
      await deleteDoc(doc(db, "rfqs", id));
    } catch(e) {
      console.warn("Delete note:", e.message);
    }
  }
};

window.filterRfqTable = function() {
  const query = (document.getElementById("rfqSearchInput")?.value || "").toLowerCase().trim();
  const statusFilter = document.getElementById("rfqStatusFilter")?.value || "all";
  const rows = document.getElementById("rfqsTbody").querySelectorAll("tr");

  rows.forEach(row => {
    if (row.cells.length <= 1) return;
    const text = row.innerText.toLowerCase();
    const stCell = row.cells[6]?.innerText.toLowerCase() || "";

    const matchesQuery = !query || text.includes(query);
    const matchesStatus = (statusFilter === "all") || (stCell.includes(statusFilter));

    row.style.display = (matchesQuery && matchesStatus) ? "" : "none";
  });
};

document.getElementById("logoutBtn").onclick = async () => {
  await signOut(auth);
  location.href = "/supplier-login.html";
};
