// Opens every deck from disk, walks through all slides with all steps shown, and reports text that leaves the slide,
// broken images and math errors.   node check.mjs [filter] [--shots]   (--shots also saves thumbnails to tools/out)
import fs from 'fs';
import path from 'path';
import { fileURLToPath, pathToFileURL } from 'url';
import puppeteer from 'puppeteer-core';
const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.dirname(HERE);
const args = process.argv.slice(2), shots = args.includes('--shots'), dark = args.includes('--dark'), filter = args.find((a) => !a.startsWith('--')) || '';
const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const decks = fs.readdirSync(ROOT).filter((d) => /^EE\d+$/.test(d)).flatMap((c) => fs.readdirSync(path.join(ROOT, c)).filter((d) => fs.existsSync(path.join(ROOT, c, d, 'index.html'))).map((d) => c + '/' + d)).filter((d) => d.includes(filter));
const res = [];
let next = 0, count = 0;
await Promise.all(Array.from({ length: Math.min(8, decks.length) }, async () => {
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: true, args: ['--allow-file-access-from-files'] }); // one browser each: only the front tab paints
  const page = (await browser.pages())[0];
  await page.setRequestInterception(true);
  page.on('request', (r) => (r.resourceType() === 'document' && /^https?:/.test(r.url()) ? r.abort() : r.continue())); // no videos
  await page.setViewport({ width: 480, height: 270, deviceScaleFactor: 1 });
  let errs = [];
  page.on('pageerror', (e) => errs.push('script: ' + e.message));
  while (next < decks.length) {
    const d = decks[next++];
    errs = [];
    await page.goto(pathToFileURL(path.join(ROOT, d, 'index.html')).href + '?static' + (dark ? '&theme=dark' : ''), { waitUntil: 'domcontentloaded', timeout: 20000 }).catch((e) => errs.push('load: ' + e.message));
    const n = await page.evaluate(() => window.deck.count);
    count += n;
    if (shots) fs.mkdirSync(path.join(HERE, 'out/shots', d), { recursive: true });
    for (let i = 0; i < n; i++) {
      const bad = await page.evaluate(async (i) => {
        window.deck.go(i, 99);
        const s = document.querySelectorAll('.slide')[i], k = s.getBoundingClientRect().width / 1600, out = [];
        s.querySelectorAll('iframe').forEach((f) => { if (/^https?:/.test(f.dataset.src)) f.removeAttribute('src'); });
        const lim = s.querySelector('.sf') ? s.querySelector('.sf').getBoundingClientRect().top + 2 * k : 1e9, r0 = s.getBoundingClientRect();
        s.querySelectorAll('.txt > *, .fig, .embed, h2, .tcenter').forEach((e) => {
          const r = e.getBoundingClientRect();
          if (r.bottom > lim) out.push('below the slide: ' + e.tagName + ' ' + e.textContent.trim().slice(0, 40) + ' +' + Math.round((r.bottom - lim) / k));
          if (r.right > r0.right - 30 * k) out.push('too wide: ' + e.tagName + ' ' + e.textContent.trim().slice(0, 40));
        });
        s.querySelectorAll('.katex-html .base').forEach((e) => { const r = e.getBoundingClientRect(), p = (e.closest('.txt') || s).getBoundingClientRect(); if (r.right > p.right + 6 * k) out.push('formula too wide: ' + e.textContent.slice(0, 40)); });
        const b = s.querySelector('.body');
        if (b) { const t = [...b.children].map((e) => [e, e.getBoundingClientRect()]); if (t.length === 2 && b.classList.contains('l-stack')) { if (t[0][1].bottom > t[1][1].top + 2) out.push('overlap'); if (t.some((x) => x[1].height < 60 * k && x[0].classList.contains('med'))) out.push('figure squeezed'); } }
        if (s.querySelector('.katex-error')) out.push('math error');
        await Promise.all([...s.querySelectorAll('img')].map((m) => m.complete ? 0 : new Promise((r) => { m.onload = m.onerror = r; setTimeout(r, 2500); })));
        s.querySelectorAll('.fig.gone').forEach((f) => { if (/did not load/.test(f.textContent)) out.push('web image did not load: ' + (f.querySelector('a') || {}).href); });
        s.querySelectorAll('.fig img').forEach((m) => { const r = m.getBoundingClientRect(); if (!m.complete) out.push('web image slow: ' + m.getAttribute('src').slice(0, 120)); else if (!m.naturalWidth) out.push((/^https?:/.test(m.getAttribute('src')) ? 'web image did not load: ' : 'BROKEN IMAGE: ') + m.getAttribute('src').slice(0, 120)); else if (r.width < 90 * k || r.height < 50 * k) out.push('tiny figure ' + Math.round(r.width / k) + 'x' + Math.round(r.height / k)); });
        return out;
      }, i);
      if (bad.length) res.push({ deck: d, slide: i + 1, bad });
      if (shots) await page.screenshot({ path: path.join(HERE, 'out/shots', d, String(i + 1).padStart(3, '0') + '.jpg'), type: 'jpeg', quality: 70 });
    }
    if (errs.length) res.push({ deck: d, slide: 0, bad: errs });
  }
  await browser.close();
}));
res.sort((a, b) => a.deck.localeCompare(b.deck) || a.slide - b.slide);
fs.mkdirSync(path.join(HERE, 'out'), { recursive: true });
fs.writeFileSync(path.join(HERE, 'out/check.json'), JSON.stringify(res, null, 1));
const kinds = {};
for (const r of res) for (const b of r.bad) { const k = b.split(':')[0].replace(/ [\d+x]+$/, ''); kinds[k] = (kinds[k] || 0) + 1; }
console.log(`${decks.length} decks, ${count} slides checked`, kinds);
