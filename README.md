<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 420" width="1000" height="420">
  <defs>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#00f0ff"/>
      <stop offset="1" stop-color="#ff3cac"/>
    </linearGradient>
    <filter id="g" x="-20%" y="-50%" width="140%" height="200%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect width="1000" height="420" rx="18" fill="#0a0c1a" stroke="#3b2f6b" stroke-width="2"/>
  <text x="30" y="46" font-family="'Courier New', monospace" font-size="22" font-weight="700" fill="#00f0ff">[ PLAYER STATS ]</text>
  <text x="970" y="46" text-anchor="end" font-family="'Courier New', monospace" font-size="14" fill="#7aa2f7">CLASS: FULL-STACK MAGE</text>
  <line x1="30" y1="62" x2="970" y2="62" stroke="#3b2f6b"/>

  <g font-family="'Courier New', monospace" font-size="16" fill="#e6edf3">
    <!-- row template: label, track, bar, value -->
    <text x="30" y="104">FRONTEND</text>
    <rect x="230" y="88" width="640" height="16" rx="8" fill="#161a33"/>
    <rect x="230" y="88" width="0" height="16" rx="8" fill="url(#bar)" filter="url(#g)"><animate attributeName="width" from="0" to="576" dur="1.6s" fill="freeze"/></rect>
    <text x="970" y="104" text-anchor="end" fill="#7aa2f7">LV 90</text>

    <text x="30" y="158">THREE.JS / 3D</text>
    <rect x="230" y="142" width="640" height="16" rx="8" fill="#161a33"/>
    <rect x="230" y="142" width="0" height="16" rx="8" fill="url(#bar)" filter="url(#g)"><animate attributeName="width" from="0" to="480" dur="1.8s" fill="freeze"/></rect>
    <text x="970" y="158" text-anchor="end" fill="#7aa2f7">LV 75</text>

    <text x="30" y="212">BACKEND / NODE</text>
    <rect x="230" y="196" width="640" height="16" rx="8" fill="#161a33"/>
    <rect x="230" y="196" width="0" height="16" rx="8" fill="url(#bar)" filter="url(#g)"><animate attributeName="width" from="0" to="512" dur="2s" fill="freeze"/></rect>
    <text x="970" y="212" text-anchor="end" fill="#7aa2f7">LV 80</text>

    <text x="30" y="266">REAL-TIME APPS</text>
    <rect x="230" y="250" width="640" height="16" rx="8" fill="#161a33"/>
    <rect x="230" y="250" width="0" height="16" rx="8" fill="url(#bar)" filter="url(#g)"><animate attributeName="width" from="0" to="448" dur="2.2s" fill="freeze"/></rect>
    <text x="970" y="266" text-anchor="end" fill="#7aa2f7">LV 70</text>

    <text x="30" y="320">PYTHON</text>
    <rect x="230" y="304" width="640" height="16" rx="8" fill="#161a33"/>
    <rect x="230" y="304" width="0" height="16" rx="8" fill="url(#bar)" filter="url(#g)"><animate attributeName="width" from="0" to="448" dur="2.4s" fill="freeze"/></rect>
    <text x="970" y="320" text-anchor="end" fill="#7aa2f7">LV 70</text>

    <text x="30" y="374">CHAI POWER ☕</text>
    <rect x="230" y="358" width="640" height="16" rx="8" fill="#161a33"/>
    <rect x="230" y="358" width="0" height="16" rx="8" fill="url(#bar)" filter="url(#g)"><animate attributeName="width" from="0" to="640" dur="2.6s" fill="freeze"/></rect>
    <text x="970" y="374" text-anchor="end" fill="#ffb347">MAX</text>
  </g>
</svg>
