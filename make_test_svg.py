svg_content = '''<svg width="420" height="380" viewBox="0 0 420 380" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <filter id="env-shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="rgba(0,0,0,0.28)"/>
    </filter>
    <filter id="card-shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="rgba(0,0,0,0.14)"/>
    </filter>
    <filter id="flap-shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="rgba(0,0,0,0.32)"/>
    </filter>
    <linearGradient id="flap-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8f151f"/>
      <stop offset="100%" stop-color="#6d0c14"/>
    </linearGradient>
    <linearGradient id="body-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#780d16"/>
      <stop offset="100%" stop-color="#50070c"/>
    </linearGradient>
  </defs>

  <!-- Envelope Body (rotated 13 deg around (210, 180)) -->
  <g transform="rotate(13 210 180)" filter="url(#env-shadow)">
    <rect x="45" y="60" width="330" height="215" rx="4" fill="url(#body-grad)" />
    <!-- Inner pocket side flaps -->
    <path d="M 45 60 L 210 175 L 45 275 Z" fill="#610a11" opacity="0.5" />
    <path d="M 375 60 L 210 175 L 375 275 Z" fill="#58080f" opacity="0.6" />
    <path d="M 45 275 L 210 170 L 375 275 Z" fill="#700d15" />
  </g>

  <!-- Flap pointing down (rotated 13 deg with envelope) -->
  <g transform="rotate(13 210 180)" filter="url(#flap-shadow)">
    <path d="M 45 60 L 210 180 L 375 60 Z" fill="url(#flap-grad)" />
  </g>
</svg>'''

with open('test_envelope_clean.svg', 'w', encoding='utf-8') as f:
    f.write(svg_content)
print('Saved test_envelope_clean.svg successfully!')
