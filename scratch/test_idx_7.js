(function(){
        var items = document.querySelectorAll('#apd-manifesto .manifesto-reveal');
        if(!items.length) return;
        var obs = new IntersectionObserver(function(entries){
          entries.forEach(function(e){
            if(e.isIntersecting) { e.target.classList.add('visible'); obs.unobserve(e.target); }
          });
        },{threshold:0.15});
        items.forEach(function(el){ obs.observe(el); });
      })();