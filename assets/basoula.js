/* د/بسوله — capsule mascot, inline SVG */
export const basoulaSVG = (size = 96, mood = 'happy') => `
<svg class="bs-svg" viewBox="0 0 120 140" width="${size}" height="${size*140/120}" role="img" aria-label="د/بسوله">
  <defs>
    <linearGradient id="bsg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff"/><stop offset=".52" stop-color="#f6efd8"/>
      <stop offset=".53" stop-color="#1f6b4f"/><stop offset="1" stop-color="#164e3a"/>
    </linearGradient>
  </defs>
  <ellipse cx="60" cy="132" rx="30" ry="5" fill="rgba(36,31,25,.13)"/>
  <g class="bs-body">
    <path d="M34 34h52a18 18 0 0 1 18 18v36a18 18 0 0 1-18 18H34a18 18 0 0 1-18-18V52a18 18 0 0 1 18-18z" fill="url(#bsg)" stroke="#241f19" stroke-width="4"/>
    <path d="M16 70h88" stroke="#241f19" stroke-width="3" opacity=".35"/>
    <path d="M30 52c6-8 14-11 22-11" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".55" fill="none"/>
    <!-- stethoscope -->
    <path d="M46 96c0 8 6 14 14 14s14-6 14-14" fill="none" stroke="#ffd63c" stroke-width="4" stroke-linecap="round"/>
    <circle cx="60" cy="112" r="5" fill="#ffd63c" stroke="#241f19" stroke-width="2.5"/>
    <!-- face -->
    <g class="bs-eyes">
      <ellipse cx="47" cy="64" rx="5.6" ry="6.4" fill="#241f19"/>
      <ellipse cx="73" cy="64" rx="5.6" ry="6.4" fill="#241f19"/>
      <circle cx="48.8" cy="61.6" r="1.9" fill="#fff"/>
      <circle cx="74.8" cy="61.6" r="1.9" fill="#fff"/>
    </g>
    <path d="${mood==='oops' ? 'M52 79q8 -5 16 0' : 'M51 77q9 8 18 0'}" fill="none" stroke="#241f19" stroke-width="3.2" stroke-linecap="round"/>
    <circle cx="36" cy="76" r="4.6" fill="#e98b7a" opacity=".5"/>
    <circle cx="84" cy="76" r="4.6" fill="#e98b7a" opacity=".5"/>
    <!-- white coat -->
    <g class="bs-coat">
      <path d="M20 84c0-3 2-5 5-5h70c3 0 5 2 5 5v22a18 18 0 0 1-18 18H38a18 18 0 0 1-18-18z" fill="#fffdf6" stroke="#241f19" stroke-width="3.6" stroke-linejoin="round"/>
      <path d="M46 80l14 16 14-16" fill="none" stroke="#241f19" stroke-width="2.8" stroke-linejoin="round"/>
      <path d="M60 96v24" stroke="#241f19" stroke-width="2" opacity=".35"/>
      <circle cx="60" cy="105" r="2.4" fill="#0f766e"/>
      <circle cx="60" cy="114" r="2.4" fill="#0f766e"/>
      <rect x="68" y="100" width="13" height="10" rx="2" fill="#e3f2f1" stroke="#241f19" stroke-width="2"/>
      <path d="M74 100v-5" stroke="#cf3f2f" stroke-width="2.4" stroke-linecap="round"/>
      <g transform="translate(33,101)">
        <rect x="-6" y="-2.2" width="12" height="4.4" rx="1" fill="#cf3f2f"/>
        <rect x="-2.2" y="-6" width="4.4" height="12" rx="1" fill="#cf3f2f"/>
      </g>
    </g>
    <!-- arms -->
    <g class="bs-arm-l"><path d="M16 74c-8 2-12 8-12 14" fill="none" stroke="#241f19" stroke-width="4" stroke-linecap="round"/></g>
    <g class="bs-arm-r"><path d="M104 74c8 2 12 8 12 14" fill="none" stroke="#241f19" stroke-width="4" stroke-linecap="round"/></g>
    <!-- cap -->
    <path d="M38 30h44l-6-14H44z" fill="#fffdf6" stroke="#241f19" stroke-width="3.4" stroke-linejoin="round"/>
    <path d="M60 16v-6" stroke="#241f19" stroke-width="3" stroke-linecap="round"/>
    <circle cx="60" cy="9" r="3.4" fill="#cf3f2f"/>
  </g>
</svg>`;

export const basoulaBubble = (text, size = 44) => `
<div class="tip"><div class="bs-avatar">${basoulaSVG(size)}</div><div class="tip-txt"><b><span class="ar-only">د/بسوله:</span><span class="i18n">Dr. Basoula:</span></b> ${text}</div></div>`;
