function switchTab(tab) {
            document.querySelectorAll('.pricing-tab').forEach(el => el.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
            
            if(tab === 'memberships') {
                document.querySelectorAll('.pricing-tab')[0].classList.add('active');
                document.getElementById('tab-memberships').classList.add('active');
            } else {
                document.querySelectorAll('.pricing-tab')[1].classList.add('active');
                document.getElementById('tab-trials').classList.add('active');
            }
        }