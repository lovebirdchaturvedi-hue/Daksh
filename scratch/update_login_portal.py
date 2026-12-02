import codecs

supplier_login_html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Global Trade Portal Login | APD Global Trade</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Inter:wght@300;400;500;600;700;800&family=Outfit:wght@400;600;700;900&display=swap" rel="stylesheet">

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }

:root {
    --gold: #d4af37;
    --dark: #020617;
    --darker: #071427;
    --accent-blue: #0284c7;
    --border-color: rgba(255, 255, 255, 0.08);
}

body {
    font-family: 'Inter', sans-serif;
    background: #060d1a;
    color: #fff;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    position: relative;
    overflow-x: hidden;
}

/* TOP SLIM BAR */
.portal-topbar {
    background: #020617;
    border-bottom: 1px solid rgba(212, 175, 55, 0.2);
    padding: 10px 5%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12px;
    color: #94a3b8;
}

.portal-topbar a {
    color: var(--gold);
    text-decoration: none;
    font-weight: 700;
}

/* MAIN SPLIT CONTAINER (TRADOLOGIE STYLE) */
.split-container {
    flex: 1;
    display: flex;
    min-height: calc(100vh - 45px);
}

/* LEFT COLUMN: ENTERPRISE BENEFITS */
.left-pane {
    flex: 1.1;
    background: linear-gradient(135deg, #071427 0%, #030a16 100%);
    padding: 60px 6% 60px 8%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    border-right: 1px solid var(--border-color);
    position: relative;
}

.left-pane::before {
    content: '';
    position: absolute;
    top: 0; left: 0; width: 100%; height: 100%;
    background: radial-gradient(circle at 10% 20%, rgba(212,175,55,0.06) 0%, transparent 60%);
    pointer-events: none;
}

.brand-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(212, 175, 55, 0.1);
    border: 1px solid var(--gold);
    color: var(--gold);
    font-size: 11px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    padding: 6px 14px;
    border-radius: 50px;
    width: fit-content;
    margin-bottom: 25px;
}

.left-title {
    font-family: 'Outfit', sans-serif;
    font-size: 2.5rem;
    font-weight: 800;
    line-height: 1.25;
    color: #ffffff;
    margin-bottom: 20px;
}

.left-title span {
    color: var(--gold);
}

.left-subtitle {
    color: #94a3b8;
    font-size: 15px;
    line-height: 1.6;
    margin-bottom: 40px;
    max-width: 540px;
}

.feature-list {
    display: flex;
    flex-direction: column;
    gap: 22px;
    max-width: 580px;
}

.feature-item {
    display: flex;
    align-items: flex-start;
    gap: 16px;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.05);
    padding: 16px 20px;
    border-radius: 12px;
    transition: all 0.3s ease;
}

.feature-item:hover {
    background: rgba(255, 255, 255, 0.04);
    border-color: rgba(212, 175, 55, 0.3);
    transform: translateX(4px);
}

.feature-icon-box {
    width: 44px;
    height: 44px;
    border-radius: 10px;
    background: rgba(2, 6, 23, 0.8);
    border: 1px solid rgba(212, 175, 55, 0.4);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    flex-shrink: 0;
}

.feature-title {
    font-size: 15px;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 4px;
}

.feature-desc {
    font-size: 13px;
    color: #94a3b8;
    line-height: 1.5;
}

