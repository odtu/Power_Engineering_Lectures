// Converts the remark.js decks of github.com/ozank/ozank.github.io to PowerLab decks.
//   node convert.mjs <path to a clone of ozank.github.io> [--force] [deck name filter]
// The generated index.html files are meant to be edited by hand afterwards, so existing decks are skipped unless --force is given.
import fs from 'fs';
import path from 'path';
import http from 'http';
import crypto from 'crypto';
import { fileURLToPath } from 'url';
import MarkdownIt from 'markdown-it';
import puppeteer from 'puppeteer-core';
import { COURSES } from './courses.mjs';
import { buildSlides } from './layout.mjs';

const args = process.argv.slice(2);
const force = args.includes('--force');
const [SRC, filter] = args.filter((a) => !a.startsWith('--'));
const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.dirname(HERE);
const PRES = path.join(SRC, 'presentations');
const SITE = 'https://keysan.me/presentations/';
const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const remote = JSON.parse(fs.readFileSync(path.join(HERE, 'remote_images.json'), 'utf8')); // url -> { src, w, h } or null when it is gone
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const strip = (s) => s.replace(/^<--[ \t]*$/gm, '<!--').replace(/<!--[\s\S]*?-->/g, '');
const slug = (s) => s.toLowerCase().replace(/&/g, ' ').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

// ---------- lecture lists ----------
const decks = new Map(); // source name -> { course, dir, title }
for (const c of COURSES) {
  c.lists = [];
  let heading = '';
  const seen = new Set();
  for (const line of strip(fs.readFileSync(path.join(SRC, c.id.toLowerCase() + '.md'), 'utf8')).split(/\r?\n/)) {
    const hd = /^#+\s*(.*?):?\s*$/.exec(line);
    if (hd) { heading = hd[1]; continue; }
    const m = /^-\s*Week#(\d+)[^[]*\[([^\]]+)\]\((?:https?:\/\/keysan\.me)?\/?presentations\/(\w+)\.html\)/.exec(line);
    if (!m || seen.has(m[3])) continue;
    seen.add(m[3]);
    if (!c.lists.length || c.lists.at(-1).heading !== heading) c.lists.push({ heading, items: [] });
    c.lists.at(-1).items.push({ week: +m[1], title: m[2].trim(), src: m[3] });
  }
}
// a deck lives in the course its file name says, unless only another course lists it
for (const c of COURSES) for (const l of c.lists) for (const it of l.items) {
  const home = COURSES.find((k) => it.src.startsWith(k.id.toLowerCase()));
  const own = home.lists.some((x) => x.items.some((y) => y.src === it.src));
  if (own ? home === c : !decks.has(it.src)) { c.n = (c.n || 0) + 1; decks.set(it.src, { course: c, dir: String(c.n).padStart(2, '0') + '-' + slug(it.title), title: it.title }); }
}

