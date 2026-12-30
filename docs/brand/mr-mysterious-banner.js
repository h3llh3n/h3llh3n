// node docs/brand/mr-mysterious-banner.js <글꼴.woff2> <확인용 폴더>   Mr. Mysterious 배너 2560x1440 (글꼴: Abril Fatface, SIL OFL)
const {chromium}=require('playwright'),fs=require('fs');
const [,,font,chk]=process.argv,B=__dirname+'/',b64=f=>fs.readFileSync(f).toString('base64');
const man=fs.readFileSync(B+'mr-mysterious.js','utf8').split('const man=`')[1].split('`;')[0]; // 로고와 같은 인물
let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
const stars=Array.from({length:150},()=>{const x=rnd()*2560,y=rnd()*860,r=1.2+rnd()*2.6,o=.25+rnd()*.6;return (x>990&&x<2050&&y>520)||Math.hypot(x-776,y-690)<350?"":`<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${r.toFixed(1)}" opacity="${o.toFixed(2)}"/>`}).join('');
// 돛단배: 두 돛대, 사람 없음
const ship=`<g transform="translate(232 936)"><path d="M-190 -62L-150 0H140L196 -74L120 -50H-150Z" fill="#05080d"/><path d="M190 -74L262 -112" stroke="#05080d" stroke-width="8"/>
<path d="M-70 -50V-392M70 -50V-410" stroke="#05080d" stroke-width="11"/><path d="M70 -400L256 -110M-70 -385L70 -250M-70 -385L-178 -60" stroke="#05080d" stroke-width="3"/>
<g fill="#0d1a24" stroke="#2d4a57" stroke-width="3"><path d="M10 -385H130Q146 -345 134 -305H6Q-6 -345 10 -385Z"/><path d="M0 -295H140Q160 -245 146 -195H-6Q-20 -245 0 -295Z"/><path d="M-10 -185H150Q170 -130 154 -80H-16Q-30 -130 -10 -185Z"/><path d="M-78 -360L-78 -80L-196 -100L-150 -250Z"/><path d="M160 -260L244 -112L172 -100Z"/></g>
<circle cx="-120" cy="-30" r="34" fill="url(#g)"/><circle cx="-120" cy="-30" r="8" fill="#ffcf6b"/></g>`;
// 눈 덮인 산과 불 켜진 천막
const peak=`<g transform="translate(0 -32)"><path d="M1960 960L2130 730L2200 800L2360 560L2470 700L2520 650L2640 800V1000H1960Z" fill="#0a151e"/><path d="M2360 560L2290 665L2330 650L2355 690L2392 648L2434 654Z" fill="#8fb0b2" opacity=".75"/><path d="M2130 730L2085 791L2118 782L2140 802L2162 762Z" fill="#8fb0b2" opacity=".6"/><path d="M2520 650L2490 680L2520 690L2545 680Z" fill="#8fb0b2" opacity=".6"/>
<circle cx="2290" cy="905" r="110" fill="url(#g)" opacity=".8"/><path d="M2215 945L2290 860L2365 945Z" fill="#ffcf6b"/><path d="M2290 860L2365 945H2310Z" fill="#c98b32"/><path d="M2278 945L2290 885L2302 945Z" fill="#0a0e16"/></g>`;
const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 2560 1440"><defs>
<radialGradient id="g"><stop offset="0" stop-color="#ffb53a" stop-opacity=".8"/><stop offset="1" stop-color="#ffb53a" stop-opacity="0"/></radialGradient>
<radialGradient id="b" gradientUnits="userSpaceOnUse" cx="776" cy="690" r="1750"><stop offset="0" stop-color="#4f7f86"/><stop offset=".3" stop-color="#1f4350"/><stop offset=".75" stop-color="#0a1620"/><stop offset="1" stop-color="#060c13"/></radialGradient>
<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17343f"/><stop offset="1" stop-color="#050a10"/></linearGradient>
<filter id="f" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="26"/></filter></defs>
<rect width="2560" height="1440" fill="url(#b)"/><g fill="#e8f0dc">${stars}</g>
<circle cx="776" cy="690" r="470" fill="#cfe0cf" opacity=".10"/><circle cx="776" cy="690" r="350" fill="#cfe0cf" opacity=".15"/><circle cx="776" cy="690" r="255" fill="#dfe9cf" opacity=".22"/>
<g fill="#a9c6c4" filter="url(#f)" opacity=".2"><ellipse cx="420" cy="250" rx="520" ry="46"/><ellipse cx="1750" cy="330" rx="640" ry="40"/><ellipse cx="2250" cy="150" rx="420" ry="36"/></g>
${peak}<rect y="940" width="2560" height="500" fill="url(#s)"/>${ship}
<g transform="translate(520 476) scale(.5)">${man}</g>
<path d="M0 962Q640 925 1280 962T2560 948V1440H0Z" fill="url(#s)"/>
<g fill="none" stroke="#dfe9cf" stroke-linecap="round">${Array.from({length:17},(_,i)=>{const w=250-i*9+rnd()*70,x=776+(rnd()-.5)*70;return `<path d="M${(x-w/2).toFixed(0)} ${1000+i*25}h${w.toFixed(0)}" stroke-width="${7-i*.2}" opacity="${(.42-i*.02).toFixed(2)}"/>`}).join('')}</g>
<g fill="#a9c6c4" filter="url(#f)" opacity=".26"><ellipse cx="300" cy="968" rx="470" ry="26"/><ellipse cx="1250" cy="985" rx="640" ry="24"/><ellipse cx="2250" cy="965" rx="480" ry="28"/><ellipse cx="1500" cy="1220" rx="900" ry="40"/></g>
<g font-family="AF" text-anchor="middle"><text x="1518" y="632" font-size="92" fill="#ffcf6b">Mr.</text><path d="M1080 602H1410M1626 602H1956" stroke="#c2272d" stroke-width="7"/>
<text x="1518" y="790" font-size="170" fill="#f3e6c8" textLength="960" lengthAdjust="spacingAndGlyphs">Mysterious</text>
<text x="1518" y="884" font-size="50" fill="#cfe0d6" textLength="930" lengthAdjust="spacing">Real cases. Strange clues. No easy answers.</text></g></svg>`;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:2560,height:1440}}),out=B+'mr-mysterious-banner.png';
await p.setContent(`<style>@font-face{font-family:AF;src:url(data:font/woff2;base64,${b64(font)})}*{margin:0}svg{display:block}</style>${svg}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:out});
if(chk){const u='data:image/png;base64,'+b64(out),crop=(w,h,W)=>`<div style="width:${W}px;height:${h*W/w}px;background:url(${u}) center/${2560*W/w}px;margin-bottom:24px"></div>`;
await p.setViewportSize({width:1500,height:1420});await p.setContent(`<style>body{margin:20px;background:#fff}</style>${crop(2560,1440,1100)}${crop(2560,423,1460)}<div style="display:flex;gap:30px">${crop(1546,423,1000)}${crop(1546,423,390)}</div>`);await p.screenshot({path:chk+'/banner-check.png'})}
await br.close()})()
