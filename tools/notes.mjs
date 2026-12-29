// Puts the explanations of <lecture>/notes.md into its slides, as <aside class="notes">. Run it again after editing a notes.md.
//   node notes.mjs [filter]
// notes.md: "## 12. Slide title" starts the notes of slide 12; below it markdown, formulas between $ signs ($$ for a line of its own).
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import MarkdownIt from 'markdown-it';
import katex from 'katex';
const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url))), filter = process.argv[2] || '';
const md = new MarkdownIt({ html: false, typographer: false });
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
let total = 0, problems = 0;
const bad = (m) => { problems++; console.log('  ' + m); };
for (const c of fs.readdirSync(ROOT).filter((d) => /^EE\d+$/.test(d))) for (const d of fs.readdirSync(path.join(ROOT, c))) {
  const dir = path.join(ROOT, c, d), src = path.join(dir, 'notes.md'), name = c + '/' + d;
  if (!name.includes(filter) || !fs.existsSync(path.join(dir, 'index.html'))) continue;
  if (!fs.existsSync(src)) { if (filter) bad(name + ': no notes.md'); continue; }
  const file = path.join(dir, 'index.html');
  const slides = fs.readFileSync(file, 'utf8').replace(/\n  <aside class="notes">[\s\S]*?<\/aside>/g, '').split(/(?=<section class="slide)/);
  const notes = new Map();
  for (const part of fs.readFileSync(src, 'utf8').replace(/\r/g, '').split(/^(?=## \d+\.)/m)) {
    const m = /^## (\d+)\.[ \t]*(.*)\n([\s\S]*)$/.exec(part);
    if (m) notes.set(+m[1], [m[2].trim(), m[3].trim()]);
  }
  for (const [n, [title, text]] of notes) {
    if (!slides[n]) { bad(`${name}: there is no slide ${n}`); continue; }
    const real = unesc(/data-title="([^"]*)"/.exec(slides[n])[1]);
    if (real !== title) bad(`${name}: slide ${n} is "${real}", the notes say "${title}"`);
    const tex = [];
    const hold = (t, big) => {
      try { katex.renderToString(t, { displayMode: big, strict: false }); } catch (e) { bad(`${name}#${n}: ${e.message.slice(0, 120)}`); }
      tex.push(`<span class="tex${big ? ' d' : ''}">${esc(t.trim())}</span>`);
      return `\uE000${tex.length - 1}\uE001`;
    };
    const html = md.render(text.replace(/\$\$([\s\S]+?)\$\$/g, (x, t) => hold(t, true)).replace(/(?<!\\)\$([^$\n]+?)\$/g, (x, t) => hold(t, false)).replace(/\\\$/g, '$'))
      .replace(/\uE000(\d+)\uE001/g, (x, i) => tex[+i]).trim().replace(/\n+/g, '\n    ');
    slides[n] = slides[n].replace(/\n<\/section>/, () => `\n  <aside class="notes">\n    ${html}\n  </aside>\n</section>`);
    total++;
  }
  const missing = slides.slice(1).map((s, i) => i + 1).filter((n) => !notes.has(n) && !/title-slide/.test(slides[n]));
  if (missing.length) bad(`${name}: no notes for slides ${missing.join(', ')}`);
  fs.writeFileSync(file, slides.join(''));
}
console.log(`${total} slide notes placed, ${problems} problems`);
