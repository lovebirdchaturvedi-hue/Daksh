/**
 * APD Global Trade — Public RFQ "Connect with Buyer" Notification & Membership Transfer
 */
(function () {
    function ensureModal() {
        let modal = document.getElementById('apdConnectBuyerModal');
        if (modal) return modal;

        modal = document.createElement('div');
        modal.id = 'apdConnectBuyerModal';
        modal.style.cssText = [
            'display:none',
            'position:fixed',
            'inset:0',
            'background:rgba(15,23,42,0.72)',
            'backdrop-filter:blur(10px)',
            'z-index:1000001',
            'align-items:center',
            'justify-content:center',
            'padding:16px'
        ].join(';');

        modal.innerHTML = `
          <div style="background:#ffffff;color:#0f172a;border:2px solid #d4af37;border-radius:24px;padding:30px 26px;max-width:480px;width:100%;box-shadow:0 28px 80px rgba(15,23,42,0.28);position:relative;text-align:center;font-family:'Plus Jakarta Sans','Inter',sans-serif;">
            <button type="button" id="apdConnectCloseBtn" style="position:absolute;top:16px;right:16px;width:34px;height:34px;border-radius:50%;border:1px solid #e2e8f0;background:#f8fafc;color:#475569;font-size:18px;font-weight:800;cursor:pointer;">✕</button>

            <div style="width:58px;height:58px;border-radius:50%;background:#fffbeb;border:2px solid #d4af37;display:flex;align-items:center;justify-content:center;font-size:28px;margin:0 auto 14px auto;">🛡️</div>

            <span style="display:inline-block;background:#fef3c7;color:#92400e;font-size:11px;font-weight:800;padding:4px 12px;border-radius:50px;letter-spacing:1px;text-transform:uppercase;margin-bottom:10px;">
              SUPPLIER VERIFICATION NOTICE
            </span>

            <h3 style="margin:0 0 10px 0;font-size:22px;font-weight:900;color:#0f172a;font-family:'Playfair Display',serif;">
              You are not yet our verified supplier
            </h3>

            <p id="apdConnectContext" style="margin:0 0 14px 0;font-size:13.5px;font-weight:700;color:#b45309;"></p>

            <div style="background:#fffdf7;border:1.5px solid #fde68a;border-radius:14px;padding:16px;text-align:left;font-size:13.5px;color:#334155;line-height:1.65;margin-bottom:18px;">
              <p style="margin:0 0 8px 0;">
                We are transferring you to our <b>Membership Page</b> to complete supplier verification.
              </p>
              <p style="margin:0 0 8px 0;">
                ✅ <b>Once paid, within 24–48 hours</b> your account will be activated and your <b>dedicated trade manager</b> will reach out to you.
              </p>
              <p style="margin:0;">
                📲 Or you can send a message directly on WhatsApp to <b style="color:#0f172a;">+91 99903 32340</b>.
              </p>
            </div>

            <div id="apdRedirectNotice" style="font-size:12.5px;font-weight:700;color:#64748b;margin-bottom:16px;">
              Transferring to Membership Page in <span id="apdCountdownSec" style="color:#b45309;font-weight:900;">5</span> seconds...
            </div>

            <div style="display:flex;flex-direction:column;gap:10px;">
              <a href="/membership.html" style="display:block;width:100%;padding:14px 18px;border-radius:50px;background:linear-gradient(135deg,#fde047,#d4af37);color:#0f172a;font-weight:900;font-size:14.5px;text-decoration:none;box-shadow:0 8px 22px rgba(212,175,55,0.35);">
                Transfer to Membership Page Now →
              </a>
              <a id="apdWaConnectLink" href="https://wa.me/919990332340" target="_blank" style="display:block;width:100%;padding:13px 18px;border-radius:50px;background:linear-gradient(135deg,#25D366,#128C7E);color:#ffffff;font-weight:800;font-size:14px;text-decoration:none;">
                💬 Message +91 99903 32340 on WhatsApp
              </a>
            </div>
          </div>
        `;

        document.body.appendChild(modal);

        modal.querySelector('#apdConnectCloseBtn').addEventListener('click', function () {
            if (window._apdTransferTimer) clearInterval(window._apdTransferTimer);
            modal.style.display = 'none';
        });
        modal.addEventListener('click', function (e) {
            if (e.target === modal) {
                if (window._apdTransferTimer) clearInterval(window._apdTransferTimer);
                modal.style.display = 'none';
            }
        });

        return modal;
    }

    window.apdConnectBuyer = function (commodity, rfqId) {
        const modal = ensureModal();
        const ctxEl = document.getElementById('apdConnectContext');
        const waLink = document.getElementById('apdWaConnectLink');
        const secEl = document.getElementById('apdCountdownSec');

        const label = commodity ? `${commodity}${rfqId ? ' (RFQ #' + rfqId + ')' : ''}` : 'this Verified Buyer RFQ';
        if (ctxEl) ctxEl.innerText = 'Selected Buyer Order: ' + label;

        if (waLink) {
            const msg = `Hi APD Global Trade, I want to connect with the buyer for ${label} and activate my Verified Supplier Membership.`;
            waLink.href = 'https://wa.me/919990332340?text=' + encodeURIComponent(msg);
        }

        modal.style.display = 'flex';

        if (window._apdTransferTimer) clearInterval(window._apdTransferTimer);
        let secs = 5;
        if (secEl) secEl.innerText = String(secs);
        window._apdTransferTimer = setInterval(function () {
            secs -= 1;
            if (secEl) secEl.innerText = String(Math.max(0, secs));
            if (secs <= 0) {
                clearInterval(window._apdTransferTimer);
                window.location.href = '/membership.html';
            }
        }, 1000);
    };
})();
