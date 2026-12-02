
    let currentLeadId = '';
    function openQuoteModal(leadId) {
        currentLeadId = leadId;
        document.getElementById('quoteModal').style.display = 'flex';
        document.getElementById('quoteFormSection').style.display = 'block';
        document.getElementById('paymentPromptSection').style.display = 'none';
        document.getElementById('supplierQuoteForm').reset();
    }
    
    function showPaymentPrompt() {
        document.getElementById('quoteFormSection').style.display = 'none';
        document.getElementById('paymentPromptSection').style.display = 'block';
        
        document.getElementById('payQuoteBtn').onclick = function() {
            window.location.href = '/membership.html' + currentLeadId;
        };
    }
    