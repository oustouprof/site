/* Moteur des vidéos n1 à n17 : la voix court du début à la fin et tout s'anime sur ses mots (voix-n.js, écrit par son/voix_eleven.py).
   La page pose window.N = {nom, couv, scenes:[{l: phrase où elle commence (ou t: secondes), dt, fond, encre, y: hauteur des sous-titres, taille: leur taille maximale, entree, html, f(t,u,el,D)}], fin:{titre,img,prix,nom}, chocs:[secondes], titreCouv: titre de la couverture à la place du sous-titre, coupe:O=>instant où la page de fin arrive (avant la phrase « … atelier petite truffe » par défaut)}
   Outils dans window.O : T(l) début d'une phrase, W(l,'mot') instant d'un mot, vivant(), chien(), chat(), eclat(), monte(), vapeur(), dodo()…
   Rendu : node ../../outils/rendu.cjs video n1-bandana.html muet.mp4 ; seek(-1) = couverture */
(()=>{
const N=window.N, V0=window.VN[N.nom], L=V0.l; window.DUREE=V0.duree;
const lim=x=>Math.min(1,Math.max(0,x)),p=(t,a,d)=>lim((t-a)/d),sort=x=>1-Math.pow(1-x,4),io=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2;
const res=(x,k=1.6)=>x<=0?0:x>=1?1:1+(k+1)*Math.pow(x-1,3)+k*Math.pow(x-1,2);
const cloche=(t,c,d)=>{const x=Math.abs(t-c)/d;return x<1?Math.cos(x*Math.PI/2)**2:0}, ressort=(u,f=11,a=4.5)=>u<0?0:Math.exp(-a*u)*Math.sin(f*u), rebond=(u,a=5,f=9)=>u<0?0:Math.exp(-a*u)*Math.abs(Math.cos(f*u));
const al=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const T=l=>L[l].t, W=(l,m,n=0)=>{const r=L[l].m.filter(x=>x[0].toLowerCase().startsWith(m.toLowerCase()))[n];if(!r)throw new Error('mot absent : '+l+' '+m);return r[1]};
const ROSE='#E8A0B4',NUIT='#1B2A4A',FONCE='#C2496F';
const FORME={coeur:'<path d="M50 88C8 58 4 34 18 20c12-11 26-6 32 8 6-14 20-19 32-8 14 14 10 38-32 68z"/>',patte:'<ellipse cx="50" cy="66" rx="25" ry="21"/><ellipse cx="17" cy="44" rx="10" ry="14" transform="rotate(-20 17 44)"/><ellipse cx="38" cy="24" rx="10.5" ry="15"/><ellipse cx="63" cy="24" rx="10.5" ry="15"/><ellipse cx="84" cy="44" rx="10" ry="14" transform="rotate(20 84 44)"/>',
 etoile:'<path d="M50 6l13 29 32 3-24 21 7 32-28-17-28 17 7-32L5 38l32-3z"/>',raie:'<rect x="4" y="38" width="92" height="24" rx="12"/>',trait:'<rect x="0" y="44" width="100" height="12" rx="6"/>'};
const forme=(f,c)=>`<svg viewBox="0 0 100 100" style="width:100%;display:block" fill="${c}">${FORME[f]}</svg>`;
/* particules : créées une fois, placées par une formule, donc identiques à chaque rendu */
const parts=(el,fs,n,cs=[ROSE,FONCE,NUIT],z=60)=>[...Array(n)].map((_,i)=>{const e=document.createElement('div');e.style.cssText=`position:absolute;left:0;top:0;width:100px;z-index:${z};visibility:hidden`;e.innerHTML=forme(fs[i%fs.length],cs[i%cs.length]);el.appendChild(e);return e});
const eclat=(P,u,x,y,f=1,d=1.1,g=1500)=>P.forEach((e,i)=>{const v=u>=0&&u<d;e.style.visibility=v?'visible':'hidden';if(!v)return;const a=al(i)*6.283,s=(1050+1150*al(i+50))*f,k=(1-Math.exp(-3.4*u))/3.4+.09;
  e.style.transform=`translate(${x-50+Math.cos(a)*s*k}px,${y-50+(Math.sin(a)*s-260*f)*k+g*u*u*.42}px) rotate(${(al(i+9)-.5)*700*u}deg) scale(${(.45+.65*al(i+20))*lim(u/.07)*(1-p(u,d-.35,.35))})`});
const monte=(P,t,a,b,x0=60,x1=1020,y0=1950,h=1500)=>P.forEach((e,i)=>{const d=2.2+al(i)*1.3,u=((t-a)/d+al(i+3))%1,k=t>a&&t<b&&(t-a)/d+al(i+3)>1-.55?1:0;e.style.visibility=k?'visible':'hidden';if(!k)return;
  e.style.transform=`translate(${x0+(x1-x0)*al(i+7)-50+Math.sin(u*7+i)*38}px,${y0-h*u}px) rotate(${Math.sin(u*6+i)*20}deg) scale(${(.45+.6*al(i+11))*Math.sin(Math.PI*Math.min(1,u*1.15))**.6})`});
const vapeur=(el,n=7)=>{const V=[...Array(n)].map(()=>{const e=document.createElement('div');e.style.cssText='position:absolute;left:0;top:0;width:120px;height:210px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.95),rgba(255,255,255,0));z-index:4';el.appendChild(e);return e});
  return (t,x,y,w,h=430,f=.8)=>V.forEach((e,i)=>{const u=(t*.42+i/n)%1;e.style.transform=`translate(${x-60+(al(i)-.5)*w+Math.sin(u*6+i*2)*30}px,${y-190-h*u}px) scale(${.6+u*1.1},${.7+u*.9}) rotate(${Math.sin(u*5+i)*16}deg)`;e.style.opacity=f*Math.sin(Math.PI*u)})};
const dodo=(el,n=3,c='#fff')=>{const Z=[...Array(n)].map((_,i)=>{const e=document.createElement('b');e.textContent=i?'z':'Z';e.style.cssText=`position:absolute;left:0;top:0;font:700 240px/1 Caveat;color:${c};text-shadow:0 4px 20px rgba(20,14,6,.4);z-index:6`;el.appendChild(e);return e});
  return (t,x,y,k0=1,o=1)=>Z.forEach((e,i)=>{const k=(t*.5+i/n)%1;e.style.transform=`translate(${x+k*190*k0+Math.sin(k*9)*22*k0}px,${y-k*330*k0}px) scale(${(.4+k*.8)*k0}) rotate(${-10+k*22}deg)`;e.style.opacity=o*Math.sin(Math.PI*k)})};
/* animaux vivants */
const toiles=[];const vivant=(cv,nom)=>{const o={cv,nom,v:null};toiles.push(o);return x=>o.v&&o.v.dessine(x)};
const clins=(t,L)=>Math.max(0,...L.map(c=>cloche(t,c,.11)));
const chien=(d,t,o={})=>d({souffle:Math.sin(t*2.7),langue:.35+.65*Math.sin(t*15)*Math.max(0,Math.sin(t*1.3+.6)),...o,tete:(o.tete||0)+.022*Math.sin(t*1.9),oreilles:.075*Math.tanh(((o.oreilles||0)+.03*Math.sin(t*1.9-.6))/.075)});
const chat=(d,t,o={})=>d({souffle:Math.sin(t*2.1),oreilles:.0+.20*(cloche(t%3.1,.55,.10)+.8*cloche(t%3.1,.80,.09)),...o});
/* un produit qui se pose dans la photo (vide + objet découpé), avec le choc à l'instant c */
const pose=(e,t,c)=>{const k=p(t,c-.24,.24),v=k>0;e.style.visibility=v?'visible':'hidden';const r=ressort(t-c,20,8);e.style.transform=`scale(${1+2.2*Math.pow(1-k,2)-.05*r}) rotate(${(1-k)*-16+1.6*r}deg)`;e.style.opacity=lim(k*3)};
/* téléphone avec l'aperçu, puis le doigt appuie sur le bouton à l'instant c */
const lien=(i,d)=>i.includes('/')?i:d+i+'.jpg';
const apercu=img=>`<div class="tel"><div class="ec"><p>Ton aperçu</p><img src="${lien(img,'../../../designs/maquettes-printful/v4/sources/')}"><div class="bt"></div></div></div>`;
const valide=(d,t,u,c)=>{const b=d.querySelector('.bt'),k=t>=c;b.textContent=k?'Validé ✓':'Oui, j’adore !';b.style.background=k?ROSE:NUIT;b.style.color=k?NUIT:'#fff';b.style.transform=`scale(${1-.14*cloche(t,c,.13)+.05*ressort(t-c,14,5)})`;const r=res(p(u,.02,.5),1.1);d.querySelector('.tel').style.transform=`translateY(${(1-r)*900}px) rotate(${(1-r)*10+Math.sin(u*2.2)*1.3}deg) scale(${1+.03*ressort(t-c,14,5)})`;d.querySelector('.ec>img').style.clipPath=`inset(0 0 ${100-100*io(p(u,.25,.6))}% 0)`};
/* le colis : le produit tombe dedans, il se ferme, le tampon tombe à l'instant c */
const colis=(img,prix)=>`<div class="pdt" style="position:absolute;left:365px;top:0;width:350px;padding:12px;background:#fff;border-radius:22px;box-shadow:0 20px 40px rgba(0,0,0,.3)"><img src="${lien(img,'n-photos/')}" style="display:block;width:326px;height:326px;object-fit:cover;border-radius:12px"></div>
<div class="colis"><svg viewBox="0 0 650 560" style="position:absolute;inset:0;overflow:visible"><g class="r0"><path d="M30 120L620 120 580 60 70 60z" fill="#C9768D"/></g></svg></div><div class="colis dv"><svg viewBox="0 0 650 560" style="position:absolute;inset:0;overflow:visible">
<path class="vg" d="M30 120L-60 20 -10 0 70 110z" fill="#F3BCCB"/><path class="vd" d="M620 120L710 20 660 0 580 110z" fill="#F3BCCB"/>
<rect x="30" y="112" width="590" height="430" rx="14" fill="#E8A0B4"/><rect class="cv" x="18" y="92" width="614" height="74" rx="14" fill="#F3BCCB"/><rect x="288" y="92" width="74" height="450" fill="#fff" opacity=".55"/>
<rect x="70" y="330" width="250" height="160" rx="16" fill="#fff"/><g transform="translate(92 352) scale(.5)" fill="#1B2A4A">${FORME.patte}</g><path d="M160 372h130M160 402h100M92 440h200" stroke="#1B2A4A" stroke-width="12" stroke-linecap="round" opacity=".25"/></svg>
<div class="tp" style="position:absolute;left:250px;top:226px;padding:20px 30px 24px;border:9px solid #1B2A4A;border-radius:22px;background:#fff;font:700 58px/1.08 Inter;color:#1B2A4A;text-align:center">Livraison<br>incluse${prix?'<small style="display:block;font:700 25px/1.2 Inter;padding-top:8px">en France métropolitaine</small>':''}</div></div>${prix?`<div class="tarif"><span>${prix[0]}</span><b>${prix[1]}</b></div>`:''}`;
const colisF=(d,t,u,c)=>{const ta=d.querySelector('.tarif');if(ta){const k=res(p(u,.3,.4),1.7);ta.style.transform=`translateY(${(1-k)*500}px) rotate(${-2+(1-k)*8+1.2*Math.sin(t*3)}deg) scale(${1+.06*ressort(t-c,16,5)})`}const q=x=>d.querySelector(x),k=p(u,.12,.42),y=640+k*k*330;const f=io(p(u,.52,.2));q('.pdt').style.transform=`translateY(${y-(1-Math.min(1,u/.12))*500}px) rotate(${(1-k)*-9}deg)`;q('.pdt').style.visibility=f>=1?'hidden':'visible';
  q('.vg').style.opacity=q('.vd').style.opacity=1-f;q('.cv').style.opacity=f;const e=res(p(u,0,.4),1.3);const h=.05*ressort(u-.72,18,6)+.04*ressort(t-c,18,6);[...d.querySelectorAll('.colis')].forEach(x=>{x.style.transformOrigin='50% 100%';x.style.transform=`translateY(${(1-e)*900}px) scale(${1+h},${1-h})`});
  const s=p(t,c-.16,.16);q('.tp').style.visibility=s>0?'visible':'hidden';q('.tp').style.transform=`scale(${1+1.8*(1-s)**2}) rotate(-8deg)`};
/* champ où le prénom se tape entre a et b */
const tape=(e,t,mot,a,b)=>{const n=Math.floor(p(t,a,b-a)*mot.length+.001);e.lastChild.textContent=mot.slice(0,n)+(t>a-.4&&(t*2.4%1<.6||t<b)?'|':'')};
/* camera : zoom z centré sur (cx,cy) amené au milieu (vx,vy) */
const cam=(e,z,cx,cy,vx=cx,vy=cy,r=0)=>{e.style.transformOrigin='0 0';e.style.transform=`translate(${vx}px,${vy}px) scale(${z}) rotate(${r}deg) translate(${-cx}px,${-cy}px)`};
window.O={lim,p,sort,io,res,cloche,ressort,rebond,al,T,W,parts,eclat,monte,vapeur,dodo,pose,apercu,valide,colis,colisF,tape,vivant,clins,chien,chat,cam,forme,ROSE,NUIT,FONCE};
document.head.insertAdjacentHTML('beforeend',`<style>
body{width:1080px;height:1920px;overflow:hidden;background:#1B2A4A;position:relative;color:#1B2A4A}
.sc{position:absolute;inset:0;width:1080px;height:1920px;overflow:hidden}
.ph{position:absolute;transform-origin:50% 62%}.ph img{display:block;width:100%}
.ph:before{content:'';position:absolute;left:0;right:0;bottom:calc(100% - 2px);height:1400px;background:var(--h)}
.cadre{position:absolute;left:0;width:1080px;overflow:hidden}
.ti{position:absolute;left:0;width:1080px;text-align:center;font-family:Fraunces;font-weight:700;letter-spacing:-.02em;line-height:1.06;white-space:nowrap}
.ti span{display:block;overflow:hidden;padding:.03em 0 .22em;margin-bottom:-.22em}.ti i{display:block;font-style:normal}
.etq{position:absolute;background:#1B2A4A;color:#fff;font:700 50px/1 Inter;padding:24px 42px 26px;border-radius:60px;white-space:nowrap;transform-origin:50% 50%;box-shadow:0 12px 28px rgba(27,42,74,.3)}
#mots{position:absolute;inset:0;z-index:90;pointer-events:none}#mots div{position:absolute;left:40px;width:1000px;text-align:center;font:700 112px/1.16 Fraunces;letter-spacing:-.02em}
#mots span{display:inline-block;padding:0 .11em .05em;margin:0 .015em;border-radius:.2em;white-space:nowrap}
.px{position:absolute;left:0;top:0;width:1400px;height:1400px}.px:before{content:'';position:absolute;left:0;right:0;bottom:calc(100% - 2px);height:1500px;background:var(--h)}.px>img{position:absolute;left:0;top:0;width:1400px}.px>.ob{width:auto;transform-origin:50% 50%}
.colis{position:absolute;left:215px;top:860px;width:650px;height:560px}
.objet,.fondph{position:absolute;left:0;top:0;transform-origin:50% 50%}.fondph{width:1400px;height:1400px}
.tel{position:absolute;left:225px;top:560px;width:630px;height:1240px;border-radius:92px;background:#1B2A4A;box-shadow:0 40px 80px rgba(27,42,74,.35)}.tel .ec{position:absolute;inset:20px;border-radius:74px;background:#fff;overflow:hidden;text-align:center}.tel .ec>p{font:700 48px/1 Inter;padding:66px 0 26px}
.tel .ec>img{display:block;width:500px;margin:0 auto;box-shadow:0 10px 26px rgba(27,42,74,.25)}.tel .bt{position:absolute;left:50px;right:50px;top:966px;height:120px;border-radius:60px;font:700 50px/120px Inter}
.champ{position:absolute;left:140px;width:800px;height:150px;border-radius:34px;background:#fff;border:7px solid #1B2A4A;box-shadow:0 20px 44px rgba(27,42,74,.22);font:700 84px/132px Fraunces;padding-left:44px;color:#1B2A4A;white-space:pre}.champ small{position:absolute;left:36px;top:-32px;background:#E8A0B4;border-radius:30px;padding:0 26px;font:700 34px/52px Inter}
.tarif{position:absolute;left:140px;top:1475px;width:800px;height:150px;border-radius:75px;background:#fff;color:#1B2A4A;display:flex;align-items:center;justify-content:center;gap:26px;box-shadow:0 20px 44px rgba(0,0,0,.28);white-space:nowrap}.tarif span{font:700 42px/1 Inter}.tarif b{font:700 84px/1 Fraunces;color:#C2496F;letter-spacing:-.02em;padding-bottom:12px}
#flash{position:absolute;inset:0;background:#fff;z-index:89;opacity:0}
#anneau,#vente{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;z-index:95}#anneau{background:#1B2A4A}#vente{background:#E8A0B4;z-index:96}#vente>*{position:absolute}
#vente h1{left:0;width:1080px;top:226px;text-align:center;font:700 104px/1.05 Fraunces;letter-spacing:-.02em;white-space:nowrap}
#vente h1 span{display:block;overflow:hidden;padding:.02em 0 .2em;margin-bottom:-.2em}#vente h1 i{display:block;font-style:normal}
#vente .pr{left:0;top:0;background:#fff;padding:14px;border-radius:30px;box-shadow:0 24px 46px rgba(27,42,74,.32)}#vente .pr div{position:relative;overflow:hidden;border-radius:18px;width:100%;height:100%}#vente .pr img{display:block;width:100%;height:100%;object-fit:cover}
#vente .prix{width:330px;height:330px;border-radius:50%;background:#1B2A4A;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font:600 30px/1.25 Inter}
#vente .prix b{font:700 80px/1.1 Fraunces;letter-spacing:-.02em;white-space:nowrap}
#vente .ou{left:0;width:1080px;top:954px;text-align:center;font:700 50px/1 Inter}
#vente .url{left:90px;width:900px;top:1022px;height:124px;border-radius:64px;background:#1B2A4A;color:#fff;font:700 73px/120px Inter;letter-spacing:-.025em;text-align:center}
#vente .bon{left:90px;width:900px;top:1180px;height:262px;background:#fff;border-radius:26px;text-align:center;box-shadow:0 14px 30px rgba(27,42,74,.2)}
#vente .bon:before,#vente .bon:after{content:'';position:absolute;top:109px;width:44px;height:44px;border-radius:50%;background:#E8A0B4}#vente .bon:before{left:-22px}#vente .bon:after{right:-22px}
#vente .bon p{font:600 37px/1.2 Inter;padding-top:30px;white-space:nowrap}#vente .bon p b{font-weight:700;color:#A83A5C}
#vente .bon div{margin:16px 60px 0;height:122px;border:5px dashed #1B2A4A;border-radius:16px;font:700 86px/108px Inter;letter-spacing:.03em;white-space:nowrap}
#vente .bas{left:80px;width:920px;top:1454px;padding:8px 0 10px;border-radius:24px;background:#E8A0B4;text-align:center;font:600 28px/1.4 Inter}
</style>`);

document.body.insertAdjacentHTML('beforeend','<div id="tout" style="position:absolute;inset:0;width:1080px;height:1920px"></div><div id="flash"></div><div id="mots"></div>');
const tout=document.getElementById('tout'),flash=document.getElementById('flash');
const COUPE=N.coupe?N.coupe(window.O):T(L.length-2)-.2, FIN=L.length-2;
const S=N.scenes.map((s,i)=>{const d=document.createElement('div');d.className='sc';d.style.zIndex=i+1;d.style.background=s.fond||'#fff';d.innerHTML=s.html||'';tout.appendChild(d);s.d=d;s.t0=i?(typeof s.t==='function'?s.t(window.O):s.t!==undefined?s.t:T(s.l)-.1)+(s.dt||0):0;if(s.init)s.init(d);return s});
S.forEach((s,i)=>s.t1=i+1<S.length?S[i+1].t0:COUPE);
/* sous-titres : morceaux de phrase, chaque mot saute quand la voix le dit */
const M=document.getElementById('mots'),C=[];
L.slice(0,FIN).forEach((r,l)=>{let G=[],n=0;const q=[];(N.coupes?N.coupes[l]:[]).reduce((x,y)=>{q.push(x);return x+y},0);const pousse=()=>{if(G.length){if(!/^\d\d,/.test(G[0][0]))C.push({m:G});else if(C.length)C[C.length-1].stop=G[0][1]-.1;G=[];n=0}};
  r.m.forEach((m,i)=>{if(N.coupes&&q.includes(i))pousse();G.push([m[0].replace(/\u00a0/g,'\u00a0'),m[1],m[2]]);n+=m[0].length+1;if(!N.coupes&&n>19)pousse()});pousse()});
C.forEach((c,i)=>{c.a=i?c.m[0][1]-.06:0;c.b=i+1<C.length?C[i+1].m[0][1]-.06:Math.min(COUPE,T(FIN)-.1);c.b=Math.min(c.b,c.m[c.m.length-1][2]+.9,c.stop||99);const s=[...S].reverse().find(s=>c.a>=s.t0-.12)||S[0];const e=document.createElement('div'),lum=s.encre==='#fff';
  const long=c.m.reduce((x,m)=>x+m[0].length+1,0);e.style.cssText=`top:${s.y||210}px;color:${s.encre||NUIT};font-size:${Math.min(s.taille||142,long<=15?142:long<=24?124:108)}px;text-shadow:${[...Array(16)].map((_,k)=>`${(Math.cos(k*.3927)*9).toFixed(1)}px ${(Math.sin(k*.3927)*9).toFixed(1)}px 0 ${lum?NUIT:'#fff'}`).join(',')}`;e.innerHTML=c.m.map(m=>`<span>${m[0]}</span>`).join(' ');M.appendChild(e);c.e=e;c.s=[...e.children];c.lum=lum});
const c=N.fin,V={site:W(FIN,'atelier')-COUPE,offre:T(FIN+1)-COUPE,code:W(FIN+1,'BIENVENUE')-COUPE,fin:L[FIN+1].fin-COUPE},SI=V.site-.2,OF=V.offre-.15;
document.body.insertAdjacentHTML('beforeend',`<div id="anneau"></div><div id="vente"><div id="lueur" style="z-index:-2;left:-460px;top:-280px;width:2000px;height:2000px;border-radius:50%;background:repeating-conic-gradient(rgba(255,255,255,.20) 0 10deg,transparent 10deg 20deg);-webkit-mask:radial-gradient(closest-side,#000 30%,transparent)"></div><h1>${c.titre.map(l=>`<span><i>${l}</i></span>`).join('')}</h1>
<div class="pr"><div>${c.img.map(s=>`<img src="${s[0].includes('/')?s[0]:'n-photos/'+s[0]}.jpg" style="position:absolute;left:0;top:0;object-position:${s[1]||'50% 50%'};transform:scale(${s[2]||1});transform-origin:${s[3]||'50% 50%'}">`).join('')}</div></div>
<div class="prix">${c.nom}<b>${c.prix}</b>livraison incluse<br>en France</div><p class="ou">Commande sur</p><div class="url">atelierpetitetruffe.fr</div>
<div class="bon"><p>En ce moment : <b>−10 %</b> pour les nouveaux clients</p><div></div></div>
<p class="bas">1<sup style="font-size:.7em">re</sup> commande, une fois par client, non cumulable.<br>Livraison incluse en France métropolitaine.<br>Commandes de fin d’année livrées en janvier. Visuels d’exemple.</p></div>`);
const lueur=document.getElementById('lueur');
const F=document.getElementById('vente'),q=s=>F.querySelector(s),qa=s=>[...F.querySelectorAll(s)],an=document.getElementById('anneau'),CODE='BIENVENUE10';
const P=[[390,722,430,-3]],PX=[790,730];
/* la carte produit se retourne pour montrer les autres modèles */
const tour=u=>{const n=c.img.length;if(n<2||u<1.5)return [0,1];const q=(u-1.5)/1.45,k=Math.floor(q);return [(k+1)%n,Math.max(.02,Math.sin(lim((q-k)/.15)*Math.PI/2))]};
const PF=parts(F,['coeur','patte'],16,['#fff',FONCE,'#fff'],-1);
const chocs=N.chocs?N.chocs(window.O):[];
const TC=document.createElement('div');if(N.titreCouv){TC.className='ti';TC.style.cssText='z-index:91;visibility:hidden;top:200px;font-size:132px;text-shadow:'+[...Array(16)].map((_,k)=>`${(Math.cos(k*.3927)*10).toFixed(1)}px ${(Math.sin(k*.3927)*10).toFixed(1)}px 0 #fff`).join(',');TC.innerHTML=N.titreCouv;document.body.appendChild(TC)}
const pretes=(async()=>{if(!toiles.length)return;await new Promise(r=>{const x=document.createElement('script');x.src='n-photos/tex.js';x.onload=r;document.head.appendChild(x)});window.TEXIMG={};
  for(const o of toiles){if(!TEXIMG[o.nom]){const i=new Image();i.src=TEX[o.nom];await i.decode();TEXIMG[o.nom]=i}o.v=new Vivant(o.cv,o.nom)}})();
window.seek=async t=>{
  await pretes;const couv=t<0;if(couv)t=typeof N.couv==='function'?N.couv(window.O):N.couv;
  S.forEach((s,i)=>{const u=t-s.t0,D=s.t1-s.t0,vu=(i===0||u>=0)&&t<s.t1+.4;s.d.style.display=vu?'block':'none';if(!vu)return;
    const e=s.entree||'coup';let tr='',cl='none';
    if(i&&e==='coup'){const k=1-sort(p(u,0,.38));tr=`scale(${1+.16*k}) rotate(${-1.6*k}deg)`}
    if(i&&e==='rond'){const k=sort(p(u,0,.5));cl=k<1?`circle(${k*1800}px at ${s.rx||540}px ${s.ry||1200}px)`:'none'}
    if(i&&e==='glisse')tr=`translateX(${(1-sort(p(u,0,.36)))*1080}px)`;
    if(i&&e==='monte')tr=`translateY(${(1-res(p(u,0,.45),.9))*1920}px)`;
    s.d.style.transform=tr;s.d.style.clipPath=cl;s.f&&s.f(t,u,s.d,D)});
  /* secousse et petit éclair à chaque choc */
  let sx=0,sy=0,fl=0;chocs.forEach(c=>{const u=t-c;if(u>=0&&u<.5){const k=Math.exp(-9*u)*20;sx+=Math.sin(u*70)*k;sy+=Math.cos(u*83)*k;fl=Math.max(fl,.55*(1-p(u,0,.12)))}});
  tout.style.transform=`translate(${sx}px,${sy}px) scale(${1+(sx||sy?.02:0)})`;flash.style.opacity=couv?0:fl;
  C.forEach(c=>{const v=!(couv&&N.titreCouv)&&t>=c.a&&t<c.b;c.e.style.visibility=v?'visible':'hidden';if(!v)return;const so=io(p(t,c.b-.09,.09));c.e.style.transform=`translateY(${-60*so}px)`;c.e.style.opacity=1-so;
    c.s.forEach((x,i)=>{const [,a,b]=c.m[i],k=couv||c===C[0]&&!i?1:res(p(t,a-.05,.2),2.4),on=!couv&&t>=a-.05&&t<(c.m[i+1]?c.m[i+1][1]-.05:b+.1);x.style.visibility=k>0?'inherit':'hidden';x.style.transform=`translateY(${(1-k)*46}px) scale(${.55+.45*k}) rotate(${(1-k)*(i%2?7:-7)}deg)`;
      x.style.background=on?ROSE:'transparent';x.style.color=on?NUIT:'';x.style.textShadow=on?'none':''})});
  if(N.titreCouv)TC.style.visibility=couv?'visible':'hidden';
  const u=t-COUPE;
  const w=(e,a)=>{const k=io(p(u,a,.5));e.style.visibility=k>0?'visible':'hidden';e.style.clipPath=k<1?`circle(${k*1130}px at 540px 960px)`:'none'};w(an,-.26);w(F,-.16);
  if(u<-.3)return;
  lueur.style.transform=`rotate(${u*14}deg)`;monte(PF,t,COUPE+.3,99,40,1040,1980,2100);
  qa('h1 i').forEach((s,i)=>s.style.transform=`translateY(${(1-sort(p(u,.08+i*.08,.42)))*118}%)`);
  qa('.pr').forEach((e,i)=>{const [x,y,l,r]=P[i],k=res(p(u,.22+i*.1,.5),1.2),b=Math.sin(Math.max(0,u-1)*2.1+i*1.4)*.8;e.style.width=e.style.height=l+'px';e.style.transform=`translate(${x-l/2}px,${y-l/2+(1-k)*900}px) rotate(${r+(1-k)*9+b}deg) scaleX(${tour(u)[1]})`});[...F.querySelectorAll('.pr img')].forEach((e,i)=>e.style.visibility=i===tour(u)[0]?'inherit':'hidden');
  const k=res(p(u,.62,.4),2);q('.prix').style.transform=`translate(${PX[0]-165}px,${PX[1]-165}px) scale(${Math.max(.001,k)}) rotate(${8-14*(1-k)}deg)`;
  q('.ou').style.opacity=p(u,SI-.12,.2);const g=res(p(u,SI,.42),1.4),bat=x=>x<0?0:Math.exp(-x*5)*Math.sin(Math.min(x*9,Math.PI));q('.url').style.transform=`scale(${Math.max(.001,g)*(1+.07*bat(u-V.site-1))})`;
  const n=res(p(u,OF,.42),1.3);q('.bon').style.transform=`translateY(${(1-n)*900}px) rotate(${(1-n)*5}deg) scale(${1+.05*bat(u-V.code)+.05*bat(u-V.code-.6)})`;
  q('.bon div').textContent=CODE.slice(0,Math.floor(lim((u-OF-.4)/.55)*CODE.length+.001));q('.bas').style.opacity=p(u,OF+.2,.3);
};
window.seek(0);
})();