/* RIGHT COLUMN: AUTH PANEL */
.right-pane {
    flex: 0.9;
    background: #081120;
    padding: 60px 8% 60px 6%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

.auth-card {
    width: 100%;
    max-width: 440px;
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 20px;
    padding: 38px 32px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
    backdrop-filter: blur(20px);
}

.auth-header {
    text-align: center;
    margin-bottom: 25px;
}

.auth-logo {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    text-decoration: none;
    margin-bottom: 15px;
}

.auth-logo-icon {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: #020617;
    border: 2px solid var(--gold);
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Outfit', sans-serif;
    font-size: 15px;
    font-weight: 900;
    color: var(--gold);
}

.auth-logo-text {
    font-family: 'Outfit', sans-serif;
    font-size: 19px;
    font-weight: 800;
    color: #fff;
}

.auth-welcome {
    font-size: 20px;
    font-weight: 700;
    color: #fff;
    margin-bottom: 6px;
}

.auth-sub {
    font-size: 13px;
    color: #94a3b8;
}

/* ROLE TOGGLE TABS */
.role-toggle {
    display: flex;
    background: rgba(2, 6, 23, 0.8);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 10px;
    padding: 4px;
    margin-bottom: 24px;
}

.role-btn {
    flex: 1;
    padding: 10px;
    font-size: 13px;
    font-weight: 700;
    color: #94a3b8;
    background: transparent;
    border: none;
    border-radius: 7px;
    cursor: pointer;
    transition: all 0.2s;
    text-align: center;
}

.role-btn.active {
    background: var(--gold);
    color: #020617;
    font-weight: 800;
    box-shadow: 0 2px 10px rgba(212, 175, 55, 0.3);
}

.form-group {
    margin-bottom: 18px;
    text-align: left;
}

.form-label {
    display: block;
    font-size: 12px;
    font-weight: 600;
    color: #cbd5e1;
    margin-bottom: 6px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.form-input {
    width: 100%;
    padding: 13px 15px;
    background: rgba(2, 6, 23, 0.7);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 10px;
    color: #fff;
    font-size: 14px;
    outline: none;
    transition: all 0.2s;
}

.form-input:focus {
    border-color: var(--gold);
    box-shadow: 0 0 10px rgba(212, 175, 55, 0.2);
}

.form-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12px;
    margin-bottom: 22px;
}

.form-row label {
    color: #94a3b8;
    display: flex;
    align-items: center;
    gap: 6px;
    cursor: pointer;
}

.form-row a {
    color: var(--gold);
    text-decoration: none;
}

.btn-login {
    width: 100%;
    padding: 14px;
    background: #0284c7;
    color: #fff;
    border: none;
    border-radius: 10px;
    font-size: 15px;
    font-weight: 800;
    cursor: pointer;
    transition: all 0.2s;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.btn-login:hover {
    background: #0369a1;
    box-shadow: 0 4px 15px rgba(2, 132, 199, 0.4);
}

.divider {
    display: flex;
    align-items: center;
    text-align: center;
    margin: 20px 0;
    color: #64748b;
    font-size: 12px;
}

.divider::before, .divider::after {
    content: '';
    flex: 1;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.divider span {
    padding: 0 10px;
    text-transform: uppercase;
}

.btn-otp {
    width: 100%;
    padding: 12px;
    background: transparent;
    color: #4ade80;
    border: 1px solid rgba(74, 222, 128, 0.4);
    border-radius: 10px;
    font-size: 13px;
    font-weight: 700;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    text-decoration: none;
    transition: all 0.2s;
}

.btn-otp:hover {
    background: rgba(74, 222, 128, 0.1);
    border-color: #4ade80;
}

.auth-footer {
    margin-top: 25px;
    text-align: center;
    font-size: 13px;
    color: #94a3b8;
    line-height: 1.6;
}

.auth-footer a {
    color: var(--gold);
    font-weight: 700;
    text-decoration: none;
}

.auth-footer a:hover {
    text-decoration: underline;
}

.error-msg {
    color: #ef4444;
    font-size: 13px;
    margin-top: 10px;
    text-align: center;
    display: none;
}

/* RESPONSIVE */
@media (max-width: 960px) {
    .split-container {
        flex-direction: column;
    }
    .left-pane {
        padding: 40px 6%;
    }
    .right-pane {
        padding: 40px 6%;
    }
}
</style>
</head>
<body>

<!-- SLIM TOP BAR -->
<div class="portal-topbar">
    <div>
        <span>Institutional Trade Gateway | </span>
        <a href="/">← Return to APD Global Trade Homepage</a>
    </div>
    <div>
        <span>Security SLA: <b>24-Hour Verified Desk</b> | 🔒 Escrow Protected</span>
    </div>
</div>

<!-- SPLIT PORTAL VIEW -->
<div class="split-container">
    
    <!-- LEFT COLUMN: TRADOLOGIE-INSPIRED ENTERPRISE VALUE -->
    <div class="left-pane">
        
        <div class="brand-badge">
            🌐 Cross-Border B2B Marketplace
        </div>

        <h1 class="left-title">
            Transforming Global Trade Operations with <span>Real-Time Insights</span>
        </h1>

        <p class="left-subtitle">
            Connect directly with verified importers, corporate buyers, and institutional supply corridors across 120+ countries. Zero cold calls. 100% verified settlement.
        </p>

        <div class="feature-list">
            
            <div class="feature-item">
                <div class="feature-icon-box">🏢</div>
                <div>
                    <div class="feature-title">Access 1 Million+ Verified Global Buyers</div>
                    <div class="feature-desc">Connect directly with certified importers, distributors, and trading houses actively seeking Basmati Rice, Refined Sugar, Edible Oils, and Industrial Goods.</div>
                </div>
            </div>

            <div class="feature-item">
                <div class="feature-icon-box">⚡</div>
                <div>
                    <div class="feature-title">Save on Costs and Time</div>
                    <div class="feature-desc">Say goodbye to expensive physical trade shows, international travel, and large business development overheads. APD automates client matchmaking.</div>
                </div>
            </div>

            <div class="feature-item">
                <div class="feature-icon-box">📩</div>
                <div>
                    <div class="feature-title">Receive Daily Verified Live Requirements</div>
                    <div class="feature-desc">Get AI-matched, real-time RFQs tailored directly to your commodities, grade specifications, and port handling capabilities.</div>
                </div>
            </div>

            <div class="feature-item">
                <div class="feature-icon-box">🛡️</div>
                <div>
                    <div class="feature-title">100% Escrow Trade Settlement Protection</div>
                    <div class="feature-desc">Trade with complete peace of mind. Powered by Razorpay & SWIFT Escrow accounts with payout verified upon Bill of Lading & SGS inspection.</div>
                </div>
            </div>

            <div class="feature-item">
                <div class="feature-icon-box">🌐</div>
                <div>
                    <div class="feature-title">Exhibit Digitally, 24/7</div>
                    <div class="feature-desc">Open your verified digital showroom and present your export-grade inventory to sovereign procurement desks across the world.</div>
                </div>
            </div>

        </div>

    </div>

    <!-- RIGHT COLUMN: AUTH PANEL -->
    <div class="right-pane">
        
        <div class="auth-card">
            
            <div class="auth-header">
                <a href="/" class="auth-logo">
                    <div class="auth-logo-icon">APD</div>
                    <div class="auth-logo-text">APD <span style="color:var(--gold);">Global</span> Trade</div>
                </a>
                <h2 class="auth-welcome" id="portalHeaderTitle">Welcome Back</h2>
                <p class="auth-sub" id="portalHeaderSub">Enter your credentials to access your trade panel</p>
            </div>

            <!-- ROLE SELECTOR -->
            <div class="role-toggle">
                <button type="button" class="role-btn active" id="btnRoleSupplier" onclick="selectRole('supplier')">
                    🏢 Supplier Portal
                </button>
                <button type="button" class="role-btn" id="btnRoleBuyer" onclick="selectRole('buyer')">
                    🛒 Buyer Portal
                </button>
            </div>

            <form id="loginForm" onsubmit="return false;">
                
                <div class="form-group">
                    <label class="form-label">Email Address *</label>
                    <input type="email" id="email" class="form-input" placeholder="e.g. trade@yourcompany.com" required autocomplete="email">
                </div>

                <div class="form-group">
                    <label class="form-label">Password *</label>
                    <input type="password" id="password" class="form-input" placeholder="••••••••" required autocomplete="current-password">
                </div>

                <div class="form-row">
                    <label>
                        <input type="checkbox" id="rememberMe" style="accent-color:var(--gold);">
                        Remember me
                    </label>
                    <a href="#" id="forgotBtn">Forgot Password?</a>
                </div>

                <button type="button" id="loginBtn" class="btn-login">
                    Login to Trade Portal
                </button>

                <div id="error" class="error-msg"></div>

                <div class="divider">
                    <span>Or</span>
                </div>

                <a href="https://wa.me/919266418868?text=Hi%2C%20I%20want%20to%20login%20via%20OTP%20for%20my%20APD%20Global%20Trade%20account." target="_blank" class="btn-otp">
                    <span>💬</span> Login / Registration with WhatsApp OTP
                </a>

            </form>

            <div class="auth-footer" id="authFooterLinks">
                Don't have an account?<br>
                <a href="/register-supplier.html" id="linkRegSupplier" style="color:#facc15;">Register as Supplier</a>
                <span style="color:#475569; margin: 0 6px;">|</span>
                <a href="/register-buyer.html" id="linkRegBuyer" style="color:#38bdf8;">Register as Buyer (Free)</a>
            </div>

        </div>

    </div>

</div>

<!-- FIREBASE SCRIPT -->
<script type="module">
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import {
  getAuth,
  signInWithEmailAndPassword,
  sendPasswordResetEmail
} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";

const app = initializeApp({
  apiKey: "AIzaSyABA-KRY6bY7K2QZwLhQ2piHjQVLLceiGs",
  authDomain: "apd-globaltrade-prod.firebaseapp.com",
  projectId: "apd-globaltrade-prod"
});

const auth = getAuth(app);
const error = document.getElementById("error");
const btn = document.getElementById("loginBtn");

let activeRole = 'supplier';

window.selectRole = function(role) {
    activeRole = role;
    const btnSup = document.getElementById('btnRoleSupplier');
    const btnBuy = document.getElementById('btnRoleBuyer');
    const headTitle = document.getElementById('portalHeaderTitle');
    const headSub = document.getElementById('portalHeaderSub');
    
    if (role === 'buyer') {
        btnBuy.classList.add('active');
        btnSup.classList.remove('active');
        headTitle.innerText = "Buyer Trade Desk";
        headSub.innerText = "Access your procurement orders, supplier quotes & L/C status";
    } else {
        btnSup.classList.add('active');
        btnBuy.classList.remove('active');
        headTitle.innerText = "Supplier Trade Desk";
        headSub.innerText = "Enter your credentials to access your seller panel";
    }
};

// Check query param for buyer
document.addEventListener("DOMContentLoaded", () => {
    const params = new URLSearchParams(window.location.search);
    if (params.get('type') === 'buyer') {
        selectRole('buyer');
    }
    const savedEmail = localStorage.getItem('apd_saved_email');
    if (savedEmail) {
        document.getElementById('email').value = savedEmail;
        document.getElementById('rememberMe').checked = true;
    }
});

btn.onclick = async () => {
  error.style.display = "none";
  error.textContent = "";
  btn.textContent = "AUTHENTICATING...";
  btn.disabled = true;

  try {
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    if (!email || !password) {
        throw new Error("Please enter both email and password.");
    }

    if (document.getElementById('rememberMe').checked) {
        localStorage.setItem('apd_saved_email', email);
    } else {
        localStorage.removeItem('apd_saved_email');
    }

    const res = await signInWithEmailAndPassword(auth, email, password);

    // ADMIN CHECK
    if (res.user.email === "admin@apdglobaltrade.com") {
      location.href = "/admin.html";
    } else if (activeRole === 'buyer') {
      location.href = "/buyer-rfqs.html";
    } else {
      location.href = "/supplier-dashboard.html";
    }

  } catch(e) {
    error.textContent = e.message || "Authentication failed. Please verify credentials.";
    error.style.display = "block";
    btn.textContent = "Login to Trade Portal";
    btn.disabled = false;
  }
};

document.getElementById("forgotBtn").onclick = async (e) => {
  e.preventDefault();
  error.style.display = "none";
  const email = document.getElementById("email").value.trim();
  if(!email){
    error.textContent = "Please enter your email above and click 'Forgot Password' again.";
    error.style.display = "block";
    return;
  }
  try {
    await sendPasswordResetEmail(auth, email);
    alert("Password reset instructions sent to " + email);
  } catch(e) {
    error.textContent = "Error sending password reset: " + e.message;
    error.style.display = "block";
  }
};
</script>

</body>
</html>
'''

with codecs.open('supplier-login.html', 'w', encoding='utf-8') as f:
    f.write(supplier_login_html)

# Also update login.html so it provides the exact same institutional experience
with codecs.open('login.html', 'w', encoding='utf-8') as f:
    f.write(supplier_login_html.replace('activeRole = \'supplier\';', 'activeRole = \'buyer\';\nselectRole(\'buyer\');'))

print("Updated supplier-login.html and login.html with Tradologie-style architecture!")
