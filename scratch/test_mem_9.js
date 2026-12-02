const activities = [
          "<strong>Manufacturer in Gujarat</strong> just closed a $45k deal.",
          "<strong>Textile Exporter in Surat</strong> just upgraded to Elite.",
          "<strong>Ceramic Supplier in Morbi</strong> received 3 new RFQs.",
          "<strong>Agro Trader in MP</strong> verified their IEC profile.",
          "<strong>Spice Exporter in Kerala</strong> matched with UAE buyer."
      ];
      
      setInterval(() => {
          const toast = document.getElementById('liveActivityToast');
          const msg = document.getElementById('toastMessage');
          // Pick random message
          msg.innerHTML = activities[Math.floor(Math.random() * activities.length)];
          // Slide in
          toast.style.left = '30px';
          
          // Slide out after 5s
          setTimeout(() => {
              toast.style.left = '-400px';
          }, 5000);
      }, 15000); // Every 15 seconds