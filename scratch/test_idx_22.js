// ---- ONLY RUN ON MOBILE ----
  if(window.innerWidth <= 768) {

    // 1. SCROLL PROGRESS BAR
    var progressBar = document.getElementById('mobile-progress-bar');
    progressBar.style.display = 'block';
    window.addEventListener('scroll', function() {
      var scrolled = (window.scrollY / (document.body.scrollHeight - window.innerHeight)) * 100;
      progressBar.style.width = Math.min(scrolled, 100) + '%';
    }, {passive:true});

    // 2. LIVE TRADE TOASTS
    var toasts = [
      { flag:'🇦🇪', text:'Dubai buyer viewed <b>Basmati Rice</b>', time:'2m ago' },
      { flag:'🇺🇸', text:'USA importer opened <b>Spices RFQ</b>', time:'5m ago' },
      { flag:'🇲🇾', text:'Malaysia tender for <b>Sunflower Oil</b> posted', time:'8m ago' },
      { flag:'🇧🇷', text:'Brazil buyer requested <b>Sugar quote</b>', time:'12m ago' },
      { flag:'🇸🇬', text:'Singapore viewed <b>APD Profile</b>', time:'just now' },
      { flag:'🇶🇦', text:'Qatar govt tender – <b>Rice 5000MT</b>', time:'3m ago' },
    ];
    var toastEl = document.getElementById('mobile-toast');
    toastEl.style.display = 'block';
    var ti = 0;
    function showToast() {
      var t = toasts[ti % toasts.length];
      toastEl.innerHTML = '<span style="font-size:18px;">' + t.flag + '</span> <span style="color:#fff;font-size:12px;font-weight:600;">' + t.text + '</span> <span style="color:#64748b;font-size:10px;margin-left:6px;">' + t.time + '</span>';
      toastEl.style.transform = 'translateX(-50%) translateY(0)';
      setTimeout(function(){ toastEl.style.transform = 'translateX(-50%) translateY(-120px)'; }, 3500);
      ti++;
    }
    setTimeout(function(){ showToast(); setInterval(showToast, 6000); }, 2000);

    // 3. ANIMATED COUNTER STATS
    function animateCount(el, target, suffix, duration) {
      var start = 0, step = target / (duration / 16);
      var interval = setInterval(function() {
        start = Math.min(start + step, target);
        el.textContent = Math.floor(start).toLocaleString() + suffix;
        if(start >= target) clearInterval(interval);
      }, 16);
    }
    var countersRan = false;
    var observer = new IntersectionObserver(function(entries) {
      entries.forEach(function(e) {
        if(e.isIntersecting && !countersRan) {
          countersRan = true;
          document.querySelectorAll('[data-count]').forEach(function(el) {
            animateCount(el, parseInt(el.dataset.count), el.dataset.suffix||'', 1500);
          });
        }
      });
    }, {threshold:0.3});
    var statsSection = document.querySelector('.stats-grid, [data-count]');
    if(statsSection) observer.observe(statsSection);

    // 4. INJECT MOBILE TRUST STRIP after hero section
    var hero = document.querySelector('.hero-premium');
    if(hero) {
      var strip = document.createElement('div');
      strip.style.cssText = 'background:linear-gradient(135deg,rgba(2,6,23,0.98),rgba(15,23,42,0.98));border-top:1px solid rgba(212,175,55,0.4);border-bottom:1px solid rgba(212,175,55,0.4);padding:16px 20px;overflow:hidden;position:relative;';
      strip.innerHTML = '\
        <div style="display:flex;justify-content:space-around;align-items:center;gap:8px;">\
          <div style="display:flex;flex-direction:column;align-items:center;gap:3px;">\
            <span style="color:#22c55e;font-size:11px;font-weight:900;">✅ IEC</span>\
            <span style="color:#94a3b8;font-size:9px;letter-spacing:1px;">ATLPC3583G</span>\
          </div>\
          <div style="width:1px;height:30px;background:rgba(212,175,55,0.3);"></div>\
          <div style="display:flex;flex-direction:column;align-items:center;gap:3px;">\
            <span style="color:#22c55e;font-size:11px;font-weight:900;">✅ GST</span>\
            <span style="color:#94a3b8;font-size:9px;letter-spacing:1px;">REGISTERED</span>\
          </div>\
          <div style="width:1px;height:30px;background:rgba(212,175,55,0.3);"></div>\
          <div style="display:flex;flex-direction:column;align-items:center;gap:3px;">\
            <span style="color:#22c55e;font-size:11px;font-weight:900;">✅ APEDA</span>\
            <span style="color:#94a3b8;font-size:9px;letter-spacing:1px;">CERTIFIED</span>\
          </div>\
          <div style="width:1px;height:30px;background:rgba(212,175,55,0.3);"></div>\
          <div style="display:flex;flex-direction:column;align-items:center;gap:3px;">\
            <span style="color:#22c55e;font-size:11px;font-weight:900;">✅ MSME</span>\
            <span style="col  

  <!-- QUICK RFQ MODAL -->
  <div id="rfqModal" style="display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(2, 6, 23, 0.8); backdrop-filter: blur(10px); z-index: 999999; justify-content: center; align-items: center;">
      <div style="background: #0f172a; border: 1px solid rgba(212,175,55,0.4); border-radius: 20px; padding: 40px; max-width: 500px; width: 90%; box-shadow: 0 20px 50px rgba(0,0,0,0.8); position: relative;">
          <div onclick="document.getElementById('rfqModal').style.display='none';" style="position: absolute; top: 20px; right: 20px; color: #cbd5e1; cursor: pointer; font-size: 1.5rem;">✕</div>
          <h3 style="color: var(--gold); font-family: 'Playfair Display', serif; font-size: 1.8rem; margin-bottom: 20px;">Post Live Order</h3>
          <p style="color: #94a3b8; margin-bottom: 10px; font-size: 0.95rem;">Instantly broadcast your buy requirement to our vetted suppliers.</p>

<div style="margin-bottom: 25px; padding: 10px; background: rgba(220, 38, 38, 0.1); border: 1px solid rgba(220, 38, 38, 0.3); border-radius: 8px; display: flex; align-items: center; gap: 10px;">
    <span style="display: inline-block; width: 8px; height: 8px; background: #ef4444; border-radius: 50%; box-shadow: 0 0 8px #ef4444; animation: pulse 1.5s infinite;"></span>
    <span style="color: #fca5a5; font-size: 13px; font-weight: 600;" id="liveViewerCount">-- Exporters currently active and ready to quote</span>
</div>
<script>
    // Random viewer count logic (sometimes over 1000)
    document.addEventListener("DOMContentLoaded", function() {
        const countEl = document.getElementById("liveViewerCount");
        if(countEl) {
            const isHigh = Math.random() > 0.7; // 30% chance to be over 1000
            const count = isHigh ? Math.floor(Math.random() * 500) + 1000 : Math.floor(Math.random() * 800) + 100;
            countEl.innerText = count.toLocaleString() + " Exporters currently active and ready to quote";
        }
    });