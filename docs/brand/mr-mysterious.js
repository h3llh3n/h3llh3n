// node docs/brand/mr-mysterious.js <글꼴.woff2> <확인용 폴더>   Mr. Mysterious 로고 (글꼴: Abril Fatface, SIL OFL)
const {chromium}=require('playwright'),fs=require('fs');
const [,,font,chk]=process.argv,B=__dirname+'/';
const face=`@font-face{font-family:AF;src:url(data:font/woff2;base64,${fs.readFileSync(font).toString('base64')})}`;
const man=`
<g>
 <path d="M120 1024C130 850 250 770 400 742L624 742C774 770 894 850 904 1024Z" fill="#07090f"/>
 <path d="M372 700L512 860L300 960L262 772Z" fill="#141a2a"/><path d="M652 700L512 860L724 960L762 772Z" fill="#141a2a"/>
 <path d="M372 700L512 860L300 960" fill="none" stroke="#2b3550" stroke-width="7"/><path d="M652 700L512 860L724 960" fill="none" stroke="#2b3550" stroke-width="7"/>
 <path d="M436 800L512 842L588 800V894L512 852L436 894Z" fill="#c2272d"/><circle cx="512" cy="847" r="19" fill="#8f161c"/>
 <path d="M330 455H694V560C694 690 610 778 512 778C414 778 330 690 330 560Z" fill="#26365f"/>
 <path d="M512 455H694V560C694 690 610 778 512 778Z" fill="#1c294b"/><path d="M330 455H694V500Q512 530 330 500Z" fill="#111a33"/>
 <path d="M334 118C400 92 624 92 690 118L668 404H356Z" fill="#0b0e17"/>
 <path d="M334 118C400 92 624 92 690 118" fill="none" stroke="#3a4668" stroke-width="7"/>
 <path d="M350 322C430 350 594 350 674 322L664 440H360Z" fill="#c2272d"/>
 <path d="M190 392C300 452 724 452 834 392C846 440 730 492 512 492C294 492 178 440 190 392Z" fill="#0b0e17"/>
 <path d="M190 392C300 452 724 452 834 392" fill="none" stroke="#3a4668" stroke-width="7"/>
</g>
<path d="M392 556Q428 532 464 556Q428 574 392 556Z" fill="#ffd98a"/>
<circle cx="606" cy="566" r="110" fill="url(#g)"/>
<circle cx="606" cy="566" r="62" fill="#ffcf6b" stroke="#fff0c4" stroke-width="11"/>
<path d="M606 530a21 21 0 0 1 11 39l9 35h-40l9-35a21 21 0 0 1 11-39Z" fill="#0b0e17"/>
<path d="M664 592C704 650 690 720 716 776" fill="none" stroke="#fff0c4" stroke-width="6" stroke-dasharray="3 11" stroke-linecap="round"/>
<path d="M512 664C486 634 436 640 410 672C392 694 362 690 354 664C344 712 384 738 428 726C468 716 494 700 512 684C530 700 556 716 596 726C640 738 680 712 670 664C662 690 632 694 614 672C588 640 538 634 512 664Z" fill="#f3e6c8"/>`;
const defs=`<defs><radialGradient id="g"><stop offset=".45" stop-color="#ffb53a" stop-opacity=".75"/><stop offset="1" stop-color="#ffb53a" stop-opacity="0"/></radialGradient>
<radialGradient id="b" cx=".5" cy=".45" r=".62"><stop offset="0" stop-color="#4f7f86"/><stop offset=".55" stop-color="#1f4350"/><stop offset="1" stop-color="#0a1620"/></radialGradient></defs>`;
const moon=`<circle cx="512" cy="430" r="372" fill="#cfe0cf" opacity=".16"/><circle cx="512" cy="430" r="310" fill="#dfe9cf" opacity=".2"/>`;
const fog=`<g fill="#a9c6c4"><path d="M0 900Q200 850 430 900T1024 880V1024H0Z" opacity=".16"/><path d="M0 960Q260 910 560 960T1024 940V1024H0Z" opacity=".2"/></g>`;
const icon=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">${defs}<rect width="1024" height="1024" fill="url(#b)"/>${moon}<g transform="translate(10 30) scale(.98)">${man}</g>${fog}</svg>`;
const named=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">${defs}<rect width="1024" height="1024" fill="url(#b)"/><g transform="translate(0 -60)">${moon}</g><g transform="translate(133 40) scale(.74)">${man}</g>
<path d="M0 690H1024V1024H0Z" fill="#070a11"/><path d="M0 690H1024" stroke="#c2272d" stroke-width="10"/>
<text x="512" y="775" font-family="AF" font-size="74" fill="#ffcf6b" text-anchor="middle">Mr.</text><text x="512" y="880" font-family="AF" font-size="112" fill="#f3e6c8" text-anchor="middle" textLength="600" lengthAdjust="spacingAndGlyphs">Mysterious</text></svg>`;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1024,height:1024}});
for(const [n,s] of [['mr-mysterious-logo',icon],['mr-mysterious-logo-name',named]]){
 await p.setContent(`<style>${face}body{margin:0}svg{display:block;width:1024px;height:1024px}</style>${s}`);await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:B+n+'.png'});if(n.endsWith('logo'))fs.writeFileSync(B+n+'.svg',s)}
if(chk){const u=n=>'data:image/png;base64,'+fs.readFileSync(B+n+'.png').toString('base64');
 await p.setViewportSize({width:1240,height:960});
 await p.setContent(`<body style="margin:20px;background:#fff">`+['mr-mysterious-logo','mr-mysterious-logo-name'].map(n=>[560,0].map(x=>x?`<img src="${u(n)}" style="width:440px;border-radius:50%;margin:8px">`:[98,48,28].map(z=>`<img src="${u(n)}" style="width:${z}px;border-radius:50%;margin:6px">`).join('')).join('')).join('')+'</body>');
 await p.screenshot({path:chk+'/logo-check.png'})}
await br.close()})()
