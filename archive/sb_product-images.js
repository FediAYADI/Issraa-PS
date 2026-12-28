// Product image generator - creates SVG buckets or bags on the fly
// No external dependencies - always works

function generateProductSVG(product, size = 'medium') {
    const isBucket = ['bucket', 'seau'].includes(product.imgType) ||
        /SMARTOPRET|SMARTPROOF|SMARTPATE|FLEXYREP|ECOPRET|SMARTETANCHE|SMARTREP/.test(product.name);

    // Extract colors from gradient
    const gradient = product.gradient || 'linear-gradient(135deg, #1e3a5f, #2c5282)';
    const colorMatch = gradient.match(/#[0-9a-fA-F]{6}/g);
    const color1 = colorMatch ? colorMatch[0] : '#1e3a5f';
    const color2 = colorMatch && colorMatch[1] ? colorMatch[1] : '#2c5282';

    // Product name split for label
    const nameParts = product.name.replace(/®|\s+/g, '§').split('§').filter(Boolean);
    const mainName = nameParts[0] || product.name;
    const subName = nameParts.slice(1).join(' ');

    if (isBucket) {
        return generateBucket(mainName, subName, color1, color2, product.tag || '');
    }
    return generateBag(mainName, subName, color1, color2, product.tag || '');
}

function generateBucket(mainName, subName, color1, color2, tag) {
    const uid = Math.random().toString(36).substring(2, 9);
    return `data:image/svg+xml;utf8,${encodeURIComponent(`
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500" width="400" height="500">
    <defs>
        <linearGradient id="bg-${uid}" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="${color1}"/>
            <stop offset="100%" stop-color="${color2}"/>
        </linearGradient>
        <linearGradient id="body-${uid}" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="${color1}" stop-opacity="0.85"/>
            <stop offset="45%" stop-color="${color2}"/>
            <stop offset="100%" stop-color="${color1}" stop-opacity="0.85"/>
        </linearGradient>
        <linearGradient id="lid-${uid}" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#f5f5f5"/>
            <stop offset="100%" stop-color="#d0d0d0"/>
        </linearGradient>
    </defs>

    <!-- Background -->
    <rect width="400" height="500" fill="#f8f9fa"/>

    <!-- Bucket shadow -->
    <ellipse cx="200" cy="450" rx="140" ry="15" fill="rgba(0,0,0,0.15)"/>

    <!-- Bucket handle -->
    <path d="M 110 130 Q 90 60 200 55 Q 310 60 290 130" stroke="#333" stroke-width="6" fill="none" stroke-linecap="round"/>

    <!-- Bucket lid -->
    <ellipse cx="200" cy="110" rx="125" ry="18" fill="url(#lid-${uid})" stroke="#999" stroke-width="2"/>

    <!-- Bucket body -->
    <path d="M 75 115 L 90 435 Q 200 460 310 435 L 325 115 Z" fill="url(#body-${uid})" stroke="rgba(0,0,0,0.15)" stroke-width="1"/>

    <!-- White label -->
    <rect x="90" y="180" width="220" height="200" fill="white" stroke="#e0e0e0" stroke-width="1" rx="4"/>

    <!-- SmartBat brand strip -->
    <rect x="90" y="180" width="220" height="35" fill="url(#bg-${uid})"/>
    <text x="200" y="203" font-family="Arial Black, sans-serif" font-size="18" font-weight="900" fill="white" text-anchor="middle" letter-spacing="1">SMARTBAT</text>

    <!-- Product name -->
    <text x="200" y="260" font-family="Arial Black, sans-serif" font-size="24" font-weight="900" fill="${color1}" text-anchor="middle" letter-spacing="0.5">${mainName}</text>
    ${subName ? `<text x="200" y="288" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="${color2}" text-anchor="middle">${subName}</text>` : ''}

    <!-- Tag -->
    ${tag ? `<rect x="130" y="310" width="140" height="28" fill="${color2}" rx="14"/>
    <text x="200" y="329" font-family="Arial, sans-serif" font-size="12" font-weight="700" fill="white" text-anchor="middle" letter-spacing="1">${tag.toUpperCase()}</text>` : ''}

    <!-- Bottom text -->
    <text x="200" y="365" font-family="Arial, sans-serif" font-size="10" fill="#888" text-anchor="middle">FABRIQUÉ EN TUNISIE</text>

    <!-- Highlight -->
    <path d="M 85 130 L 92 400" stroke="rgba(255,255,255,0.35)" stroke-width="3" fill="none"/>
</svg>
    `.trim())}`;
}

function generateBag(mainName, subName, color1, color2, tag) {
    const uid = Math.random().toString(36).substring(2, 9);
    return `data:image/svg+xml;utf8,${encodeURIComponent(`
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500" width="400" height="500">
    <defs>
        <linearGradient id="bg-${uid}" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="${color1}"/>
            <stop offset="100%" stop-color="${color2}"/>
        </linearGradient>
        <linearGradient id="body-${uid}" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="${color1}" stop-opacity="0.9"/>
            <stop offset="50%" stop-color="${color2}"/>
            <stop offset="100%" stop-color="${color1}" stop-opacity="0.9"/>
        </linearGradient>
    </defs>

    <!-- Background -->
    <rect width="400" height="500" fill="#f8f9fa"/>

    <!-- Shadow -->
    <ellipse cx="200" cy="460" rx="150" ry="14" fill="rgba(0,0,0,0.15)"/>

    <!-- Bag body -->
    <path d="M 70 80 Q 200 60 330 80 L 320 445 Q 200 465 80 445 Z"
          fill="url(#body-${uid})" stroke="rgba(0,0,0,0.15)" stroke-width="1"/>

    <!-- Bag top fold -->
    <path d="M 70 80 Q 200 105 330 80 L 325 110 Q 200 130 75 110 Z" fill="rgba(0,0,0,0.15)"/>

    <!-- Bag creases -->
    <line x1="140" y1="120" x2="135" y2="440" stroke="rgba(255,255,255,0.15)" stroke-width="1"/>
    <line x1="260" y1="120" x2="265" y2="440" stroke="rgba(0,0,0,0.1)" stroke-width="1"/>

    <!-- White label area -->
    <rect x="85" y="170" width="230" height="220" fill="white" stroke="#e0e0e0" stroke-width="1" rx="4"/>

    <!-- SmartBat brand strip -->
    <rect x="85" y="170" width="230" height="38" fill="url(#bg-${uid})"/>
    <text x="200" y="195" font-family="Arial Black, sans-serif" font-size="19" font-weight="900" fill="white" text-anchor="middle" letter-spacing="1.5">SMARTBAT</text>

    <!-- Product name -->
    <text x="200" y="255" font-family="Arial Black, sans-serif" font-size="26" font-weight="900" fill="${color1}" text-anchor="middle" letter-spacing="0.5">${mainName}</text>
    ${subName ? `<text x="200" y="285" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="${color2}" text-anchor="middle">${subName}</text>` : ''}

    <!-- Weight indicator -->
    <circle cx="200" cy="335" r="30" fill="${color2}" opacity="0.15"/>
    <text x="200" y="330" font-family="Arial Black, sans-serif" font-size="18" font-weight="900" fill="${color1}" text-anchor="middle">25</text>
    <text x="200" y="348" font-family="Arial, sans-serif" font-size="10" font-weight="700" fill="${color1}" text-anchor="middle">KG</text>

    <!-- Tag -->
    ${tag ? `<rect x="130" y="365" width="140" height="24" fill="${color2}" rx="12"/>
    <text x="200" y="382" font-family="Arial, sans-serif" font-size="11" font-weight="700" fill="white" text-anchor="middle" letter-spacing="1">${tag.toUpperCase()}</text>` : ''}

    <!-- Highlight -->
    <path d="M 82 100 Q 90 250 90 430" stroke="rgba(255,255,255,0.25)" stroke-width="3" fill="none"/>
</svg>
    `.trim())}`;
}

// Blog image generator
function generateBlogSVG(article) {
    const themes = {
        'Événement': { color1: '#c0392b', color2: '#e74c3c', icon: '🎉' },
        'Entreprise': { color1: '#1e3a5f', color2: '#2c5282', icon: '🏢' },
        'Médias': { color1: '#8e44ad', color2: '#9b59b6', icon: '📻' },
        'Innovation': { color1: '#27ae60', color2: '#229954', icon: '🌱' }
    };
    const theme = themes[article.category] || themes['Entreprise'];
    const uid = Math.random().toString(36).substring(2, 9);
    const title = (article.title || '').substring(0, 40);

    return `data:image/svg+xml;utf8,${encodeURIComponent(`
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="800" height="500">
    <defs>
        <linearGradient id="bg-${uid}" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="${theme.color1}"/>
            <stop offset="100%" stop-color="${theme.color2}"/>
        </linearGradient>
        <pattern id="pattern-${uid}" x="0" y="0" width="60" height="60" patternUnits="userSpaceOnUse">
            <circle cx="30" cy="30" r="1.5" fill="rgba(255,255,255,0.15)"/>
        </pattern>
    </defs>

    <rect width="800" height="500" fill="url(#bg-${uid})"/>
    <rect width="800" height="500" fill="url(#pattern-${uid})"/>

    <!-- Diagonal accent -->
    <path d="M 0 400 L 800 200 L 800 500 L 0 500 Z" fill="rgba(0,0,0,0.2)"/>

    <!-- Icon circle -->
    <circle cx="400" cy="200" r="80" fill="rgba(255,255,255,0.2)"/>
    <text x="400" y="235" font-size="80" text-anchor="middle">${theme.icon}</text>

    <!-- Category tag -->
    <rect x="330" y="310" width="140" height="34" rx="17" fill="rgba(255,255,255,0.95)"/>
    <text x="400" y="333" font-family="Arial, sans-serif" font-size="14" font-weight="700" fill="${theme.color1}" text-anchor="middle" letter-spacing="1.5">${(article.category || '').toUpperCase()}</text>

    <!-- SMARTBAT brand -->
    <text x="400" y="380" font-family="Arial Black, sans-serif" font-size="24" font-weight="900" fill="white" text-anchor="middle" letter-spacing="3">SMARTBAT</text>
    <text x="400" y="405" font-family="Arial, sans-serif" font-size="12" font-weight="600" fill="rgba(255,255,255,0.85)" text-anchor="middle" letter-spacing="2">SMART SOLUTIONS</text>
</svg>
    `.trim())}`;
}

// Banner generator
function generateBannerSVG(type = 'default') {
    const uid = Math.random().toString(36).substring(2, 9);
    return `data:image/svg+xml;utf8,${encodeURIComponent(`
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 800" width="1920" height="800" preserveAspectRatio="xMidYMid slice">
    <defs>
        <linearGradient id="bg-${uid}" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#76B82A"/>
            <stop offset="100%" stop-color="#5A9420"/>
        </linearGradient>
        <pattern id="grid-${uid}" x="0" y="0" width="80" height="80" patternUnits="userSpaceOnUse">
            <path d="M 80 0 L 0 0 0 80" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="1"/>
        </pattern>
    </defs>
    <rect width="1920" height="800" fill="url(#bg-${uid})"/>
    <rect width="1920" height="800" fill="url(#grid-${uid})"/>

    <!-- Building silhouettes -->
    <g fill="rgba(0,0,0,0.25)">
        <rect x="100" y="500" width="80" height="300"/>
        <rect x="200" y="450" width="120" height="350"/>
        <rect x="340" y="480" width="60" height="320"/>
        <rect x="420" y="420" width="140" height="380"/>
        <rect x="580" y="500" width="100" height="300"/>
        <rect x="700" y="440" width="80" height="360"/>
        <rect x="800" y="480" width="120" height="320"/>
        <rect x="940" y="420" width="100" height="380"/>
        <rect x="1060" y="460" width="140" height="340"/>
        <rect x="1220" y="500" width="80" height="300"/>
        <rect x="1320" y="440" width="120" height="360"/>
        <rect x="1460" y="480" width="100" height="320"/>
        <rect x="1580" y="440" width="140" height="360"/>
        <rect x="1740" y="480" width="100" height="320"/>
    </g>

    <!-- Windows -->
    <g fill="rgba(118,184,42,0.5)">
        <rect x="115" y="540" width="10" height="15"/>
        <rect x="145" y="540" width="10" height="15"/>
        <rect x="230" y="480" width="12" height="18"/>
        <rect x="270" y="480" width="12" height="18"/>
        <rect x="440" y="450" width="14" height="20"/>
        <rect x="490" y="450" width="14" height="20"/>
        <rect x="740" y="480" width="10" height="15"/>
        <rect x="1080" y="490" width="14" height="20"/>
        <rect x="1130" y="490" width="14" height="20"/>
        <rect x="1600" y="480" width="14" height="20"/>
        <rect x="1650" y="480" width="14" height="20"/>
    </g>

    <!-- Golden accent -->
    <circle cx="1650" cy="150" r="80" fill="rgba(43,90,140,0.3)"/>
    <circle cx="1650" cy="150" r="50" fill="rgba(118,184,42,0.35)"/>
</svg>
    `.trim())}`;
}

// Factory / About image
function generateAboutSVG() {
    const uid = Math.random().toString(36).substring(2, 9);
    return `data:image/svg+xml;utf8,${encodeURIComponent(`
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600">
    <defs>
        <linearGradient id="sky-${uid}" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#76B82A"/>
            <stop offset="60%" stop-color="#ffd580"/>
            <stop offset="100%" stop-color="#fff5e6"/>
        </linearGradient>
        <linearGradient id="ground-${uid}" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#8b7355"/>
            <stop offset="100%" stop-color="#6b5643"/>
        </linearGradient>
    </defs>

    <!-- Sky -->
    <rect width="800" height="450" fill="url(#sky-${uid})"/>
    <!-- Ground -->
    <rect x="0" y="450" width="800" height="150" fill="url(#ground-${uid})"/>

    <!-- Sun -->
    <circle cx="620" cy="140" r="60" fill="rgba(255,255,255,0.5)"/>
    <circle cx="620" cy="140" r="40" fill="white"/>

    <!-- Factory main building -->
    <rect x="150" y="280" width="500" height="220" fill="#76B82A"/>
    <rect x="150" y="280" width="500" height="30" fill="#1a2a4a"/>

    <!-- Factory roof triangles -->
    <path d="M 150 280 L 250 240 L 250 280 Z" fill="#2B5A8C"/>
    <path d="M 250 280 L 350 240 L 350 280 Z" fill="#2B5A8C"/>
    <path d="M 350 280 L 450 240 L 450 280 Z" fill="#2B5A8C"/>
    <path d="M 450 280 L 550 240 L 550 280 Z" fill="#2B5A8C"/>
    <path d="M 550 280 L 650 240 L 650 280 Z" fill="#2B5A8C"/>

    <!-- Chimney -->
    <rect x="580" y="180" width="45" height="120" fill="#c0392b"/>
    <rect x="575" y="175" width="55" height="15" fill="#8b0000"/>
    <!-- Smoke -->
    <ellipse cx="600" cy="155" rx="30" ry="15" fill="rgba(255,255,255,0.85)"/>
    <ellipse cx="620" cy="130" rx="35" ry="18" fill="rgba(255,255,255,0.75)"/>
    <ellipse cx="640" cy="105" rx="40" ry="20" fill="rgba(255,255,255,0.6)"/>

    <!-- Factory windows -->
    <g fill="#2B5A8C" opacity="0.85">
        <rect x="180" y="350" width="35" height="45"/>
        <rect x="240" y="350" width="35" height="45"/>
        <rect x="300" y="350" width="35" height="45"/>
        <rect x="360" y="350" width="35" height="45"/>
        <rect x="420" y="350" width="35" height="45"/>
        <rect x="480" y="350" width="35" height="45"/>
        <rect x="540" y="350" width="35" height="45"/>
    </g>

    <!-- Main entrance -->
    <rect x="370" y="420" width="60" height="80" fill="#1a2a4a"/>
    <rect x="378" y="428" width="44" height="64" fill="#2B5A8C"/>

    <!-- SMARTBAT sign -->
    <rect x="240" y="310" width="320" height="30" fill="white"/>
    <text x="400" y="332" font-family="Arial Black, sans-serif" font-size="20" font-weight="900" fill="#76B82A" text-anchor="middle" letter-spacing="3">SMARTBAT</text>

    <!-- Truck -->
    <rect x="80" y="465" width="80" height="35" fill="#2B5A8C"/>
    <rect x="50" y="470" width="30" height="30" fill="#e74c3c"/>
    <circle cx="70" cy="500" r="8" fill="#333"/>
    <circle cx="100" cy="500" r="8" fill="#333"/>
    <circle cx="140" cy="500" r="8" fill="#333"/>

    <!-- Trees -->
    <g>
        <circle cx="50" cy="440" r="30" fill="#27ae60"/>
        <rect x="47" y="440" width="6" height="30" fill="#6b5643"/>
        <circle cx="720" cy="440" r="35" fill="#27ae60"/>
        <rect x="717" y="440" width="6" height="35" fill="#6b5643"/>
        <circle cx="770" cy="450" r="25" fill="#229954"/>
        <rect x="767" y="450" width="6" height="25" fill="#6b5643"/>
    </g>
</svg>
    `.trim())}`;
}
