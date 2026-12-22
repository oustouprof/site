/* Vidéo v2-photo-affiche (chien et chat) : tout est calculé à partir de t. Réglages dans window.V (page HTML). */
window.DUREE = 11.2;
const V = window.V, NUIT = '#1B2A4A', ROSE = '#E8A0B4';
const D = 'v2-pieces/', E = V.espece;
const el = (h, p = document.getElementById('s')) => { const d = document.createElement('div'); d.innerHTML = h.trim(); return p.appendChild(d.firstChild); };
const B = (a, b, t) => Math.min(1, Math.max(0, (t - a) / (b - a)));
const L = (a, b, p) => a + (b - a) * p;
const io = p => p < .5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2;
const out = p => 1 - (1 - p) ** 3;
const inn = p => p ** 3;
const ressort = p => p <= 0 ? 0 : p >= 1 ? 1 : 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2;
const geo = (a, b, p) => a * (b / a) ** p;

/* ---------- instants (secondes) ---------- */
const T = { tap: 2.4, sort: 2.6, papier: 3.95, prenom: 5.15, recul: 6.75, fin: 10.25 };

/* ---------- décor : téléphone et galerie ---------- */
const PY = V.tel, TU = 234, PAS = 242, GX = 181, GY = PY + 122, LIG = 10, CHOIX = [LIG + 1, 1], AFF = [2, 0];
el(`<div id="base" style="position:absolute;inset:0;background:${V.fond}"></div>`);
const tel = el(`<div style="position:absolute;left:150px;top:${PY}px;width:780px;height:1500px;border-radius:86px;background:${V.coque}">
  <div style="position:absolute;inset:22px 22px 0;border-radius:66px 66px 0 0;background:#fff;overflow:hidden">
    <div id="grille" style="position:absolute;left:0;top:0;right:0"></div>
    <div style="position:absolute;left:0;right:0;top:0;height:92px;background:#fff;color:${NUIT};font-weight:600;font-size:38px;padding:30px 0 0 38px;line-height:1">Mes photos</div>
  </div></div>`);
const ordre = ['dodo', 'truffe', 'coupe', 'flou', 'table', 'pattes', 'penche', 'cafe', 'dos', 'boule', 'nuit', 'loin', 'envers', V.extra, 'oreille', 'plante', 'plaid', 'gamelle'];
const grille = tel.querySelector('#grille');
const tuiles = [];
for (let l = 0; l < LIG + 6; l++) for (let c = 0; c < 3; c++) {
  const i = l * 3 + c, choisi = l === CHOIX[0] && c === CHOIX[1];
  let src = `${D}${E}-${ordre[(i + Math.floor(i / 18) * 5) % 18]}.jpg`;
  if (l === AFF[0] && c === AFF[1]) src = `${D}${E}-affiche.jpg`;
  if (choisi) src = `../../pieces/animal-${E}.png`;
  const im = el(`<img src="${src}" style="position:absolute;left:${GX - 172 + c * PAS}px;top:${GY - PY - 22 + l * PAS}px;width:${TU}px;height:${TU}px;border-radius:10px;object-fit:cover">`, grille);
  im.choisi = choisi; tuiles.push(im);
}
const defil = t => PAS * (3 * out(B(.12, .85, t)) + 4 * out(B(.85, 1.6, t)) + 3 * out(B(1.6, 2.35, t)));

/* ---------- zones pleines de la scène finale ---------- */
const HAUT = 460, BAS = 1360;
const zh = el(`<div style="position:absolute;left:0;top:0;width:1080px;height:${HAUT + 2}px;background:${V.haut}"></div>`);
const zb = el(`<div style="position:absolute;left:0;top:${BAS - 2}px;width:1080px;height:562px;background:${NUIT};color:#fff;text-align:center">
  <img src="../../../marque/logo-blanc.svg" style="position:absolute;left:350px;top:26px;width:380px">
  <div style="position:absolute;left:0;right:0;top:98px;font-size:36px;font-weight:600">Imprimée à la demande en Europe</div></div>`);
const [zbLogo, zbTexte] = zb.children;

/* affiche 21 x 30 cm (34,90 €) tenue en main : feuille de 499 x 708 px, coin (211, 109) dans la photo, agrandie I fois ; centre visé par la caméra */
const I = 1.265, FX = 211 * I, FY = 109 * I, U = 499 * I / 2480, CX = FX + 249.5 * I, CY = FY + 354 * I;

