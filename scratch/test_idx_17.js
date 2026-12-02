document.addEventListener("DOMContentLoaded", function() {
        if(document.getElementById("globe-container")) {
            VANTA.GLOBE({
              el: "#globe-container",
              mouseControls: true,
              touchControls: true,
              gyroControls: true,
              minHeight: 200.00,
              minWidth: 200.00,
              scale: 1.00,
              scaleMobile: 0.75,
              color: 0xc9a44a,       
              color2: 0x0b1d36,      
              size: 0.70,
              backgroundColor: 0x000000,
              backgroundAlpha: 0.0 
            });
        }
        if(document.getElementById("vanta-middle")) {
            VANTA.NET({
              el: "#vanta-middle",
              mouseControls: true,
              touchControls: true,
              gyroControls: false,
              minHeight: 200.00,
              minWidth: 200.00,
              scale: 1.00,
              scaleMobile: 1.00,
              color: 0xc9a44a,
              backgroundColor: 0x020617,
              points: 10.00,
              maxDistance: 20.00,
              spacing: 15.00
            });
        }
        if(document.getElementById("vanta-bottom")) {
            VANTA.HALO({
              el: "#vanta-bottom",
              mouseControls: true,
              touchControls: true,
              gyroControls: false,
              minHeight: 200.00,
              minWidth: 200.00,
              scale: 1.00,
              scaleMobile: 1.00,
              backgroundColor: 0x020617,
              baseColor: 0x0f172a,
              xOffset: 0.00,
              yOffset: 0.00,
              size: 1.20,
              amplitudeFactor: 1.50
            });
        }
    });