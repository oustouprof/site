/* Fin de vente, commune aux 8 vidéos. Active seulement si l'adresse de la page finit par #vente :
   node ../../outils/rendu.cjs video v1-prenom.html#vente ../v1-prenom.mp4
   La voix (son/voix.py) dit la même chose que l'écran : ses instants viennent de voix.js.
   Sans #vente, la page donne l'ancienne version, sans offre (dossier videos/sans-offre).
   À relire si un prix ou le code change : prix et code vérifiés dans Shopify le 22/12/2026. */
if(location.hash==='#vente')(()=>{
const A='../../pieces/design-affiche-', M='../../pieces/mug-maman-classique-biscuit.png';
const AFF={img:[A+'arche.png',A+'medaillon.png'],prix:'34,90 €',nom:'Affiche 21 × 30 cm'};
// gel : la scène d'avant s'immobilise ce délai avant la fin, avant son retour de boucle (0,2 s par défaut)
const CFG={ // coupe : instant où la fin démarre ; duree : durée totale (nombre entier de mesures de musique)
 'v1-prenom':{coupe:10.083,duree:18.333,titre:['Mets son prénom','sur ton mug.'],img:[M],prix:'29,90 €',nom:'Mug « Maman de »',mug:1},
 'v2-photo-affiche-chien':{coupe:10.267,duree:18.667,titre:['Commande','son affiche.'],...AFF},
 'v2-photo-affiche-chat':{coupe:10.267,duree:18.667,titre:['Commande','son affiche.'],...AFF,img:[A+'medaillon.png',A+'arche.png']},
 'v3-vote':{coupe:7.522,duree:16.6,titre:['Commande','ta préférée.'],...AFF,img:[A+'arche.png',A+'medaillon.png',A+'geometrique.png']},
 'v4-pov':{coupe:9.405,duree:17.82,titre:['Sa photo mérite','ton mur.'],...AFF},
 'v5-bientot':{coupe:7.35,gel:.25,duree:16.8,titre:['La boutique','ouvre bientôt.'],...AFF,bientot:1},
 'v5-ouverture':{coupe:9,duree:18,titre:['C’est ouvert :','crée le tien.'],...AFF},
 'v6-etapes':{coupe:12.458,gel:.42,duree:21.667,titre:['À toi : crée','son affiche.'],...AFF,img:[A+'medaillon.png',A+'arche.png']}};
const nom=location.pathname.split('/').pop().replace('.html',''), c=CFG[nom], V=VOIX[nom], S=V.site-.2, O=V.offre-.15, base=window.seek;
window.DUREE=c.duree;
document.head.insertAdjacentHTML('beforeend',`<style>
#sitept{position:absolute;left:0;top:1530px;width:1080px;text-align:center;z-index:90}
#sitept b{display:inline-block;background:#fff;color:#1B2A4A;font:700 38px/1 Inter;padding:17px 30px 18px;border-radius:40px;box-shadow:0 6px 18px rgba(27,42,74,.22)}
#anneau,#vente{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;z-index:95}
#anneau{background:#1B2A4A}#vente{background:#E8A0B4;color:#1B2A4A;z-index:96}
#vente>*{position:absolute}
#vente h1{left:0;width:1080px;top:226px;text-align:center;font:700 110px/1.05 Fraunces;letter-spacing:-.02em;white-space:nowrap}
#vente h1 span{display:block;overflow:hidden;padding:.02em 0 .2em;margin-bottom:-.2em}#vente h1 i{display:block;font-style:normal}
#vente .pr{left:0;top:0;transform-origin:50% 50%}#vente .pr img{display:block;width:100%;border-radius:3px}
#vente .pr.a img{box-shadow:0 24px 46px rgba(27,42,74,.32),0 3px 8px rgba(27,42,74,.2)}#vente .pr.m img{filter:drop-shadow(0 22px 24px rgba(27,42,74,.3))}
#vente .prix{width:330px;height:330px;border-radius:50%;background:#1B2A4A;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font:600 30px/1.25 Inter}
#vente .prix b{font:700 80px/1.1 Fraunces;letter-spacing:-.02em;white-space:nowrap}
#vente .ou{left:0;width:1080px;top:936px;text-align:center;font:700 52px/1 Inter;letter-spacing:-.01em}
#vente .url{left:90px;width:900px;top:1008px;height:128px;border-radius:64px;background:#1B2A4A;color:#fff;font:700 73px/124px Inter;letter-spacing:-.025em;text-align:center;transform-origin:50% 50%}
#vente .bon{left:90px;width:900px;top:1172px;height:262px;background:#fff;border-radius:26px;text-align:center;transform-origin:50% 50%;box-shadow:0 14px 30px rgba(27,42,74,.2)}
#vente .bon:before,#vente .bon:after{content:'';position:absolute;top:109px;width:44px;height:44px;border-radius:50%;background:#E8A0B4}#vente .bon:before{left:-22px}#vente .bon:after{right:-22px}
#vente .bon p{font:600 37px/1.2 Inter;padding-top:30px;white-space:nowrap}#vente .bon p b{font-weight:700;color:#A83A5C}
#vente .bon div{margin:16px 60px 0;height:122px;border:5px dashed #1B2A4A;border-radius:16px;font:700 86px/108px Inter;letter-spacing:.03em;white-space:nowrap}
#vente .bas{left:90px;width:900px;top:1454px;text-align:center;font:600 28px/1.4 Inter}
</style>`);
const prod=c.img.map(s=>`<div class="pr ${c.mug?'m':'a'}"><img src="${s}"></div>`).join('');
document.body.insertAdjacentHTML('beforeend',`<p id="sitept"><b>${c.bientot?'Bientôt : ':''}atelierpetitetruffe.fr</b></p><div id="anneau"></div><div id="vente">
<h1>${c.titre.map(l=>`<span><i>${l}</i></span>`).join('')}</h1>${prod}
<div class="prix">${c.nom.replace(/ (?=21|«)/,'<br>')}<b>${c.prix.replace(' ','\u00a0')}</b>livraison incluse<br>en France</div>
<p class="ou">${c.bientot?'Bientôt sur':'Commande sur'}</p><div class="url">atelierpetitetruffe.fr</div>
<div class="bon"><p>${c.bientot?'Dès l’ouverture':'En ce moment'} : <b>−10 %</b> pour les nouveaux clients</p><div></div></div>
<p class="bas">1<sup style="font-size:.7em">re</sup> commande, une fois par client, non cumulable.<br>Commandes de fin d’année livrées en janvier.<br>Maquettes, exemples illustrés.</p></div>`);
const F=document.getElementById('vente'),q=s=>F.querySelector(s),qa=s=>[...F.querySelectorAll(s)],an=document.getElementById('anneau'),site=document.getElementById('sitept');
const lim=x=>Math.min(1,Math.max(0,x)),p=(t,a,d)=>lim((t-a)/d),sort=x=>1-Math.pow(1-x,4),io=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2;
const res=(x,k=1.6)=>x<=0?0:x>=1?1:1+(k+1)*Math.pow(x-1,3)+k*Math.pow(x-1,2);
const CODE='BIENVENUE10',div=q('.bon div');
// produits : [x, y du centre, largeur, rotation]
const P=c.mug?[[430,700,500,-3]]:c.img.length===3?[[215,690,264,-5],[452,684,264,1],[689,690,264,6]]:[[262,692,292,-5],[560,692,292,4]];
const PX=c.mug?[828,690]:c.img.length===3?[890,770]:[866,700], pe=c.img.length===3?.78:.98;
window.seek=t=>{
  const u=t-c.coupe;                                         // 0 = la fin démarre (cymbale)
  base(t<0?t:Math.min(t,c.coupe-(c.gel||.2))); site.style.display=t<0?'none':'';
  const w=(e,a)=>{const k=io(p(u,a,.5));e.style.visibility=k>0?'visible':'hidden';e.style.clipPath=k<1?`circle(${k*1130}px at 540px 960px)`:'none'};
  w(an,-.26);w(F,-.16);
  if(u<-.3)return;
  qa('h1 i').forEach((s,i)=>s.style.transform=`translateY(${(1-sort(p(u,.08+i*.08,.42)))*118}%)`);
  qa('.pr').forEach((e,i)=>{const [x,y,l,r]=P[i],k=res(p(u,.22+i*.1,.5),1.2),b=Math.sin(Math.max(0,u-1)*2.1+i*1.4)*.8;e.style.width=l+'px';const h=c.mug?l*481/563:l*1300/910;
    e.style.transform=`translate(${x-l/2}px,${y-h/2+(1-k)*900}px) rotate(${r+(1-k)*9+b}deg)`});
  const k=res(p(u,.62,.4),2);q('.prix').style.transform=`translate(${PX[0]-165}px,${PX[1]-165}px) scale(${Math.max(.001,k)*pe}) rotate(${8-14*(1-k)}deg)`;
  q('.ou').style.opacity=p(u,S-.12,.2);q('.ou').style.transform=`translateY(${(1-sort(p(u,S-.12,.35)))*40}px)`;
  const g=res(p(u,S,.42),1.4),bat=x=>x<0?0:Math.exp(-x*5)*Math.sin(Math.min(x*9,Math.PI));
  q('.url').style.transform=`scale(${Math.max(.001,g)*(1+.07*bat(u-V.site-1))})`;
  const n=res(p(u,O,.42),1.3);q('.bon').style.transform=`translateY(${(1-n)*900}px) rotate(${(1-n)*5}deg) scale(${1+.05*bat(u-V.code)+.05*bat(u-V.code-.6)})`;
  div.textContent=CODE.slice(0,Math.floor(lim((u-O-.4)/.55)*CODE.length+.001)); // le code se tape dès que l'offre arrive, puis il bat quand la voix le dit
  q('.bas').style.opacity=p(u,O+.2,.3);
};
})();