/* ---------- le monde : affiche tenue, photo, design vectoriel ---------- */
const monde = el(`<div style="position:absolute;overflow:hidden"><div id="int" style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0">
  <div id="fondm" style="position:absolute;left:-40px;top:-40px;width:1160px;height:2000px;background:${ROSE}"></div>
  <div id="corps" style="position:absolute;inset:0">
    <img id="tenue" src="${D}tenue21-vierge.png" style="position:absolute;left:0;top:0;width:${956 * I}px;height:${1018 * I}px;transform-origin:0 0">
    <svg id="design" viewBox="0 0 2480 3543" style="position:absolute;left:0;top:0;width:${2480 * U}px;height:${3543 * U}px;transform-origin:0 0;overflow:visible">
      <defs><clipPath id="cs"><rect id="csr" x="300" y="2860" width="0" height="320"/></clipPath></defs>
      <path id="trait" d="M1240,284 A896,896 0 0 1 2136,1180 L2136,2376 L344,2376 L344,1180 A896,896 0 0 1 1240,284 Z" fill="none" stroke="#B84A70" stroke-width="16" pathLength="1" stroke-dasharray="1 1"/>
      <text id="prenom" x="1240" y="2800" text-anchor="middle" font-family="Fraunces" font-weight="700" font-size="400" fill="${NUIT}">${[...V.prenom].map(c => `<tspan>${c}</tspan>`).join('')}</text>
      <rect id="curseur" y="2470" width="16" height="400" fill="${ROSE}"/>
      <text x="1240" y="3040" clip-path="url(#cs)" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="150" fill="#B84A70">notre petite truffe adorée</text>
      ${[0, 1, 2, 3, 4].map(i => `<g class="patte"><ellipse cx="0" cy="18" rx="30" ry="25"/><ellipse cx="-34" cy="-14" rx="12" ry="16" transform="rotate(-20 -34 -14)"/><ellipse cx="-12" cy="-34" rx="12" ry="17" transform="rotate(-6 -12 -34)"/><ellipse cx="12" cy="-34" rx="12" ry="17" transform="rotate(6 12 -34)"/><ellipse cx="34" cy="-14" rx="12" ry="16" transform="rotate(20 34 -14)"/></g>`).join('')}
    </svg>
    <div id="photo" style="position:absolute;overflow:hidden"><img src="../../pieces/animal-${E}.png" style="position:absolute;top:0;height:100%"></div>
  </div></div></div>`);
const $ = q => monde.querySelector(q);
const inter = $('#int'), corps = $('#corps'), tenue = $('#tenue'), design = $('#design'), photo = $('#photo'), phi = photo.firstElementChild;
const lettres = [...monde.querySelectorAll('tspan')], pattes = [...monde.querySelectorAll('.patte')];
pattes.forEach(p => p.setAttribute('fill', ROSE));

const ARCHE = [FX + 390 * U, FY + 330 * U, 1700 * U, 2000 * U];

/* ---------- textes ---------- */
const doigt = el(`<div style="position:absolute;width:150px;height:150px;border-radius:50%;border:12px solid ${NUIT};background:rgba(255,255,255,.35)"></div>`);
const mention = el(`<div class="mention" style="left:0;right:0;top:244px;text-align:center;font-size:27px;font-weight:600;opacity:1">Maquette · exemple illustré</div>`);
const titre = (lignes, taille, couleur, a, b, dec = .07) => {
  const d = el(`<div class="titre" style="position:absolute;left:0;right:0;top:${lignes.length > 1 ? 288 : 276}px;text-align:center;font-size:${taille}px;color:${couleur};line-height:1.06;letter-spacing:-.012em">${lignes.map(l => `<div style="overflow:hidden;padding:0 0 .16em;margin-bottom:-.16em"><div style="white-space:nowrap">${l}</div></div>`).join('')}</div>`);
  return { d, a, b, dec, l: [...d.children].map(x => x.firstElementChild) };
};
/* entrée par le bas du masque, sortie par le haut */
const poser = (o, t) => {
  let vu = false;
  o.l.forEach((l, i) => {
    const a = o.a + (o.retards ? o.retards[i] : i * o.dec);
    const e = out(B(a, a + .42, t)), s = inn(B(o.b + i * .03, o.b + .26 + i * .03, t));
    const y = (1 - e) * 125 - s * 125;
    l.style.transform = `translateY(${y}%)`; l.style.visibility = Math.abs(y) >= 124 ? 'hidden' : '';
    if (Math.abs(y) < 124) vu = true;
  });
  o.d.style.visibility = vu ? '' : 'hidden';
};
const accroche = titre(V.accroche, V.corps, V.encre, -9, 2.5);
if (V.retards) accroche.retards = V.retards.map(r => r < 0 ? 0 : r + 9);
const accroche2 = titre(V.accroche, V.corps, V.encre, 10.6, 99);           // retour : même accroche, état de l'image 0
if (V.retards) accroche2.retards = V.retards.map((r, i) => r < 0 ? i * .07 : 99);
const titres = [accroche, accroche2,
  titre(['Sa photo.'], 134, V.encre, 2.95, T.papier + .02),
  titre(['Son prénom.'], 134, NUIT, 4.75, 6.65),
  titre(['Son affiche.'], 134, V.encreHaut, 7.42, 8.75),
  titre(['Et ta photo ?'], 134, V.encreHaut, 8.98, T.fin - .05)];

