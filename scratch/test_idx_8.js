const countries = [
        { n: "Germany Buyer", f: "🇩🇪" },
        { n: "Vietnam Importer", f: "🇻🇳" },
        { n: "Brazil Trading Co", f: "🇧🇷" },
        { n: "UK Global Sourcing", f: "🇬🇧" },
        { n: "Saudi Arabia Group", f: "🇸🇦" },
        { n: "Canada Agri-Corp", f: "🇨🇦" },
        { n: "Australia Trade Hub", f: "🇦🇺" },
        { n: "Singapore Logistics", f: "🇸🇬" },
        { n: "Turkey Procurement", f: "🇹🇷" },
        { n: "Japan Distribution", f: "🇯🇵" }
    ];

    function personalizeRFQs() {
        const val = document.getElementById('commodityInput').value;
        if(!val) return;

        const products = document.querySelectorAll('.focus-product');
        const countryLabels = document.querySelectorAll('.buyer-country');
        const ids = document.querySelectorAll('.rfq-id');

        products.forEach((p, index) => {
            // Randomize ID
            ids[index].innerText = Math.floor(8000 + Math.random() * 2000);
            
            // Randomize Country
            const randomCountry = countries[Math.floor(Math.random() * countries.length)];
            countryLabels[index].innerText = `${randomCountry.f} ${randomCountry.n}`;

            // Randomize Quantity & Product
            const qty = Math.floor(500 + Math.random() * 9500);
            if (index === 0) p.innerText = `${qty} MT ${val}`;
            if (index === 1) p.innerText = `${val} (Premium Grade)`;
            if (index === 2) p.innerText = `${qty * 2} MT Bulk ${val}`;
        });
    }