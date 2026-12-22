/* Moteur des vidéos n1 à n4, tournées avec les photos réalistes de la boutique.
   La page pose window.N = {mes (durée d'une mesure), coupe, duree, voix, scenes:[…], fin:{…}} ; rendu : node ../../outils/rendu.cjs video n1-bandana.html ../n1-bandana.mp4
   Scène : {a: début en mesures, img, bloc: couleur du bandeau titre (sinon la photo est prolongée vers le haut), fond, y, w, x, zoom:[de,à], titre:[lignes], encre, taille, entree:'coup'|'rond'|'glisse'|'fondu', extra(t,el)} */
(()=>{
const N=window.N, M=N.mes; window.DUREE=N.duree;
const lim=x=>Math.min(1,Math.max(0,x)),p=(t,a,d)=>lim((t-a)/d),sort=x=>1-Math.pow(1-x,4),io=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2;
const res=(x,k=1.6)=>x<=0?0:x>=1?1:1+(k+1)*Math.pow(x-1,3)+k*Math.pow(x-1,2);
window.O={lim,p,sort,io,res};
document.head.insertAdjacentHTML('beforeend',`<style>
body{width:1080px;height:1920px;overflow:hidden;background:#1B2A4A;position:relative;color:#1B2A4A}
.sc{position:absolute;inset:0;width:1080px;height:1920px;overflow:hidden}
.ph{position:absolute;transform-origin:50% 62%}.ph img{display:block;width:100%}
.ph:before{content:'';position:absolute;left:0;right:0;bottom:calc(100% - 2px);height:1400px;background:var(--h)}
.cadre{position:absolute;left:0;width:1080px;overflow:hidden}
.ti{position:absolute;left:0;width:1080px;text-align:center;font-family:Fraunces;font-weight:700;letter-spacing:-.02em;line-height:1.06;white-space:nowrap}
.ti span{display:block;overflow:hidden;padding:.03em 0 .22em;margin-bottom:-.22em}.ti i{display:block;font-style:normal}
.etq{position:absolute;background:#1B2A4A;color:#fff;font:700 50px/1 Inter;padding:24px 42px 26px;border-radius:60px;white-space:nowrap;transform-origin:50% 50%;box-shadow:0 12px 28px rgba(27,42,74,.3)}
#anneau,#vente{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;z-index:95}#anneau{background:#1B2A4A}#vente{background:#E8A0B4;z-index:96}#vente>*{position:absolute}
#vente h1{left:0;width:1080px;top:226px;text-align:center;font:700 104px/1.05 Fraunces;letter-spacing:-.02em;white-space:nowrap}
#vente h1 span{display:block;overflow:hidden;padding:.02em 0 .2em;margin-bottom:-.2em}#vente h1 i{display:block;font-style:normal}
#vente .pr{left:0;top:0;background:#fff;padding:14px;border-radius:30px;box-shadow:0 24px 46px rgba(27,42,74,.32)}#vente .pr div{overflow:hidden;border-radius:18px;width:100%;height:100%}#vente .pr img{display:block;width:100%;height:100%;object-fit:cover}
#vente .prix{width:330px;height:330px;border-radius:50%;background:#1B2A4A;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font:600 30px/1.25 Inter}
#vente .prix b{font:700 80px/1.1 Fraunces;letter-spacing:-.02em;white-space:nowrap}
#vente .ou{left:0;width:1080px;top:954px;text-align:center;font:700 50px/1 Inter}
#vente .url{left:90px;width:900px;top:1022px;height:124px;border-radius:64px;background:#1B2A4A;color:#fff;font:700 73px/120px Inter;letter-spacing:-.025em;text-align:center}
#vente .bon{left:90px;width:900px;top:1180px;height:262px;background:#fff;border-radius:26px;text-align:center;box-shadow:0 14px 30px rgba(27,42,74,.2)}
#vente .bon:before,#vente .bon:after{content:'';position:absolute;top:109px;width:44px;height:44px;border-radius:50%;background:#E8A0B4}#vente .bon:before{left:-22px}#vente .bon:after{right:-22px}
#vente .bon p{font:600 37px/1.2 Inter;padding-top:30px;white-space:nowrap}#vente .bon p b{font-weight:700;color:#A83A5C}
#vente .bon div{margin:16px 60px 0;height:122px;border:5px dashed #1B2A4A;border-radius:16px;font:700 86px/108px Inter;letter-spacing:.03em;white-space:nowrap}
#vente .bas{left:90px;width:900px;top:1462px;text-align:center;font:600 28px/1.4 Inter}
</style>`);
const S=N.scenes.map((s,i)=>{
  const d=document.createElement('div');d.className='sc';d.style.zIndex=i+1;d.style.background=s.bloc||s.fond||'#fff';
  const w=s.w||1350,x=s.x===undefined?(1080-w)/2:s.x,y=s.y===undefined?1920-w:s.y;
  if(s.img){const ph=`<div class="ph" style="--h:${s.fond||'#fff'};left:${x}px;top:${y-(s.bloc?s.cy:0)}px;width:${w}px"><img src="n-photos/${s.img}.jpg"></div>`;
    d.innerHTML=s.bloc?`<div class="cadre" style="top:${s.cy}px;height:${s.ch||1920-s.cy}px;background:${s.fond||'#fff'}">${ph}</div>`:ph;}
  if(s.html)d.insertAdjacentHTML('beforeend',s.html);
  (s.titres||[{l:s.titre,de:0}]).forEach(t=>{const e=document.createElement('div');e.className='ti';e.style.cssText=`top:${t.y||s.ty||236}px;font-size:${t.taille||s.taille||132}px;color:${s.encre||'#1B2A4A'};${s.ombre?'text-shadow:0 4px 26px rgba(20,14,6,.55)':''}`;e.innerHTML=t.l.map(l=>`<span><i>${l}</i></span>`).join('');d.appendChild(e);t.e=e});
  document.body.appendChild(d);s.d=d;s.ph=d.querySelector('.ph');s.t0=s.a*M;return s});
S.forEach((s,i)=>s.t1=i+1<S.length?S[i+1].t0:N.coupe);
const c=N.fin,V=N.voix,SI=V.site-.2,OF=V.offre-.15;
document.body.insertAdjacentHTML('beforeend',`<div id="anneau"></div><div id="vente"><h1>${c.titre.map(l=>`<span><i>${l}</i></span>`).join('')}</h1>
${c.img.map(s=>`<div class="pr"><div><img src="n-photos/${s[0]}.jpg" style="object-position:${s[1]||'50% 50%'};transform:scale(${s[2]||1});transform-origin:${s[3]||'50% 50%'}"></div></div>`).join('')}
<div class="prix">${c.nom}<b>${c.prix}</b>livraison incluse<br>en France</div><p class="ou">Commande sur</p><div class="url">atelierpetitetruffe.fr</div>
<div class="bon"><p>En ce moment : <b>−10 %</b> pour les nouveaux clients</p><div></div></div>
<p class="bas">1<sup style="font-size:.7em">re</sup> commande, une fois par client, non cumulable.<br>Livraison incluse en France métropolitaine.<br>Commandes de fin d’année livrées en janvier. Visuels d’exemple.</p></div>`);
const F=document.getElementById('vente'),q=s=>F.querySelector(s),qa=s=>[...F.querySelectorAll(s)],an=document.getElementById('anneau'),CODE='BIENVENUE10';
const P=c.img.length===2?[[262,722,400,-5],[560,722,400,4]]:[[390,722,430,-3]],PX=c.img.length===2?[880,730]:[790,730];
window.seek=t=>{
  const couv=t<0;if(couv)t=N.couv;
  S.forEach((s,i)=>{
    const u=t-s.t0,D=s.t1-s.t0,vu=(i===0||u>=0)&&t<s.t1+.35;s.d.style.visibility=vu?'visible':'hidden';if(!vu)return;
    const e=s.entree||'coup';let z=s.zoom?s.zoom[0]+(s.zoom[1]-s.zoom[0])*lim(u/D):1+.05*lim(u/D);
    if(i&&e==='coup')z*=1+.10*(1-res(p(u,0,.42),1.4));
    if(i&&e==='rond'){const k=sort(p(u,0,.5));s.d.style.clipPath=k<1?`circle(${k*1800}px at 540px ${s.ry||1300}px)`:'none';z*=1+.05*Math.sin(Math.PI*p(u,.08,.45))}
    if(i&&e==='glisse')s.d.style.transform=`translateX(${(1-sort(p(u,0,.42)))*1080}px)`;
    if(i&&e==='monte')s.d.style.transform=`translateY(${(1-sort(p(u,0,.45)))*1920}px)`;
    if(s.ph)s.ph.style.transform=`scale(${z}) rotate(${(s.rot||0)*Math.sin(u*2.2)}deg)`;
    (s.titres||[{e:s.d.querySelector('.ti'),de:0}]).forEach((T,j,A)=>{const a=T.de*M,f=T.a?T.a*M:99;T.e.style.visibility=u>=a&&u<f+.2||(couv||i===0&&j===0&&u<a+.01)?'visible':'hidden';
      [...T.e.querySelectorAll('i')].forEach((l,k)=>{const deb=i===0&&j===0?1:sort(p(u,a+.04+k*.09,.4)),fn=T.a?io(p(u,f-.12+k*.03,.28)):0;l.style.transform=`translateY(${(1-deb)*122-fn*122}%)`})});
    if(s.extra)s.extra(u,s.d,D,couv);
  });
  const u=t-N.coupe;
  const w=(e,a)=>{const k=io(p(u,a,.5));e.style.visibility=k>0?'visible':'hidden';e.style.clipPath=k<1?`circle(${k*1130}px at 540px 960px)`:'none'};w(an,-.26);w(F,-.16);
  if(u<-.3)return;
  qa('h1 i').forEach((s,i)=>s.style.transform=`translateY(${(1-sort(p(u,.08+i*.08,.42)))*118}%)`);
  qa('.pr').forEach((e,i)=>{const [x,y,l,r]=P[i],k=res(p(u,.22+i*.1,.5),1.2),b=Math.sin(Math.max(0,u-1)*2.1+i*1.4)*.8;e.style.width=e.style.height=l+'px';e.style.transform=`translate(${x-l/2}px,${y-l/2+(1-k)*900}px) rotate(${r+(1-k)*9+b}deg)`});
  const k=res(p(u,.62,.4),2);q('.prix').style.transform=`translate(${PX[0]-165}px,${PX[1]-165}px) scale(${Math.max(.001,k)}) rotate(${8-14*(1-k)}deg)`;
  q('.ou').style.opacity=p(u,SI-.12,.2);const g=res(p(u,SI,.42),1.4),bat=x=>x<0?0:Math.exp(-x*5)*Math.sin(Math.min(x*9,Math.PI));q('.url').style.transform=`scale(${Math.max(.001,g)*(1+.07*bat(u-V.site-1))})`;
  const n=res(p(u,OF,.42),1.3);q('.bon').style.transform=`translateY(${(1-n)*900}px) rotate(${(1-n)*5}deg) scale(${1+.05*bat(u-V.code)+.05*bat(u-V.code-.6)})`;
  q('.bon div').textContent=CODE.slice(0,Math.floor(lim((u-OF-.4)/.55)*CODE.length+.001));q('.bas').style.opacity=p(u,OF+.2,.3);
};
window.seek(0);
})();