// ---------- links and images ----------
function link(u) {
  u = u.trim();
  let m;
  if ((m = /(?:^|\/)interactive\/(\w+\.html)(.*)$/.exec(u)) && (!/^https?:/.test(u) || /keysan\.me/.test(u))) return '../../shared/interactive/' + m[1] + m[2];
  if ((m = /^(?:https?:\/\/(?:www\.)?keysan\.me\/presentations\/|\.?\/?(?:presentations\/)?)(ee\d+_\w+)\.html(#.*)?$/.exec(u)) && decks.has(m[1])) {
    const d = decks.get(m[1]);
    return '../../' + d.course.id + '/' + d.dir + '/';
  }
  if (/^(https?:|mailto:|#|\/\/)/.test(u)) return u.replace(/^http:\/\/(www\.)?keysan\.me/, 'https://keysan.me');
  return new URL(u, SITE).href;
}
const imgOut = {}; // course -> { byHash, names }
function image(u, course) {
  u = u.replace(/\s*\n\s*/g, '').trim();
  if (/^(https?:)?\/\//.test(u)) {
    const r = remote[u.replace(/&amp;/g, '&')];
    const host = new URL(u, 'https://x').hostname.replace(/^www\./, '');
    return r ? { src: r.src, w: r.w, h: r.h, credit: host, href: u } : { gone: true, credit: host, href: u };
  }
  const file = path.join(PRES, decodeURI(u.replace(/^\//, '../')));
  if (!fs.existsSync(file)) return { gone: true, credit: path.basename(file), href: new URL(u, SITE).href };
  const o = (imgOut[course] ??= { byHash: {}, names: {} });
  const buf = fs.readFileSync(file);
  const hash = crypto.createHash('md5').update(buf).digest('hex');
  if (!o.byHash[hash]) {
    let name = path.basename(file).replace(/\s+/g, '_');
    if (o.names[name.toLowerCase()]) name = path.basename(path.dirname(file)) + '_' + name;
    o.names[name.toLowerCase()] = 1;
    o.byHash[hash] = name;
    fs.mkdirSync(path.join(ROOT, course, 'img'), { recursive: true });
    fs.writeFileSync(path.join(ROOT, course, 'img', name), buf);
  }
  return { src: '../img/' + encodeURIComponent(o.byHash[hash]) };
}

// ---------- markdown ----------
const md = new MarkdownIt({ html: true, linkify: false });
const unesc = (s) => s.replace(/\\([\\`*{}[\]()#$+\-.!_>])/g, '$1'); // what remark's markdown does before MathJax sees the text
function toHtml(src) {
  const tex = [];
  const hold = (t, d) => {
    t = t.trim().replace(/^(\\quad|\\;|\\,|\s)+/, '').replace(/(\\quad|\\;|\\,|\s)+$/, '').trim();
    tex.push(t ? `<span class="tex${d ? ' d' : ''}">${esc(t)}</span>` : '');
    return `\uE000${tex.length - 1}\uE001`;
  };
  if (/^ {4,}[-*] /m.test(src) && !/^ {0,3}[-*] /m.test(src)) src = src.replace(/^ {4,}(?=[-*] )/gm, ''); // a nested list cut off from its parent by "--"
  src = src.replace(/\u00a0/g, ' ')
    .replace(/`\\\(([\s\S]*?)\\\)`/g, (m, t) => hold(t))
    .replace(/\\\\\(([\s\S]*?)\\\\\)/g, (m, t) => hold(unesc(t)))
    .replace(/\\\\\[([\s\S]*?)\\\\\]/g, (m, t) => hold(unesc(t), true))
    .replace(/\$\$([\s\S]*?)\$\$/g, (m, t) => hold(unesc(t), true))
    .replace(/<style[\s\S]*?<\/style>/gi, '')
    .replace(/<table[\s\S]*?<\/table>/gi, (m) => '\n\n' + m.replace(/\n\s*/g, ' ') + '\n\n')
    .replace(/<(img|iframe)\b[^>]*>/gi, (m) => m.replace(/(src\s*=\s*)(["'])([\s\S]*?)\2/i, (x, a, q, u) => a + q + u.replace(/\s*\n\s*/g, '').trim() + q).replace(/\s*\n\s*/g, ' '))
    .replace(/^[ \t]*<\/?h[1-6]>[ \t]*$/gim, '')
    .replace(/^([ \t]*(?:<(?:img|iframe)\b[^>]*>(?:[ \t]*<\/iframe>)?[ \t]*)+)$/gim, '\n$1\n') // a line with only figures stands alone
    .replace(/^#+[ \t]*(?=<(table|img|iframe)|$)/gm, '')
    .replace(/^([ \t]*(?:[-*][ \t]+)?#{1,6})(?=[^#\s])/gm, '$1 ')
    .replace(/(^|\s)-{1,2}>(?=\s|$)/gm, '$1→')
    .replace(/(^|\s)={1,2}>(?=\s|$)/gm, '$1⇒');
  return md.render(src).replace(/\uE000(\d+)\uE001/g, (m, i) => tex[+i]);
}

// typing slips in the original markdown that would show up as raw markup
const TYPOS = [
  ['HMS_Queen_Elizabeth_(R08)', 'HMS_Queen_Elizabeth_(R08))'],
  ['**Reading material for curious students: **', '**Reading material for curious students:**'],
  ['transfer+function+(1)%2F(3*(s%5E2%2B2*s%2B1))', 'transfer+function+%281%29%2F%283*%28s%5E2%2B2*s%2B1%29%29)'],
];
function parse(name) {
  const d = decks.get(name);
  const raw = fs.readFileSync(path.join(PRES, name + '.html'), 'utf8').replace(/\r/g, '');
  let text = strip(/<textarea id="source">([\s\S]*?)<\/textarea>/.exec(raw)[1]);
  text = TYPOS.reduce((t, [a, b]) => t.replace(a, b), text);
  const parts = text.split(/^[ \t]*-{3,}[ \t]*$/m).slice(1); // the first part is the title slide
  const media = {};
  const slides = parts.map((p) => {
    p = p.replace(/^class:.*$/gm, '').replace(/^.*You can download this presentation from.*$/gim, '');
    const chunks = p.split(/^--[ \t]*$/m);
    return chunks.map((c, i) => {
      for (const m of c.matchAll(/<img[^>]*?src\s*=\s*["']([^"']+)["']|!\[[^\]]*\]\(([^)\s]+)/gi)) { const u = m[1] || m[2]; media[u.replace(/\s*\n\s*/g, '').trim()] = image(u, d.course.id); }
      return { html: toHtml(c), glue: i > 0 && /^\n?[ \t]*\S/.test(c) && /\S[ \t]*\n?$/.test(chunks[i - 1]) };
    });
  }).filter((cs) => cs.some((c) => c.html.trim()));
  // rewrite links here, so that the page only has to deal with layout
  for (const s of slides) for (const c of s) c.html = c.html.replace(/(<a\b[^>]*?\bhref=")([^"]*)(")/g, (m, a, u, z) => a + link(u.replace(/&amp;/g, '&')).replace(/&/g, '&amp;') + z + ' target="_blank" rel="noopener"');
  const frames = {};
  for (const s of slides) for (const c of s) for (const m of c.html.matchAll(/<iframe[^>]*?src="([^"]+)"/g)) frames[m[1]] = link(m[1].replace(/&amp;/g, '&'));
  return { name, topic: d.title, slides, media, frames };
}

// ---------- pages ----------
const FONTS = (x) => x.replace(/<link href="https:\/\/fonts\.googleapis[^>]*>\n?/g, '').replace(/'Yanone Kaffeesatz',sans-serif/g, '"Calibri Light",Calibri,Carlito,"Segoe UI",sans-serif');
function deckHtml(d, name, body, total) {
  const c = d.course;
  return `<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(d.title)} — ${c.id}</title>
<link rel="icon" href="../../shared/img/odtu_emblem.svg">
<link rel="stylesheet" href="../../shared/katex/katex.min.css">
<link rel="stylesheet" href="../../shared/deck.css">
</head>
<body data-course="${c.id}" data-cname="${esc(c.name)}" data-topic="${esc(d.title)}" data-by="Ozan Keysan">
<div id="deck">

<section class="slide title-slide no-chrome" data-title="Title">
  <div class="tlogos"><img class="odtu" src="../../shared/img/odtu_logo.svg" alt="ODTÜ — Middle East Technical University"><img class="pl" src="../../shared/img/powerlab_logo.png" alt="METU PowerLab"></div>
  <div class="tcenter">
    <div class="course">${c.id}</div>
    <div class="cname">${esc(c.name)}</div>
    <div class="topic">${esc(d.title)}</div>
    <div class="by">Ozan Keysan</div>
  </div>
  <div class="tfoot"><span>Department of Electrical and Electronics Engineering · METU PowerLab</span><span><a href="https://keysan.me/${c.id.toLowerCase()}">keysan.me/${c.id.toLowerCase()}</a></span></div>
</section>

${body}

<section class="slide title-slide no-chrome" data-title="Source">
  <div class="tlogos"><img class="odtu" src="../../shared/img/odtu_logo.svg" alt="ODTÜ — Middle East Technical University"><img class="pl" src="../../shared/img/powerlab_logo.png" alt="METU PowerLab"></div>
  <div class="tcenter">
    <div class="cname">${c.id} · ${esc(d.title)}</div>
    <div class="sub">Lecture content by Ozan Keysan · original slides: <a href="${SITE}${name}.html">keysan.me/presentations/${name}.html</a></div>
    <div class="sub">All lectures of this course: <a href="../">${c.id} ${esc(c.name)}</a></div>
  </div>
  <div class="tfoot"><span>Department of Electrical and Electronics Engineering · METU PowerLab</span><span></span></div>
</section>

</div>
<script src="../../shared/katex/katex.min.js"></script>
<script src="../../shared/js/deck.js"></script>
</body>
</html>
`;
}

// ---------- run ----------
const todo = [...decks.keys()].filter((n) => !filter || n.includes(filter)).filter((n) => {
  const d = decks.get(n);
  return force || !fs.existsSync(path.join(ROOT, d.course.id, d.dir, 'index.html'));
});
const all = todo.map(parse);
fs.mkdirSync(path.join(ROOT, 'shared/interactive'), { recursive: true });
for (const f of fs.readdirSync(path.join(PRES, 'interactive'))) if (f.endsWith('.html')) fs.writeFileSync(path.join(ROOT, 'shared/interactive', f), FONTS(fs.readFileSync(path.join(PRES, 'interactive', f), 'utf8')));

const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.gif': 'image/gif', '.webp': 'image/webp', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => {
  const p = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]));
  if (q.url === '/__blank/a/b/') { r.setHeader('content-type', 'text/html'); return r.end('<!doctype html><html data-theme="light"><head><link rel="stylesheet" href="/shared/katex/katex.min.css"><link rel="stylesheet" href="/shared/deck.css"></head><body><div id="deck"></div><script src="/shared/katex/katex.min.js"></script></body></html>'); }
  if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.statusCode = 404; return r.end(); }
  r.setHeader('content-type', types[path.extname(p).toLowerCase()] || 'application/octet-stream');
  fs.createReadStream(p).pipe(r);
}).listen(0);
await new Promise((r) => srv.on('listening', r));
const url = 'http://localhost:' + srv.address().port;
const browser = await puppeteer.launch({ executablePath: CHROME, headless: true });
const report = [];
let next = 0;
await Promise.all(Array.from({ length: Math.min(8, all.length) }, async () => {
  const page = await browser.newPage();
  await page.setViewport({ width: 1600, height: 900 });
  await page.goto(url + '/__blank/a/b/', { waitUntil: 'load' });
  while (next < all.length) {
    const p = all[next++], d = decks.get(p.name);
    try {
      const r = await page.evaluate(buildSlides, { ...p, root: '/' + d.course.id + '/x/' });
      const dir = path.join(ROOT, d.course.id, d.dir);
      fs.mkdirSync(dir, { recursive: true });
      fs.writeFileSync(path.join(dir, 'index.html'), deckHtml(d, p.name, r.html, r.count));
      report.push({ deck: d.course.id + '/' + d.dir, slides: r.count, warn: r.warn });
    } catch (e) { report.push({ deck: p.name, slides: 0, warn: ['FAILED ' + e.message] }); }
  }
}));
await browser.close();
srv.close();
report.sort((a, b) => a.deck.localeCompare(b.deck));
fs.mkdirSync(path.join(HERE, 'out'), { recursive: true });
fs.writeFileSync(path.join(HERE, 'out/convert_report.json'), JSON.stringify(report, null, 1));
fs.writeFileSync(path.join(HERE, 'decks.json'), JSON.stringify({ courses: COURSES, decks: Object.fromEntries([...decks].map(([k, d]) => [k, { course: d.course.id, dir: d.dir, title: d.title }])) }, null, 1));
console.log(`${report.length} decks, ${report.reduce((a, r) => a + r.slides, 0)} slides`);
for (const r of report) for (const w of r.warn) console.log('  ' + r.deck + ': ' + w);
