// Régénère les captures de la maquette : node captures.js (depuis n'importe quel dossier).
// Mobile 390 px et ordinateur 1440 px, pleine page, deviceScaleFactor 1.
// Signale aussi les éléments qui dépassent à droite de l'écran.
const { chromium } = require('playwright');
const path = require('path');

const dossier = __dirname;
const pages = [['index.html', 'accueil'], ['produit.html', 'produit']];
const formats = [['mobile', 390, 844], ['ordinateur', 1440, 900]];

(async () => {
  const navigateur = await chromium.launch();
  for (const [fichier, nom] of pages) {
    for (const [format, largeur, hauteur] of formats) {
      const contexte = await navigateur.newContext({ viewport: { width: largeur, height: hauteur }, deviceScaleFactor: 1 });
      const page = await contexte.newPage();
      await page.goto('file://' + path.join(dossier, fichier), { waitUntil: 'load' });
      await page.evaluate(() => document.fonts.ready);
      const debords = await page.evaluate(() => {
        const l = document.documentElement.clientWidth;
        const res = [];
        document.querySelectorAll('body *').forEach(e => {
          const r = e.getBoundingClientRect();
          if (r.width > 0 && (r.right > l + 0.5 || r.left < -0.5)) {
            res.push(e.tagName.toLowerCase() + (e.className ? '.' + String(e.className).split(' ').join('.') : '') + ' ' + Math.round(r.left) + '→' + Math.round(r.right));
          }
        });
        return { scrollWidth: document.documentElement.scrollWidth, largeur: l, elements: res.slice(0, 15) };
      });
      const polices = await page.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + ' ' + f.weight));
      const sortie = path.join(dossier, 'captures', `${nom}-${format}.png`);
      await page.screenshot({ path: sortie, fullPage: true });
      console.log(sortie, JSON.stringify(debords), 'polices:', polices.join(', '));
      await contexte.close();
    }
  }
  await navigateur.close();
})();
