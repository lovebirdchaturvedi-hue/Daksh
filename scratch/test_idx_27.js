async function payNewExporterHome() {
      const btn = document.getElementById('payNewExpHomeBtn');
      const origText = btn ? btn.innerHTML : '';
      if (btn) { btn.innerText = 'Connecting...'; btn.disabled = true; }
      try {
          const res = await fetch('/api/razorpay-create-order', {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ amount: 30000, currency: 'INR', receipt: 'new_exp_' + Date.now() })
          });
          const data = await res.json();
          if (!res.ok || !data.id) {
              window.location.href = '/membership.html?plan=new-exporter&method=razorpay';
              return;
          }
          var options = {
              "key": data.key_id || "rzp_test_TMQmeVth3hlUux",
              "amount": data.amount,
              "currency": "INR",
              "name": "APD Global Trade",
              "description": "New Exporter Launchpad (Training + Doc Support)",
              "order_id": data.id,
              "handler": async function (response) {
                  try {
                      const verifyRes = await fetch('/api/razorpay-verify', {
                          method: 'POST',
                          headers: { 'Content-Type': 'application/json' },
                          body: JSON.stringify({
                              razorpay_order_id: response.razorpay_order_id,
                              razorpay_payment_id: response.razorpay_payment_id,
                              razorpay_signature: response.razorpay_signature
                          })
                      });
                      const verifyData = await verifyRes.json();
                      if (verifyData.success) {
                          window.location.href = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have successfully paid ₹30,000 for the New Exporter Complete Training & Document Assistance Plan. Please start my onboarding.');
                      } else {
                          window.location.href = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have paid ₹30,000 (Payment ID: ' + response.razorpay_payment_id + '). Please verify and start my onboarding.');
                      }
                  } catch(e) {
                      window.location.href = 'https://wa.me/919266418868?text=' + encodeURIComponent('Hi, I have paid ₹30,000 (Payment ID: ' + response.razorpay_payment_id + '). Please verify and start my onboarding.');
                  }
              },
              "modal": {
                  "ondismiss": function() {
                      if (btn) { btn.innerHTML = origText; btn.disabled = false; }
                  }
              },
              "theme": { "color": "#d4af37" }
          };
          var rzp = new Razorpay(options);
          rzp.open();
      } catch(err) {
          window.location.href = '/membership.html?plan=new-exporter&method=razorpay';
      }
  }