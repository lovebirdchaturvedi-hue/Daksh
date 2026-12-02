const testimonials = [
                  {
                      name: "Kouamé Diaby 🇨🇮",
                      title: "Cocoa & Cashew Exporter",
                      img: "/assets/images/testimonial_franch.jpg",
                      badge: "Verified Cocoa Exporter",
                      quote: "APD Global Trade connected me with verified buyers in Europe within my first month. The secure payment system and deep market analytics completely changed how we handle bulk commodities. By utilizing their institutional elite framework, our cocoa and cashew export volumes have seen a 45% increase year-over-year. The zero-commission structure is truly a game-changing asset."
                  },
                  {
                      name: "Li Na (李娜) 🇨🇳",
                      title: "Garlic & Ginger Export Manager",
                      img: "/assets/images/testimonial_chinese.jpg",
                      badge: "Verified Garlic Exporter",
                      quote: "The volume of RFQs we receive on this premium platform is simply unmatched in the industry. Thanks to the stringent verification checks, we never have to worry about fraudulent buyers. We successfully expanded our ginger exports to 3 new continents this year alone. It is an indispensable tool for serious international trade managers."
                  },
                  {
                      name: "Muhammad Ibrahim 🇳🇬",
                      title: "Sesame & Soybean Exporter",
                      img: "/assets/images/testimonial_nigeria.jpg",
                      badge: "Verified Sesame Exporter",
                      quote: "Finally, a platform that understands real commodities trade at scale. The verified buyer badges save our team weeks of due diligence. When we negotiate a 500-ton sesame shipment, we do it with absolute confidence knowing APD has vetted the other party's financials. Unparalleled trust and efficiency."
                  },
                  {
                      name: "Pinkesh Patel 🇮🇳",
                      title: "Cumin Seeds, Coriander & more",
                      img: "/assets/images/testimonial_gujrati.jpg",
                      badge: "Verified Spices Exporter",
                      quote: "Since joining the Institutional Elite plan, our cumin seed exports have grown by 300%. The global reach and institutional dashboard give us a bird's-eye view of real-time market demands. We replaced three different brokers just by using this direct networking system. It is simply phenomenal."
                  },
                  {
                      name: "Tariq Al-Mansoor 🇦🇪",
                      title: "Managing Director, Al-Mansoor Imports",
                      img: "/assets/images/thumb_arabic.jpg",
                      badge: "Verified Dubai Buyer",
                      quote: "The level of verification on APD Global is outstanding. We source high-quality agro commodities safely and efficiently for the UAE market. Being able to view real-time compliance metrics before issuing a Letter of Credit has streamlined our import cycle by almost 60%. Highly recommended for elite buyers."
                  },
                  {
                      name: "Jean-Luc Moreau 🇫🇷",
                      title: "Commodities Partner, France",
                      img: "/assets/images/thumb_french2.jpg",
                      badge: "Verified European Buyer",
                      quote: "We found reliable suppliers for organic grains in just 48 hours. The zero-commission model is a huge benefit for our margins. European procurement requires strict traceability, and the transparency provided by APD Global's verified exporter profiles gives us exactly what we need to execute multi-million euro deals securely."
                  },
                  {
                      name: "Elena Rostova 🇪🇸",
                      title: "Agri-Trading Director, Spain",
                      img: "/assets/images/thumb_spanish.jpg",
                      badge: "Verified Europe Buyer",
                      quote: "The platform's direct access to verified exporters worldwide has completely streamlined our procurement process. We used to spend a massive amount of capital on sourcing agents across South America and Asia. Now, the Elite network brings the most reputable suppliers straight to our dashboard with zero hassle."
                  },
                  {
                      name: "Mateus Silva 🇵🇹",
                      title: "Global Sourcing Director",
                      img: "/assets/images/thumb_portuguese.jpg",
                      badge: "Verified Portugal Buyer",
                      quote: "A truly premium marketplace. We have successfully closed multiple six-figure deals through the Elite network. The intuitive interface combined with 100% verified members ensures that every RFQ we post receives serious, high-quality bids. APD has become the backbone of our global sourcing strategy."
                  },
                  {
                      name: "Sarah Jenkins 🇬🇧",
                      title: "Head of Sourcing, Euro Foods UK",
                      img: "/assets/images/thumb_uk.jpg",
                      badge: "Verified UK Buyer",
                      quote: "The background checks give us immense confidence. We only trade with APD Verified Members now. Sourcing bulk commodities for the UK food sector requires absolute reliability. Having a direct line to top-tier, compliant suppliers across the globe without paying hidden broker fees is revolutionary."
                  },
                  {
                      name: "Ananya Das 🇮🇳",
                      title: "MD, Bengal Rice & Grain Trade",
                      img: "/assets/images/thumb_bengali.jpg",
                      badge: "Verified Rice Exporter",
                      quote: "Our premium rice exports have skyrocketed since we launched our profile. The institutional buyers here are serious and ready to transact. Unlike other B2B platforms cluttered with spam inquiries, APD provides a curated, high-end environment where genuine trade happens rapidly and securely."
                  },
                  {
                      name: "Carlos Mendez 🇦🇪",
                      title: "Import Manager, Gulf Distributing",
                      img: "/assets/images/thumb_gulf.jpg",
                      badge: "Verified Gulf Buyer",
                      quote: "The seamless RFQ system and direct negotiation channels have cut our sourcing time by over 50%. Gulf Distributing handles massive volumes daily, and the ability to instantly connect with verified agricultural producers on a visually stunning, secure platform is exactly the upgrade our procurement team needed."
                  },
                  {
                      name: "David Chen 🇸🇬",
                      title: "Commodities Buyer, Singapore",
                      img: "/assets/images/thumb_asian.jpg",
                      badge: "Verified Singapore Partner",
                      quote: "Exceptional platform functionality and hyper-premium design. The verification process ensures we are always dealing with legitimate, capable businesses in the APAC region. The transition to APD Global Trade has modernized our entire commodities purchasing flow, saving us thousands in traditional commission fees."
                  }
              ];

              const animations = ['anim-flip', 'anim-scale', 'anim-slide', 'anim-swing'];
              let currentIndex = 0;
              const wrapper = document.getElementById('dynamic-testimonial-wrapper');

              function renderTestimonial() {
                  const t = testimonials[currentIndex];
                  const animClass = animations[Math.floor(Math.random() * animations.length)];
                  
                  const html = `
                      <div class="testi-card-8d ${animClass}">
                          <div class="testi-avatar-8d">
                              <img src="${t.img}" alt="${t.name}">
                          </div>
                          <h4 style="color: #fff; font-size: 26px; font-weight: 800; margin: 0 0 8px; font-family: 'Outfit', sans-serif;">${t.name}</h4>
                          <p style="color: var(--gold); font-size: 16px; font-weight: 700; margin: 0 0 25px; text-transform: uppercase; letter-spacing: 1px;">${t.title}</p>
                          <div style="flex-grow: 1; max-width: 800px;">
                              <p style="color: #cbd5e1; font-size: 19px; font-style: italic; line-height: 1.7; margin: 0 0 35px; font-weight: 300;">"${t.quote}"</p>
                          </div>
                          <span style="font-size: 14px; background: rgba(34, 197, 94, 0.2); color: #4ade80; padding: 8px 24px; border-radius: 30px; font-weight: 800; border: 1px solid rgba(34,197,94,0.4); text-transform: uppercase; letter-spacing: 1px;">✅ ${t.badge}</span>
                      </div>
                  `;
                  
                  wrapper.innerHTML = html;
                  currentIndex = (currentIndex + 1) % testimonials.length;
              }

              // Initial render
              renderTestimonial();
              
              // Rotate every 10 seconds
              setInterval(renderTestimonial, 10000);