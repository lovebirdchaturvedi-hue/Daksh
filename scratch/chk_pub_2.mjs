import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import {
  getFirestore, collection, query, where, orderBy, limit, getDocs
} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

const app = initializeApp({
  apiKey: "AIzaSyABA-KRY6bY7K2QZwLhQ2piHjQVLLceiGs",
  authDomain: "apd-globaltrade-prod.firebaseapp.com",
  projectId: "apd-globaltrade-prod"
});

const db = getFirestore(app);
const dynContainer = document.getElementById("dynamicFirebaseRfqs");

async function loadDynamicRFQs() {
    try {
        const snap = await getDocs(
            query(collection(db, "rfqs"), where("status", "==", "open"), limit(10))
        );
        if (!snap.empty) {
            let html = "";
            snap.forEach(d => {
                const r = d.data();
                html += `
                <article class="rfq-card" data-category="all">
                    <div class="rfq-header">
                        <div>
                            <h2 class="rfq-title">${r.product || "Global Commodity Requirement"}</h2>
                            <p style="color: #94a3b8; font-size: 13px;">Requirement Code: #${d.id.substring(0,8).toUpperCase()} • Verified Live RFQ</p>
                        </div>
                        <div class="rfq-meta-badges">
                            <span class="badge-country">${(r.deliveryPort || "GLOBAL CORRIDOR").toUpperCase()}</span>
                            <span class="badge-urgent">LIVE INQUIRY</span>
                        </div>
                    </div>
                    <div class="specs-grid">
                        <div class="spec-item">
                            <span class="spec-label">Order Quantity</span>
                            <span class="spec-val">${r.quantity || "As per container contract"}</span>
                        </div>
                        <div class="spec-item">
                            <span class="spec-label">Destination Port</span>
                            <span class="spec-val">${r.deliveryPort || "FOB / CIF Designated Port"}</span>
                        </div>
                        <div class="spec-item">
                            <span class="spec-label">Packaging Standard</span>
                            <span class="spec-val">${r.packaging || "Export Standard Containerized"}</span>
                        </div>
                        <div class="spec-item">
                            <span class="spec-label">Payment Security</span>
                            <span class="spec-val">100% Confirmed L/C or Escrow</span>
                        </div>
                    </div>
                    <div class="gated-paywall">
                        <div class="buyer-masked-info">
                            <div class="buyer-entity-name">
                                <span>🏢</span> Verified Corporate Importer (${r.deliveryPort || "International"})
                            </div>
                            <div class="blurred-contact">
                                +XX XXX XXX XXXX | trade@verified-procurement.corp
                            </div>
                            <p style="color: #fca5a5; font-size: 12px; margin: 0;">
                                🔒 Direct buyer WhatsApp & procurement desk locked.
                            </p>
                        </div>
                        <div class="paywall-actions">
                            <a href="/membership.html?plan=elite-corridor" class="btn-unlock-gold">
                                🔓 Unlock Buyer Contact ($999/yr)
                            </a>
                            <a href="/supplier-login.html" class="btn-login-unlock">
                                Member Sign In
                            </a>
                        </div>
                    </div>
                </article>
                `;
            });
            dynContainer.innerHTML = html;
        }
    } catch(e) {
        console.log("Dynamic RFQs loaded with static fallbacks.");
    }
}

loadDynamicRFQs();