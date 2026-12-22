/* Petite Truffe : cadrage du logo final et 5 pictogrammes de la même famille.
   Le logo n'est jamais redessiné : on affiche marque/icone.svg, agrandi. Son disque a un rayon de 368 px
   (sur 1080) ; disque(px) donne l'image dont le disque mesure `px` de rayon, centrée dans son parent.
   Pictogrammes (affichés à 92 % pour laisser de l’air), dans le repère 100 x 100 du logo (disque de rayon 46 centré en 50,50) :
   formes pleines bleu nuit, traits de 6 à bouts ronds, un seul reflet blanc incliné de -14 degrés. */
const N = '#1B2A4A', R = '#E8A0B4', B = '#FFFFFF';
const NEZ = 'M0,-22 C20,-22 34,-17 34,-4 C34,8 14,22 0,22 C-14,22 -34,8 -34,-4 C-34,-17 -20,-22 0,-22 Z'; // tracé du logo
const nez = (x, y, s, c = N) => `<path transform="translate(${x} ${y}) scale(${s})" fill="${c}" d="${NEZ}"/>`;
const trait = (d, c = N, l = 6) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${l}" stroke-linecap="round" stroke-linejoin="round"/>`;
const plein = (d, c = N) => `<path d="${d}" fill="${c}"/>`;
const reflet = (x, y, s = 1) => `<ellipse cx="${x}" cy="${y}" rx="${6 * s}" ry="${2.8 * s}" fill="${B}" transform="rotate(-14 ${x} ${y})"/>`;

const SIGNES = {
  // la marche à suivre : trois étapes, trois truffes
  comment: plein('M33,20 H67 a11,11 0 0 1 11,11 V69 a11,11 0 0 1 -11,11 H33 a11,11 0 0 1 -11,-11 V31 a11,11 0 0 1 11,-11 Z') +
    [38.5, 53, 67.5].map((y, i) => nez(36, y, .2, R) + trait(`M50,${y} H${[67.5, 67.5, 60][i]}`, R)).join('') + reflet(32.5, 27.2, .75),
  // le mug qui porte la truffe et le sourire
  modeles: trait('M68,39 H71 A9,9 0 0 1 80,48 V51 A9,9 0 0 1 71,60 H68') +
    plein('M25,27 H64 a4,4 0 0 1 4,4 V62 a12,12 0 0 1 -12,12 H33 a12,12 0 0 1 -12,-12 V31 a4,4 0 0 1 4,-4 Z') +
    nez(44.5, 45, .36, R) + trait('M44.5,52 V56 C43.4,62.5 35,63.5 31.5,57.6 M44.5,56 C45.6,62.5 54,63.5 57.5,57.6', R, 3.6) + reflet(30, 33.2, .7),
  // l'horloge à oreilles
  delais: `<path d="M26.5,55 L27.3,21.5 L47,33 Z M73.5,55 L72.7,21.5 L53,33 Z" fill="${N}" stroke="${N}" stroke-width="5" stroke-linejoin="round"/>` +
    `<circle cx="50" cy="54" r="26" fill="${N}"/><circle cx="50" cy="55.5" r="17.5" fill="${R}"/>` + trait('M50,46 V56.5 L57,60.5', N, 5.5) + reflet(33.4, 33.2, .7),
  // l'appareil photo ; le reflet du logo est dans l'objectif
  photo: plein('M30,32 H35 L38.6,26 a4,4 0 0 1 3.4,-2 H58 a4,4 0 0 1 3.4,2 L65,32 H70 a9,9 0 0 1 9,9 V64 a9,9 0 0 1 -9,9 H30 a9,9 0 0 1 -9,-9 V41 a9,9 0 0 1 9,-9 Z') +
    `<circle cx="50" cy="51.5" r="15.5" fill="${R}"/><circle cx="50" cy="51.5" r="10" fill="${N}"/>` + reflet(46.8, 47.6, .7),
  // la bulle ; le point de la question est une truffe
  questions: plein('M33,22 H67 a12,12 0 0 1 12,12 V55 a12,12 0 0 1 -12,12 H51 L39,77.4 a2.4,2.4 0 0 1 -4,-1.8 V67 H33 a12,12 0 0 1 -12,-12 V34 a12,12 0 0 1 12,-12 Z') +
    trait('M41.5,36 C41.5,25.4 58.5,25.4 58.5,35 C58.5,41.4 50,41 50,46.8', R) + nez(50, 58.6, .2, R) + reflet(30.5, 29.5, .8),
};
const disque = px => { const t = 1080 * px / 368; return `<img src="../../../marque/icone.svg" style="position:absolute;left:50%;top:50%;width:${t}px;height:${t}px;max-width:none;transform:translate(-50%,-50%)">`; };
const picto = (nom, px) => { const t = 100 * px / 46; return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" style="position:absolute;left:50%;top:50%;width:${t}px;height:${t}px;transform:translate(-50%,-50%);overflow:visible"><circle cx="50" cy="50" r="46" fill="${R}"/><g transform="translate(50 50) scale(.92) translate(-50 -50)">${SIGNES[nom]}</g></svg>`; };
