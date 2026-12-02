
// import stubbed for syntax check
// import stubbed for syntax check
// import stubbed for syntax check

/*  Firebase Config */
const firebaseConfig = {
  apiKey: "AIzaSyABA-KRY6bY7K2QZwLhQ2piHjQVLLceiGs",
  authDomain: "apd-globaltrade-prod.firebaseapp.com",
  projectId: "apd-globaltrade-prod",
  storageBucket: "apd-globaltrade-prod.firebasestorage.app",
  messagingSenderId: "226407312435",
  appId: "1:226407312435:web:f8a54b1132af3899170746"
};

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
const db = getFirestore(app);

const companyEl = document.getElementById("company");
const contactEl = document.getElementById("contact");
const emailEl = document.getElementById("email");
const passwordEl = document.getElementById("password");
const errorEl = document.getElementById("error");
const successEl = document.getElementById("success");
const btn = document.getElementById("submitBtn");

// Custom Dropdown Logic
const selectBox = document.getElementById("select-box");
const checkboxesDiv = document.getElementById("product-checkboxes");
const selectLabel = document.getElementById("select-label");
const allCheckboxes = document.querySelectorAll('#product-checkboxes input[type="checkbox"]');

selectBox.addEventListener("click", (e) => {
    e.stopPropagation();
    checkboxesDiv.style.display = checkboxesDiv.style.display === "none" ? "flex" : "none";
});

document.addEventListener("click", (e) => {
    if (!checkboxesDiv.contains(e.target) && !selectBox.contains(e.target)) {
        checkboxesDiv.style.display = "none";
    }
});


// Search logic
const searchInput = document.getElementById("commodity-search");
if (searchInput) {
    searchInput.addEventListener("input", function(e) {
        const filter = e.target.value.toLowerCase();
        const labels = checkboxesDiv.querySelectorAll("label");
        labels.forEach(label => {
            if (label.innerText.toLowerCase().includes(filter)) {
                label.style.display = "flex";
            } else {
                label.style.display = "none";
            }
        });
    });
}

allCheckboxes.forEach(cb => {
    cb.addEventListener("change", () => {
        const otherInput = document.getElementById("other-commodity-input");
        const otherCheckbox = document.getElementById("other-checkbox");
        if (otherCheckbox && otherCheckbox.checked) {
            otherInput.style.display = "block";
        } else if (otherInput) {
            otherInput.style.display = "none";
        }

        const checkedBoxes = Array.from(document.querySelectorAll('#product-checkboxes input[type="checkbox"]:checked'));
        const selectedCount = checkedBoxes.length;
        
        if (selectedCount === 0) {
            selectLabel.innerText = "Which Product do you export?";
            selectLabel.style.color = "#94a3b8";
            btn.innerText = "Submit Application";
        } else if (selectedCount === 1) {
            selectLabel.innerText = "1 Commodity Selected";
            selectLabel.style.color = "#fff";
            btn.innerText = "Submit for " + checkedBoxes[0].value;
        } else if (selectedCount <= 2) {
            selectLabel.innerText = selectedCount + " Commodities Selected";
            selectLabel.style.color = "#fff";
            const names = checkedBoxes.map(b => b.value).join(" & ");
            btn.innerText = "Submit for " + names;
        } else {
            selectLabel.innerText = selectedCount + " Commodities Selected";
            selectLabel.style.color = "#fff";
            btn.innerText = `Submit for ${selectedCount} Commodities`;
        }
    });
});

btn.addEventListener("click", async () => {
  errorEl.textContent = "";
  successEl.textContent = "";
  btn.textContent = "PROCESSING...";

  const company = companyEl.value.trim();
  const contact = contactEl.value.trim();
  
  // Handle multiple selections from checkboxes
  const otherInput = document.getElementById("other-commodity-input");
  const selectedProductsRaw = Array.from(document.querySelectorAll('#product-checkboxes input[type="checkbox"]:checked'));
  
  const selectedProducts = selectedProductsRaw.map(cb => {
      if(cb.value === "Others" && otherInput && otherInput.value.trim() !== "") {
          return otherInput.value.trim();
      }
      return cb.value;
  });
  const primaryProduct = selectedProducts.length > 0 ? selectedProducts[0] : "";
  const allProductsString = selectedProducts.join(", ");

  const email = emailEl.value.trim();
  const password = passwordEl.value;
  const targetMarketSelect = document.getElementById('targetMarket');
  const selectedMarkets = Array.from(targetMarketSelect.selectedOptions).map(opt => opt.value);
  const comment = document.getElementById('comment').value.trim();

  if(!company || !contact || selectedProducts.length === 0 || !email || !password){
    errorEl.textContent = "Please fill all fields to establish your profile.";
    btn.textContent = "SUBMIT APPLICATION";
    return;
  }

  try{
    let userIp = "unknown";
    try {
      const ipRes = await fetch('https://api.ipify.org?format=json');
      const ipData = await ipRes.json();
      userIp = ipData.ip;
    } catch(e) { console.warn("Could not fetch IP"); }

    const cred = await createUserWithEmailAndPassword(auth,email,password);
    const user = cred.user;

    const supplierPayload = {
      id: user.uid,
      companyName: company,
      phone: contact,
      product: primaryProduct, // Primary product for dashboard matching
      allProducts: selectedProducts, // Full list of selections
      productsString: allProductsString,
      email: email.toLowerCase(),
      status: "active",
      plan: "free",
      unlockedLeads: [],
      unlocksUsed: 0,
      targetMarket: selectedMarkets,
      comment: comment,
      registrationIp: userIp,
      role: "supplier",
      tcSigned: true,
      createdAtMs: Date.now(),
      createdAt: serverTimestamp()
    };

    // Real-time broadcast to admin panel across open tabs
    try {
      const channel = new BroadcastChannel('apd_supplier_channel');
      channel.postMessage({ type: 'NEW_SUPPLIER_REGISTERED', supplier: supplierPayload });
    } catch(e) {}

    // Persist in shared recent signups for instant display in admin
    try {
      let recent = JSON.parse(localStorage.getItem('apd_recent_signups') || '[]');
      recent = recent.filter(s => s.email !== email.toLowerCase());
      recent.unshift(supplierPayload);
      localStorage.setItem('apd_recent_signups', JSON.stringify(recent.slice(0, 50)));
    } catch(e) {}

    // Persist to Firestore with resilient handling
    try {
      await setDoc(doc(db,"suppliers",user.uid), supplierPayload);
    } catch(dbErr) {
      console.warn("Firestore setDoc sync note:", dbErr.message);
    }

    try {
        const adminMsg = `✨ New Supplier Registered!\nCompany: ${company}\nPhone: ${contact}\nEmail: ${email.toLowerCase()}\nProducts: ${allProductsString}`;
        await fetch('/api/send', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                instance: "instance168990",
                token: "yx9xaxy5k1nbqjat",
                to: "+919990332340",
                body: adminMsg
            })
        }).catch(()=>{});
    } catch(e) { console.error("Notify Admin error", e); }

    successEl.style.color = "#4ade80";
    successEl.textContent = "✨ Account created successfully! Preparing your Executive Trade Desk to expand your business worldwide...";

    setTimeout(()=>{
      location.href = "/supplier-dashboard.html?signup=success";
    }, 1200);

  }catch(err){
    errorEl.textContent = err.message;
    btn.textContent = "SUBMIT APPLICATION";
  }
});
