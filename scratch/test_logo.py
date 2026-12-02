# test logo
svg_logo = """<svg width="52" height="52" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="goldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fef08a" />
      <stop offset="25%" stop-color="#facc15" />
      <stop offset="60%" stop-color="#d4af37" />
      <stop offset="100%" stop-color="#854d0e" />
    </linearGradient>
    <linearGradient id="metalRim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#facc15" />
      <stop offset="50%" stop-color="#451a03" />
      <stop offset="100%" stop-color="#facc15" />
    </linearGradient>
    <radialGradient id="discBg" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#0f172a" />
      <stop offset="85%" stop-color="#020617" />
      <stop offset="100%" stop-color="#000000" />
    </radialGradient>
    <filter id="goldGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="1.5" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>
  <!-- Outer Rim with bevel -->
  <circle cx="50" cy="50" r="48" stroke="url(#goldGrad)" stroke-width="2.5" />
  <circle cx="50" cy="50" r="45.5" stroke="url(#metalRim)" stroke-width="1.2" />
  <circle cx="50" cy="50" r="43.5" fill="url(#discBg)" />
  <!-- Precision Cog / Compass Points -->
  <circle cx="50" cy="50" r="42" stroke="url(#goldGrad)" stroke-width="0.8" stroke-dasharray="2 3" opacity="0.6" />
  <!-- Subtle Globe Wireframe -->
  <ellipse cx="50" cy="50" rx="36" ry="16" stroke="url(#goldGrad)" stroke-width="0.75" opacity="0.3" />
  <ellipse cx="50" cy="50" rx="16" ry="36" stroke="url(#goldGrad)" stroke-width="0.75" opacity="0.3" />
  <line x1="14" y1="50" x2="86" y2="50" stroke="url(#goldGrad)" stroke-width="0.75" opacity="0.35" />
  <line x1="50" y1="14" x2="50" y2="86" stroke="url(#goldGrad)" stroke-width="0.75" opacity="0.35" />
  <!-- Inner Ring -->
  <circle cx="50" cy="50" r="30" stroke="url(#goldGrad)" stroke-width="1" opacity="0.45" />
  <!-- Premium Monogram -->
  <text x="50" y="58" font-family="'Cinzel', 'Playfair Display', Georgia, serif" font-size="25" font-weight="900" fill="url(#goldGrad)" text-anchor="middle" letter-spacing="1.5" filter="url(#goldGlow)">APD</text>
  <!-- Top Star and Bottom Badge -->
  <polygon points="50,17 52,22 57,22 53,25 54,30 50,27 46,30 47,25 43,22 48,22" fill="url(#goldGrad)" />
  <text x="50" y="80" font-family="'Outfit', -apple-system, sans-serif" font-size="6" font-weight="800" fill="#facc15" text-anchor="middle" letter-spacing="1.8">GLOBAL</text>
</svg>"""
print("SVG ready, length:", len(svg_logo))
