/* Outils communs aux vidéos v5 et v6 (tout se calcule à partir de t, en secondes). */
const $=(s,e=document)=>e.querySelector(s), $$=(s,e=document)=>[...e.querySelectorAll(s)];
const lim=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const p=(t,a,d)=>lim((t-a)/d);
const inout=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2;
const doux=x=>x*x*(3-2*x);
const sort=x=>1-Math.pow(1-x,4);
const entre=x=>x*x*x;
const ressort=(x,c=1.3)=>x<=0?0:x>=1?1:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);
const mix=(a,b,k)=>a+(b-a)*k;
/* Bloc de titre : lignes masquées qui montent (entrée à a, sortie à b). a<0 : déjà en place à l'image 0. */
function lignes(el,t,a,b,pas=.07,de=.42,ds=.3){
  const L=$$('.l>span',el); let vu=false;
  L.forEach((s,i)=>{
    const e=a<0?1:sort(p(t,a+i*pas,de)), o=b==null?0:entre(p(t,b+i*pas*.6,ds));
    s.style.transform=`translateY(${(1-e)*115-o*118}%)`;
    if(e>0&&o<1)vu=true;
  });
  el.style.visibility=vu?'visible':'hidden';
}
/* Doigt : point qui se pose, presse, puis s'efface avec une onde. h = instant de l'appui. */
function appui(el,t,h,x,y){
  const e=sort(p(t,h-.34,.3)), f=p(t,h+.2,.22), pr=doux(p(t,h-.06,.08))*(1-doux(p(t,h+.05,.12))), o=p(t,h,.5);
  const vu=t>h-.34&&t<h+.52; el.style.visibility=vu?'visible':'hidden'; if(!vu)return;
  const d=el.children[0], w=el.children[1];
  d.style.opacity=e*(1-f); d.style.transform=`translate(${x-46+(1-e)*120}px,${y-46+(1-e)*170}px) scale(${1.15-.32*pr})`;
  w.style.opacity=o>0?(1-o)*.9:0; w.style.transform=`translate(${x-46}px,${y-46}px) scale(${.7+sort(o)*2.1})`;
}