const rect = (e, x, y, w, h) => { e.style.left = x + 'px'; e.style.top = y + 'px'; e.style.width = w + 'px'; e.style.height = h + 'px'; };
const melange = (a, b, p) => a.map((v, i) => L(v, b[i], p));

window.seek = t => {
  const couv = t < 0; if (couv) t = 3.6;                                    // seek(-1) : image de couverture
  /* galerie */
  const retour = B(T.fin, T.fin + .8, t);
  const ty = t < 6 ? 1300 * inn(B(T.sort + .02, T.sort + .7, t)) : 1300 * (1 - out(retour));
  tel.style.transform = `translateY(${couv ? 0 : ty}px)`;
  const y = t < 6 ? defil(t) : 0;
  grille.style.transform = `translateY(${-y}px)`;
  const pris = t >= T.tap && t < 6;
  tuiles.forEach(i => { i.style.opacity = i.choisi ? (pris ? 0 : 1) : 1 - .62 * (couv ? .35 : t < 6 ? B(T.tap, T.tap + .25, t) : 0); });

  /* doigt */
  const tx = GX + CHOIX[1] * PAS, tyy = GY + PAS;
  const da = B(T.tap - .22, T.tap + .02, t), db = B(T.tap + .1, T.tap + .4, t);
  doigt.style.opacity = couv ? 0 : da * (1 - db);
  doigt.style.left = tx + TU / 2 - 75 + 'px'; doigt.style.top = tyy + TU / 2 - 75 + 'px';
  doigt.style.transform = `scale(${L(1.7, .8, out(da)) + .9 * out(db)})`;

  /* caméra */
  const p = io(B(T.recul, T.recul + 1, t));
  const cam = geo(1.34, .83, p), k = geo(1.7, 1, p), cy = L(985, 907.7, p);
  const monte = 1920 * (1 - io(B(T.papier, T.papier + .7, t)));
  tenue.style.transform = `translate(${540 - CX * cam * k}px,${cy - CY * cam * k + monte}px) scale(${cam * k})`;
  tenue.style.visibility = t > T.papier ? '' : 'hidden';
  tenue.style.clipPath = t < T.recul ? `inset(${113 * I}px 0 0 0)` : '';                 // la feuille monte seule, le porteur n'apparaît qu'au recul
  const ox = 540 - CX * cam, oy = cy - CY * cam;
  design.style.transform = `translate(${ox + FX * cam}px,${oy + FY * cam}px) scale(${cam})`;
  design.style.visibility = t > T.papier ? '' : 'hidden';

  /* photo : tuile -> carte -> arche */
  photo.style.visibility = t >= T.tap ? '' : 'hidden';
  const ap = io(B(T.sort, T.sort + .7, t)), ar = io(B(T.papier + .1, T.papier + .95, t));
  const presse = 1 - .1 * Math.sin(Math.PI * B(T.tap, T.sort + .02, t));
  const carte = couv ? V.carteCouv : [100, 486 - 14 * out(B(3.3, 4, t)), 880, 880];
  const arche = [ox + ARCHE[0] * cam, oy + ARCHE[1] * cam, ARCHE[2] * cam, ARCHE[3] * cam];
  const r = melange(melange([tx, tyy, TU, TU], carte, ap), arche, ar);
  rect(photo, ...r);
  phi.style.left = (r[2] - r[3]) / 2 + 'px';
  const rb = L(L(10, 44, ap), 0, ar), rh = L(L(10, 44, ap), r[2] / 2, ar);
  photo.style.borderRadius = `${rh}px ${rh}px ${rb}px ${rb}px`;
  const incl = couv ? -4 : -3 * Math.sin(Math.PI * .5 * ap) * (1 - ar) + 4.5 * Math.sin(Math.PI * B(3.3, 3.95, t)) * (1 - ar);
  photo.style.transform = `rotate(${incl}deg) scale(${presse})`;

  /* design : contour, prénom, petite phrase, pattes */
  $('#trait').style.strokeDashoffset = 1 - io(B(T.papier + .75, T.papier + 1.55, t));
  $('#trait').style.opacity = t > T.papier + .76 ? 1 : 0;
  const pas = .12, n = lettres.length;
  lettres.forEach((l, i) => l.setAttribute('fill-opacity', B(T.prenom + i * pas, T.prenom + i * pas + .07, t)));
  const txt = $('#prenom'), nb = Math.min(n, Math.max(0, Math.floor((t - T.prenom) / pas) + 1));
  const cur = $('#curseur');
  cur.setAttribute('x', nb ? txt.getEndPositionOfChar(nb - 1).x + 26 : txt.getStartPositionOfChar(0).x - 26);
  cur.style.opacity = t > T.prenom - .35 && t < T.prenom + n * pas + .3 ? 1 : 0;
  $('#csr').setAttribute('width', 1900 * io(B(T.prenom + .8, T.prenom + 1.4, t)));
  pattes.forEach((g, i) => {
    const s = ressort(B(T.prenom + 1.05 + i * .08, T.prenom + 1.35 + i * .08, t));
    g.setAttribute('transform', `translate(${1240 + (i - 2) * 170},3260) rotate(${i % 2 ? -12 : 12}) scale(${.7 * s})`);
  });

  /* l'affiche vit un peu dans les mains, puis se pose avant le retour */
  const v = B(7.6, 8.2, t) * (1 - io(B(9.7, 10.2, t)));
  corps.style.transformOrigin = `540px ${cy}px`;
  corps.style.transform = `rotate(${.55 * Math.sin((t - 7.6) * 2.1) * v}deg) scale(${1 + .035 * io(B(7.7, 10.2, t))})`;

  /* cadre du monde */
  const plein = t > T.papier + .7;
  $('#fondm').style.visibility = plein ? '' : 'hidden';
  zh.style.visibility = zb.style.visibility = plein ? '' : 'hidden';
  const q = io(B(T.fin, T.fin + .8, t));
  const c1 = [0, L(0, HAUT, p), 1080, L(1920, BAS - HAUT, p)];
  const c = melange(c1, [GX + AFF[1] * PAS, GY + AFF[0] * PAS, TU, TU], q);
  rect(monde, ...c);
  monde.style.borderRadius = 10 * q + 'px';
  const z = q ? c[3] / (BAS - HAUT) : 1;
  inter.style.transform = q ? `translate(${c[2] / 2 - 540 * z}px,${-HAUT * z}px) scale(${z})` : `translate(${-c[0]}px,${-c[1]}px)`;
  const sortie = inn(B(T.fin, T.fin + .4, t));
  zh.style.transform = `translateY(${-(HAUT + 4) * sortie}px)`;
  zb.style.transform = `translateY(${566 * sortie}px)`;
  [zbLogo, zbTexte].forEach((e, i) => { const a = out(B(7.75 + i * .15, 8.25 + i * .15, t)); e.style.opacity = a; e.style.transform = `translateY(${40 * (1 - a)}px)`; });

  /* textes */
  titres.forEach(o => poser(o, t));
  if (couv) { titres[2].d.style.visibility = 'hidden'; titres[2].l[0].style.visibility = 'hidden'; accroche.d.style.visibility = ''; accroche.l.forEach(l => { l.style.transform = ''; l.style.visibility = ''; }); }
  const m1 = 4.42, m2 = 7.15, ch = V.encre !== NUIT;                        // mention : change d'encre quand le fond change
  mention.style.color = ch && (t < m1 || t > m2) ? '#fff' : NUIT;
  mention.style.opacity = ch ? Math.min(1, Math.abs(t - m1) / .14, Math.abs(t - m2) / .14) : 1;
};
document.fonts.ready.then(() => seek(0));
