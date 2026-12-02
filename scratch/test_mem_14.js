import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
    import { getFirestore, collection, addDoc, serverTimestamp, getDocs } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

    const firebaseConfig = {
      apiKey: "AIzaSyABA-KRY6bY7K2QZwLhQ2piHjQVLLceiGs",
      authDomain: "apd-globaltrade-prod.firebaseapp.com",
      projectId: "apd-globaltrade-prod",
      storageBucket: "apd-globaltrade-prod.firebasestorage.app",
      messagingSenderId: "226407312435",
      appId: "1:226407312435:web:f8a54b1132af3899170746"
    };

    const app = initializeApp(firebaseConfig);
    const db = getFirestore(app);

    // AUTOCOMPLETE LOGIC
    (async function initSearchAutocomplete() {
        try {
            const snap = await getDocs(collection(db, "rfqs"));
            const suggestions = new Set();
            snap.forEach(doc => {
                const data = doc.data();
                if(data.product) suggestions.add(data.product.trim());
                if(data.destination) suggestions.add(data.destination.trim());
            });
            const datalist = document.createElement('datalist');
            datalist.id = 'searchSuggestions';
            suggestions.forEach(item => {
                const option = document.createElement('option');
                option.value = item;
                datalist.appendChild(option);
            });
            document.body.appendChild(datalist);
        } catch (err) {
            console.error("Autocomplete init failed:", err);
        }
    })();

    window.handleQuickRFQ = async function(e) {
        e.preventDefault();
        const btn = document.getElementById("qr_btn");
        btn.innerText = "Securing Order...";
        btn.disabled = true;

        const product = document.getElementById("qr_product").value;
        const qty = document.getElementById("qr_qty").value + " " + document.getElementById("qr_unit").value;
        const dest = document.getElementById("qr_dest").value;

        try {
            // Save it to Firebase as pending
            const docRef = await addDoc(collection(db, "rfqs"), {
                buyerName: document.getElementById("qr_name").value,
                company: document.getElementById("qr_company").value,
                whatsapp: document.getElementById("qr_whatsapp").value,
                product: product,
                quantity: qty,
                destination: dest,
                specifications: document.getElementById("qr_specs").value,
                status: "payment_pending",
                source: "homepage_quick",
                deposit: "refundable",
                createdAt: serverTimestamp()
            });

            // Redirect to custom payment for the refundable deposit
            const isUSD = document.body.classList && document.body.classList.contains('currency-usd');
            const amount = isUSD ? 25 : 2000;
            const currency = isUSD ? 'USD' : 'INR';
            
            // Redirect to the payment page
            window.location.href = `/membership.html`;
            return;
        } catch (err) {
            alert('Error initiating verification: ' + err.message);
            btn.innerText = "Secure Verification & Post";
            btn.disabled = false;
        }
    };
  
    window.addEventListener('DOMContentLoaded', () => {
        const urlParams = new URLSearchParams(window.location.search);
        const plan = urlParams.get('plan');
        
        if (plan === '3buyers') {
            setTimeout(() => {
                initiatePayment('3 Verified Buyers Trial', 149, 9999);
                // Dynamically update the main membership heading so they know what they are paying for
                document.querySelector('.membership-header h1').innerHTML = "You're getting <span style='color: #facc15;'>3 Verified Buyers</span>";
                document.querySelector('.membership-header p').innerHTML = "Complete your secure payment below to instantly unlock your institutional buyer contacts.";
            }, 500);
        
        
        } else if (urlParams.has('amount')) {
            const customAmount = parseFloat(urlParams.get('amount'));
            const customTitle = urlParams.get('title') || 'Custom Invoice';
            const inrEquivalent = customAmount * 84; // Approx conversion
            
            setTimeout(() => {
                initiatePayment(customTitle, customAmount, inrEquivalent);
                const hdr1 = document.querySelector('.membership-header h1');
                const hdrp = document.querySelector('.membership-header p');
                if(hdr1) hdr1.innerHTML = "Secure Payment: <span style='color: #facc15;'>" + customAmount + " USD</span>";
                if(hdrp) hdrp.innerHTML = customTitle;
            }, 500);
} else if (plan === 'custom799') {
            setTimeout(() => {
                initiatePayment('Premium Membership', 799, 67000);
                const hdr1 = document.querySelector('.membership-header h1');
                const hdrp = document.querySelector('.membership-header p');
                if(hdr1) hdr1.innerHTML = "Secure Payment: <span style='color: #facc15;'>799 USD</span>";
                if(hdrp) hdrp.innerHTML = "Please complete your secure payment below.";
            }, 500);
} else if (plan === '5buyers') {
            setTimeout(() => {
                initiatePayment('5 Verified Buyers Trial', 199, 14900);
                document.querySelector('.membership-header h1').innerHTML = "You're getting <span style='color: #facc15;'>5 Verified Buyers</span>";
                document.querySelector('.membership-header p').innerHTML = "Complete your secure payment below to instantly unlock your institutional buyer contacts.";
            }, 500);
        }
    });