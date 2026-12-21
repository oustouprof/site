/* v5-ouverture et v5-bientot : une enseigne ronde (le disque du logo) pend au bout d'une corde et se retourne.
   V = {T:[début de chaque scène], fin, tours:[[instant, face], ...], couv} défini dans la page. */
const T=V.T, F=V.fin, R0=460;
window.DUREE=F;
const RETOUR=F-.95;                                     // l'enseigne revient à l'état de l'image 0
const TOURS=[...V.tours,[RETOUR+.12,0]];               // [instant, face montrée après le demi-tour]
//            centre y, échelle, clou y
const POS={debut:[1135,.72,742], haut:[640,.78,-70], logo:[838,.66,-70]};
const melange=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k));
function balance(t){                                    // élan amorti après chaque demi-tour, continu à la boucle
  let a=0;
  for(const [h] of TOURS)for(const d of [t-h-.1,t+F-h-.1])if(d>0)a+=5*Math.exp(-d*2)*Math.sin(d*5.6);
  return a+.7*Math.sin(2*Math.PI*t/F*4);
}
function affiche(el,x,y,s,r,o){el.style.transform=`translate(${x-308}px,${y-440}px) rotate(${r}deg) scale(${s})`;el.style.visibility=o?'visible':'hidden'}
window.seek=t=>{
  if(t<0)t=V.couv;
  // --- enseigne
  const finale=t>T[4];
  let P=melange(POS.debut,POS.haut,inout(p(t,T[1]-.1,.6)));
  if(finale)P=POS.logo;
  P=melange(P,POS.debut,inout(p(t,RETOUR,.65)));
  let [cy,s,clou]=P;
  const corde=finale?inout(p(t,RETOUR+.4,.45)):1;
  let face=finale?6:0, pli=1;
  for(const [h,f] of TOURS){
    if(finale&&h<RETOUR)continue;
    const k=inout(p(t,h,.44)); if(k<=0)continue;
    pli=k<1?Math.abs(Math.cos(Math.PI*k)):1; if(k>=.5)face=f;
  }
  if(finale)s*=1+.06*Math.sin(Math.PI*p(t,T[5]+.18,.5));
  const a=balance(t)*corde, ra=a*Math.PI/180;
  const cx=540-Math.sin(ra)*Math.min(390,cy-clou);
  $('#d').style.transform=`translate(${cx}px,${cy}px) rotate(${a}deg)`;
  $('#d>i').style.transform=`scale(${s*Math.max(.012,pli)},${s})`;
  $$('.face').forEach((e,i)=>e.style.visibility=i===face?'visible':'hidden');
  const haut=cy-R0*s*.7;
  const bout=x=>{const X=x*R0*s*.6*pli, Y=-R0*s*.78;
    return [mix(540,cx+X*Math.cos(ra)-Y*Math.sin(ra),corde),mix(haut,cy+X*Math.sin(ra)+Y*Math.cos(ra),corde)]};
  const J=mix(haut,clou,corde);
  $('#corde path').setAttribute('d',`M${bout(-1)} L540 ${J} L${bout(1)}`);
  $('#corde circle').setAttribute('cx',540);
  $('#corde circle').setAttribute('cy',J);
  $('#corde').style.visibility=corde>.02?'visible':'hidden';
  // --- fond clair : s'ouvre depuis l'enseigne, se referme sur elle
  const o=inout(p(t,T[3]-.12,.6)), f=inout(p(t,T[5]-.12,.62));
  const yo=finale?POS.logo[0]:POS.haut[0], r=finale?(1-f)*1500:o*1500;
  $('#pale').style.clipPath=`circle(${r}px at 540px ${yo}px)`;
  $('.mention').style.visibility=r>900?'visible':'hidden';
  // --- affiches : deux exemples, puis la place vide
  const e0=ressort(p(t,T[3]+.1,.6),.8), e1=ressort(p(t,T[3]+.28,.6),.8);
  const ec=inout(p(t,T[4]-.05,.6)), e2=ressort(p(t,T[4]+.05,.65),.8);
  const s5=entre(p(t,T[5]-.2,.45)), v=t>T[3]&&t<T[5]+.3;
  affiche($('#a0'),mix(338,60,ec),1010+(1-e0)*1300+s5*1500,mix(.74,.7,ec),-5-3*ec,v);
  affiche($('#a1'),mix(742,1020,ec),1050+(1-e1)*1300+s5*1500,mix(.74,.7,ec),5+3*ec,v);
  affiche($('#a2'),540,1030+(1-e2)*1400+s5*1500,.98+.02*Math.sin((t-T[4])*4),(1-e2)*7,v&&finale);
  // --- textes
  const fin=t>T[5]+.5;
  lignes($('#t0'),t,fin?F-.62:-1,fin?null:T[1]-.2);
  lignes($('#t1'),t,T[1]+.16,T[2]-.2);
  lignes($('#t2'),t,T[2]+.16,T[3]-.14);
  lignes($('#t3'),t,T[3]+.2,T[4]-.2);
  lignes($('#t4'),t,T[4]+.12,T[5]-.2);
  lignes($('#t5'),t,T[5]+.28,F-1.12);
  lignes($('#url'),t,T[5]+.5,F-1.1);
  lignes($('#bas'),t,T[5]+.62,F-1.08);
};
window.seek(0);
