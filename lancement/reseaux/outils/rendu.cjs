#!/usr/bin/env node
/* Petite Truffe, réseaux : page HTML -> images ou vidéo (Playwright + ffmpeg).
   Images : node rendu.cjs images page.html dossier_sortie [filtre]
            exporte chaque .visuel[data-nom] en JPG (attribut data-png pour un PNG).
   Vidéo  : node rendu.cjs video page.html sortie.mp4 [--images 0,1.5,3]
            (--images : seulement ces instants, en JPG, pour contrôler)
            La page (1080 x 1920) définit window.DUREE (secondes) et window.seek(t), qui dessine l'image
            à l'instant t, sans animation CSS ni minuterie. 30 images/s, H.264, piste audio silencieuse
            (le son se choisit dans l'application). */
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const [mode, page, sortie, ...reste] = process.argv.slice(2);
const url = 'file://' + path.resolve(page);
const IPS = 30, N = 3;

async function pret(p) {
  await p.goto(url);
  await p.evaluate(async () => {
    await document.fonts.ready;
    await Promise.all([...document.images].map(i => i.decode().catch(() => { throw new Error('image absente : ' + i.src); })));
  });
}

async function images(nav) {
  const p = await nav.newPage({ viewport: { width: 1200, height: 2000 } });
  await pret(p);
  fs.mkdirSync(sortie, { recursive: true });
  for (const v of await p.$$('.visuel[data-nom]')) {
    const nom = await v.getAttribute('data-nom');
    const png = (await v.getAttribute('data-png')) !== null;
    if (reste[0] && !nom.includes(reste[0])) continue;
    const hors = await v.evaluate(e => {
      const r = e.getBoundingClientRect();
      return [...e.querySelectorAll('h1,h2,h3,p,li,.titre,.main,.mention')].filter(x => {
        const b = x.getBoundingClientRect();
        return b.width && (b.left < r.left || b.right > r.right + 1 || b.top < r.top || b.bottom > r.bottom + 1);
      }).map(x => x.textContent.trim().slice(0, 40));
    });
    const options = png ? {} : { type: 'jpeg', quality: 92 };
    await v.screenshot({ path: path.join(sortie, nom + (png ? '.png' : '.jpg')), ...options });
    console.log(nom, hors.length ? 'TEXTE HORS CADRE : ' + hors.join(' | ') : 'ok');
  }
}

async function video(nav) {
  const capture = async (p, t) => {
    await p.evaluate(x => window.seek(x), t);
    return p.screenshot({ type: 'jpeg', quality: 93 });
  };
  const ouvrir = async () => {
    const p = await nav.newPage({ viewport: { width: 1080, height: 1920 } });
    await pret(p);
    return p;
  };
  fs.mkdirSync(path.dirname(path.resolve(sortie)), { recursive: true });
  const i = reste.indexOf('--images');
  if (i >= 0) {
    const p = await ouvrir();
    for (const t of reste[i + 1].split(',')) {
      const f = sortie.replace(/\.mp4$/, '') + '-t' + t + '.jpg';
      fs.writeFileSync(f, await capture(p, Number(t)));
      console.log(f);
    }
    return;
  }
  const pages = await Promise.all(Array.from({ length: N }, ouvrir));
  const duree = await pages[0].evaluate(() => window.DUREE);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error',
    '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', String(IPS), '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', sortie], { stdio: ['pipe', 'inherit', 'inherit'] });
  const total = Math.round(duree * IPS);
  for (let f = 0; f < total; f += N) {
    const lot = await Promise.all(pages.slice(0, Math.min(N, total - f)).map((p, k) => capture(p, (f + k) / IPS)));
    for (const b of lot) if (!ff.stdin.write(b)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end();
  await new Promise((ok, ko) => ff.on('close', c => (c ? ko(new Error('ffmpeg ' + c)) : ok())));
  console.log(sortie, duree + ' s', (fs.statSync(sortie).size / 1e6).toFixed(1) + ' Mo');
}

(async () => {
  const nav = await chromium.launch();
  await (mode === 'video' ? video(nav) : images(nav));
  await nav.close();
})().catch(e => { console.error(e.message); process.exit(1); });
