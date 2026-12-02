/* 3D TILT EFFECT */
    document.querySelectorAll('.glass-card, .floating-card').forEach(card => {
        card.addEventListener('mousemove', e => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            const rotateX = (y - centerY) / 20;
            const rotateY = (centerX - x) / 20;
            
            card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-8px)`;
        });
        
        card.addEventListener('mouseleave', () => {
            card.style.transform = `perspective(1000px) rotateX(0deg) rotateY(0deg) translateY(0px)`;
        });
    });

    /* DRAWER HANDLER */
    window.toggleDrawer = function() {
        const drawer = document.getElementById('sideDrawer');
        const overlay = document.getElementById('drawerOverlay');
        if (drawer && overlay) {
            drawer.classList.toggle('active');
            overlay.classList.toggle('active');
        }
    }
    /* SUHANA HANDLERS (PREMIUM STUFF) */
    window.toggleSuhana = function () {
      const win = document.getElementById('suhana-window');
      if (win) {
        win.style.display = (win.style.display === 'block') ? 'none' : 'block';
      }
    }
    window.suhanaHandle = function (type) {
      const msg = document.getElementById('suhana-msg');
      const actions = document.getElementById('suhana-actions');
      if (actions) actions.style.display = 'none';
      if (msg) {
          if (type === 'exporter') {
            msg.innerHTML = "<b>Security Clearance Granted.</b> Redirecting to the Trading Floor...";
            setTimeout(() => { window.location.href = "/buyer-rfqs.html"; }, 1500);
          } else if (type === 'importer') {
            msg.innerHTML = "<b>Post-port portal initialized.</b> Automatically publishing to verified suppliers... <b>Redirecting...</b>";
            setTimeout(() => { window.location.href = "/create-rfq.html"; }, 1500);
          } else if (type === 'help') {
            msg.innerHTML = "Opening direct encrypted line to Dispatch via WhatsApp...";
            setTimeout(() => { window.location.href = "https://wa.me/919990332340"; }, 1000);
          }
      }
    }
    /* INSTITUTIONAL TIMER */
    function startBatchTimer(duration, display) {
        let timer = duration, minutes, seconds;
        setInterval(function () {
            minutes = parseInt(timer / 60, 10);
            seconds = parseInt(timer % 60, 10);
            minutes = minutes < 10 ? "0" + minutes : minutes;
            seconds = seconds < 10 ? "0" + seconds : seconds;
            display.textContent = minutes + ":" + seconds;
            if (--timer < 0) { timer = duration; }
        }, 1000);
    }

    window.onload = function () {
        const fifteenMinutes = 60 * 15,
            display = document.querySelector('#batchTimer');
        if (display) startBatchTimer(fifteenMinutes, display);
    };