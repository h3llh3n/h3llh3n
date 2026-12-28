const {chromium}=require('playwright'),fs=require('fs');(async()=>{
const S=process.argv[2],b64=f=>fs.readFileSync(f).toString('base64');
const logo=fs.readFileSync('docs/brand/so-easy-logo.svg','utf8');
// 로고 속 부엉이, 전구, 원자를 그대로 쓴다 (띠와 테두리는 빼고)
const a=logo.indexOf('<g transform="translate(97 22) scale(.81)">\n<g>'), e=logo.indexOf('<!-- name band -->');
let owl=logo.slice(a,e).replace('<g transform="translate(97 22) scale(.81)">','').replace(/<\/g>\s*<\/g>\s*$/,'');
const N='#12324A',Y='#FFC72E',O='#F2711C',C='#FFF3D1',T='#8BE6D6';
const I={
 coin:`<circle r="62" fill="${Y}"/><circle r="42" fill="none" stroke-width="8" stroke="#F28A1E"/><path d="M-22 -16L-11 18L0 -10L11 18L22 -16M-28 0H28" fill="none" stroke-width="9"/>`,
 beaker:`<path d="M-24 -66H24M-16 -66V-18L-56 50Q-62 66 -44 66H44Q62 66 56 50L16 -18V-66" fill="#fff"/><path d="M-36 18H36L54 50Q58 62 44 62H-44Q-58 62 -54 50Z" fill="${O}" stroke="none"/><circle cx="-12" cy="40" r="8" fill="${C}" stroke="none"/><circle cx="16" cy="30" r="6" fill="${C}" stroke="none"/><path d="M-16 -18L-56 50Q-62 66 -44 66H44Q62 66 56 50L16 -18" fill="none"/>`,
 think:`<path d="M-70 -10Q-74 -52 -32 -52Q-8 -78 24 -58Q70 -62 68 -16Q78 28 30 28H-30Q-68 30 -70 -10Z" fill="#fff"/><circle cx="-36" cy="50" r="13" fill="#fff"/><circle cx="-58" cy="74" r="8" fill="#fff"/><path d="M-16 -26Q-14 -44 4 -43Q22 -41 20 -25Q18 -14 2 -8V-2" fill="none" stroke="${O}" stroke-width="11"/><circle cx="2" cy="13" r="7" fill="${O}" stroke="none"/>`,
 book:`<path d="M0 -36Q-34 -60 -80 -48V42Q-34 30 0 54Q34 30 80 42V-48Q34 -60 0 -36Z" fill="${C}"/><path d="M0 -36V54" fill="none"/><path d="M-58 -20Q-38 -22 -20 -14M-58 4Q-38 2 -20 10M58 -20Q38 -22 20 -14M58 4Q38 2 20 10" fill="none" stroke="#F28A1E" stroke-width="8"/>`,
 math:`<rect x="-60" y="-60" width="120" height="120" rx="24" fill="${T}"/><path d="M0 -60V60M-60 0H60" stroke-width="7"/><path d="M-30 -44V-16M-44 -30H-16M16 -30H44M-40 20L-20 40M-20 20L-40 40M16 24H44M16 37H44" fill="none" stroke-width="9"/>`,
 chip:`<path d="M-30 -72V72M0 -72V72M30 -72V72M-72 -30H72M-72 0H72M-72 30H72" stroke-width="10"/><rect x="-50" y="-50" width="100" height="100" rx="16" fill="${O}"/><circle cx="-17" cy="-6" r="8" fill="${C}" stroke="none"/><circle cx="17" cy="-6" r="8" fill="${C}" stroke="none"/><path d="M-16 16Q0 30 16 16" fill="none" stroke="${C}" stroke-width="8"/>`,
 gear:`<path d="${Array.from({length:32},(_,i)=>{const k=i%4,r=k==0||k==3?48:68,t=(i-.5)*Math.PI/16;return (i?'L':'M')+(r*Math.cos(t)).toFixed(1)+' '+(r*Math.sin(t)).toFixed(1)}).join('')}Z" fill="${Y}"/><circle r="21" fill="#12B5B0"/>`,
 rocket:`<g transform="rotate(35)"><path d="M-16 56Q0 104 16 56Z" fill="${Y}"/><path d="M-30 20L-56 58L-24 50ZM30 20L56 58L24 50Z" fill="${O}"/><path d="M0 -86Q52 -30 24 56H-24Q-52 -30 0 -86Z" fill="#fff"/><circle cy="-16" r="16" fill="${T}"/></g>`,
 planet:`<circle r="46" fill="${O}"/><path d="M-40 -18Q0 -4 44 -10" fill="none" stroke="#F9A35B" stroke-width="9"/><path d="M-42 14C-110 48 -60 54 6 26S112 -34 44 -18" fill="none" stroke="${C}" stroke-width="13"/>`,
 hangul:`<rect x="-56" y="-56" width="112" height="112" rx="26" fill="#fff"/><text y="33" text-anchor="middle" font-family="Jua" font-size="92" fill="${O}" stroke="none">ㄱ</text>`,
};
const ic=(n,x,y,s=1,r=0)=>`<g transform="translate(${x} ${y}) scale(${s}) rotate(${r})" stroke="${N}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round">${I[n]}</g>`;
const star=(x,y,s,c=C)=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 -20Q3 -3 20 0Q3 3 0 20Q-3 3 -20 0Q-3 -3 0 -20Z" fill="${c}"/>`;
const subj=['경제','과학','철학','국어','수학','AI','공학'],col=[Y,'#fff',T,C,Y,'#fff',T];
const chips=subj.map((s,i)=>{const w=124,x=1052+i*138;return `<g transform="translate(${x} 836)"><rect width="${w}" height="70" rx="35" fill="${col[i]}" stroke="${N}" stroke-width="7"/><text x="${w/2}" y="50" text-anchor="middle" font-family="Jua" font-size="46" fill="${N}">${s}</text></g>`}).join('');
const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 2560 1440">
<rect width="2560" height="1440" fill="#12B5B0"/>
<circle cx="782" cy="610" r="800" fill="#1DBDB7"/><circle cx="782" cy="610" r="520" fill="#2CC6BE"/><circle cx="782" cy="610" r="290" fill="#5AD6CB"/>
${[[90,560,1.1],[455,470,1],[340,900,.8],[1010,470,.9],[2140,560,1],[2490,860,1.1],[2300,520,.8],[1500,440,1.2],[1200,200,1.3],[620,150,1.4],[1900,130,1.2],[2440,330,1.2],[180,330,1]].map(p=>star(...p)).join('')}
${ic('rocket',210,700,1.05)}${ic('beaker',400,640,.85,-8)}${ic('coin',105,850,.8,-10)}${ic('hangul',415,850,.7,8)}
${ic('planet',2190,650,.95)}${ic('gear',2370,800,1,10)}${ic('chip',2470,610,.75,8)}${ic('think',2185,850,.72)}
${ic('book',330,250,1.4,-8)}${ic('gear',800,230,1.1)}${ic('math',1330,240,1.25,-8)}${ic('planet',1760,270,1.4)}${ic('coin',2190,250,1.4,12)}
<path d="M0 1010Q640 890 1280 985T2560 960V1440H0Z" fill="#0B7F86"/>
<g transform="translate(520 492) scale(.505)">${owl}</g>
<path d="M-40 1066Q700 930 1380 1040T2600 1020V1500H-40Z" fill="${O}" stroke="${N}" stroke-width="12"/>
<path d="M0 1190Q700 1080 1380 1180T2560 1160V1440H0Z" fill="${Y}"/>
${ic('beaker',420,1230,1.2,-6)}${ic('math',900,1270,1.1,8)}${ic('book',1400,1290,1.4)}${ic('hangul',1840,1270,1.1,-8)}${ic('chip',2240,1250,1.2,8)}
<g font-family="Baloo" font-weight="800" font-size="192" text-anchor="middle" stroke-linejoin="round"><text x="1522" y="668" stroke="${N}" stroke-width="40" fill="${N}" dy="8" textLength="915" lengthAdjust="spacingAndGlyphs">It’s So Easy</text><text x="1522" y="668" fill="#fff" textLength="915" lengthAdjust="spacingAndGlyphs">It’s So Easy</text></g>
<text x="1528" y="806" text-anchor="middle" font-family="Jua" font-size="62" fill="${N}">어려운 공부도, 알고 보면 참 쉬워요!</text>
${chips}</svg>`;
const css=`<style>@font-face{font-family:Baloo;font-weight:800;src:url(data:font/woff2;base64,${b64(S+'/font/package/files/baloo-2-latin-800-normal.woff2')})}@font-face{font-family:Jua;src:url(data:font/ttf;base64,${b64('edu/assets/Jua.ttf')})}*{margin:0}svg{display:block}</style>`;
const br=await chromium.launch(),p=await br.newPage({viewport:{width:2560,height:1440}});
await p.setContent(css+svg);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:'docs/brand/so-easy-banner.png'});
const u='data:image/png;base64,'+b64('docs/brand/so-easy-banner.png');
const crop=(w,h,W)=>{const k=W/w;return `<div style="width:${W}px;height:${h*k}px;background:url(${u}) center/${2560*k}px;margin-bottom:24px"></div>`};
await p.setViewportSize({width:1500,height:1420});
await p.setContent(`<style>body{margin:20px;background:#fff}</style>${crop(2560,1440,900)}${crop(2560,423,1460)}<div style="display:flex;gap:30px">${crop(1546,423,1000)}${crop(1546,423,390)}</div>`);
await p.screenshot({path:S+'/banner-check.png'});await br.close()})()
