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

let activeRole = 'buyer';
selectRole('buyer');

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