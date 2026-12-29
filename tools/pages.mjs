// Writes the home page, the five course pages and the lecture tables of README.md from tools/out/decks.json (made by convert.mjs).
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.dirname(HERE);
const { courses, decks } = JSON.parse(fs.readFileSync(path.join(HERE, 'decks.json'), 'utf8'));
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const PAGES = 'https://odtu.github.io/Power_Engineering_Lectures/';
const slides = (d) => (fs.readFileSync(path.join(ROOT, d.course, d.dir, 'index.html'), 'utf8').match(/<section class="slide/g) || []).length;

const CSS = `
:root{ --paper:#fff; --ink:#111; --ink2:#333; --muted:#6b6b6b; --line:#d6d6d6; --soft:#f5f5f5; --accent:#cf0a2c;
  --font:Calibri, Carlito, "Segoe UI", system-ui, -apple-system, Roboto, Arial, sans-serif; --font-d:"Calibri Light", Calibri, Carlito, "Segoe UI", system-ui, sans-serif; color-scheme:light }
@media (prefers-color-scheme: dark){ :root{ --paper:#141414; --ink:#f2f2f2; --ink2:#d2d2d2; --muted:#9a9a9a; --line:#363636; --soft:#1f1f1f; --accent:#ff4d63; color-scheme:dark } .logos{ background:#fff; border-radius:8px; padding:6px 12px } }
*{ box-sizing:border-box }
body{ margin:0; background:var(--paper); color:var(--ink); font-family:var(--font); line-height:1.4 }
main{ max-width:1000px; margin:0 auto; padding:32px 16px 48px }
.logos{ display:flex; justify-content:space-between; align-items:center; gap:16px }
.logos .odtu{ height:52px; max-width:60% } .logos .pl{ height:32px; max-width:35% }
header{ margin:44px 0 32px }
.back{ color:var(--muted); font-size:17px }
.course{ font:300 clamp(36px,7vw,56px)/1.05 var(--font-d); margin:0 }
.cname{ font-weight:700; font-size:clamp(20px,3.4vw,28px); margin-top:8px }
.lead{ font-size:19px; color:var(--ink2); margin:14px 0 0; max-width:46em }
h2{ font:700 22px/1.2 var(--font); margin:34px 0 6px }
ol,ul{ list-style:none; margin:0; padding:0 }
.row{ display:grid; grid-template-columns:84px 1fr auto; gap:4px 18px; align-items:baseline; padding:13px 8px; border-bottom:1px solid var(--line); text-decoration:none; color:inherit }
.row:hover{ background:var(--soft) } .row:hover .t{ color:var(--accent) }
.w,.c{ color:var(--muted); font-size:16px; white-space:nowrap } .t{ font-size:21px }
.card{ display:grid; grid-template-columns:130px 1fr; gap:4px 18px; padding:20px 8px; border-bottom:1px solid var(--line); text-decoration:none; color:inherit }
.card:hover{ background:var(--soft) } .card .id{ font:300 36px/1 var(--font-d); color:var(--accent) } .card b{ font-size:23px }
.card p{ grid-column:2; margin:0; color:var(--ink2); font-size:17px } .card .c{ grid-column:2 }
a:focus-visible{ outline:3px solid var(--accent); outline-offset:2px }
footer{ margin-top:36px; color:var(--muted); font-size:15px } footer a, .back a{ color:inherit }
@media (max-width:560px){ .row{ grid-template-columns:1fr } .card{ grid-template-columns:1fr } .card p,.card .c{ grid-column:1 } }`;
const page = (title, up, head, body) => `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title}</title>
<link rel="icon" href="${up}shared/img/odtu_emblem.svg">
<style>${CSS}
</style>
</head>
<body>
<main>
  <div class="logos"><img class="odtu" src="${up}shared/img/odtu_logo.svg" alt="ODTÜ — Middle East Technical University"><img class="pl" src="${up}shared/img/powerlab_logo.png" alt="METU PowerLab"></div>
  <header>
${head}
  </header>
${body}
  <footer>Lecture content by <a href="https://keysan.me">Ozan Keysan</a> · Department of Electrical and Electronics Engineering · METU PowerLab · <a href="https://github.com/odtu/Power_Engineering_Lectures">Source on GitHub</a></footer>
</main>
</body>
</html>
`;
const plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
let md = '';
const cards = [];
for (const c of courses) {
  const main = c.lists[0].items, more = c.lists.slice(1).flatMap((l) => l.items);
  const rows = (items) => '  <ol>\n' + items.map((it) => { const d = decks[it.src]; return `    <li><a class="row" href="${d.course === c.id ? d.dir : '../' + d.course + '/' + d.dir}/"><span class="w">${it.week ? 'Week ' + it.week : 'Extra'}</span><span class="t">${esc(it.title)}</span><span class="c">${slides(d)} slides</span></a></li>`; }).join('\n') + '\n  </ol>';
  const later = /updated/i.test((c.lists[1] || {}).heading || '') ? 'To be updated' : 'From previous years';
  fs.writeFileSync(path.join(ROOT, c.id, 'index.html'), page(`${c.id} ${c.name}`, '../',
    `    <p class="back"><a href="../">All courses</a></p>\n    <h1 class="course">${c.id}</h1>\n    <div class="cname">${esc(c.name)}</div>\n    <p class="lead">${esc(c.about)}</p>`,
    c.chapters ? c.lists.map((l) => `  <h2>${esc(l.heading)}</h2>\n${rows(l.items)}`).join('\n') : `  <h2>Lectures</h2>\n${rows(main)}${more.length ? `\n  <h2>${later}</h2>\n${rows(more)}` : ''}`));
  const n = main.length + more.length;
  cards.push(`    <li><a class="card" href="${c.id}/"><span class="id">${c.id}</span><b>${esc(c.name)}</b><p>${esc(c.about)}</p><span class="c">${plural(n, 'lecture')}</span></a></li>`);
  const line = (it) => { const d = decks[it.src]; return `| ${it.week || ''} | [${it.title}](${PAGES}${d.course}/${d.dir}/) | \`${d.course}/${d.dir}\` |`; };
  const table = (items) => `| Week | Lecture | Folder |\n|---|---|---|\n${items.map(line).join('\n')}\n`;
  if (c.chapters) md += `\n### ${c.id} ${c.name}\n${c.lists.map((l) => `\n#### ${l.heading}\n\n${table(l.items)}`).join('')}`;
  else md += `\n### ${c.id} ${c.name}\n\n| Week | Lecture | Folder |\n|---|---|---|\n${main.map(line).join('\n')}\n${more.length ? `\n${later}:\n\n| Week | Lecture | Folder |\n|---|---|---|\n${more.map(line).join('\n')}\n` : ''}`;
}
fs.writeFileSync(path.join(ROOT, 'index.html'), page('Power Engineering Lectures · METU PowerLab', '',
  `    <h1 class="course">Power Engineering Lectures</h1>\n    <div class="cname">Middle East Technical University</div>\n    <p class="lead">Lecture slides of five courses on electrical machines, drives and power electronics. They run in the browser: arrow keys to advance, F for full screen, O for the slide index.</p>`,
  `  <ul>\n${cards.join('\n')}\n  </ul>`));
const readme = path.join(ROOT, 'README.md');
const old = fs.readFileSync(readme, 'utf8');
fs.writeFileSync(readme, old.replace(/(<!-- lectures -->)[\s\S]*(<!-- \/lectures -->)/, (m, a, b) => a + '\n' + md + '\n' + b));
// slides whose picture has disappeared from the web
const gone = [];
for (const d of Object.values(decks)) fs.readFileSync(path.join(ROOT, d.course, d.dir, 'index.html'), 'utf8').split('<section class="slide').slice(1).forEach((s, i) => {
  for (const m of s.matchAll(/<figure class="fig gone"[^>]*>[\s\S]*?href="([^"]*)"/g)) gone.push([`${d.course}/${d.dir}`, i + 1, /data-title="([^"]*)"/.exec(s)[1], m[1]]);
});
gone.sort((a, b) => a[0].localeCompare(b[0]) || a[1] - b[1]);
if (!gone.length) fs.rmSync(path.join(ROOT, 'missing-images.md'), { force: true });
else fs.writeFileSync(path.join(ROOT, 'missing-images.md'), `# Slides that need a new picture\n\nThese ${gone.length} pictures were linked from other sites and are no longer online. The slide shows a labelled box instead.\nTo repair one, save a picture in the \`img\` folder of the course and replace the \`<figure class="fig gone">\` of that slide with \`<figure class="fig"><img src="../img/name.png" alt="…"></figure>\`.\n\n| Lecture | Slide | Title | Old address |\n|---|---|---|---|\n${gone.map(([d, n, t, u]) => `| [${d}](${d}/index.html#${n}) | ${n} | ${t.replace(/\|/g, '/')} | <${u.replace(/&amp;/g, '&')}> |`).join('\n')}\n`);
console.log(gone.length + ' missing pictures listed in missing-images.md');
// the list behind the lecture menu of the slides (key M)
const menu = courses.map((c) => {
  const lists = c.chapters ? c.lists.map((l) => ({ title: l.heading, items: l.items })) : [{ title: 'Lectures', items: c.lists[0].items }], rest = c.chapters ? [] : c.lists.slice(1).flatMap((l) => l.items);
  if (rest.length) lists.push({ title: /updated/i.test(c.lists[1].heading) ? 'To be updated' : 'From previous years', items: rest });
  return { id: c.id, name: c.name, lists: lists.map((l) => ({ title: l.title, items: l.items.map((it) => [it.week, it.title, decks[it.src].course + '/' + decks[it.src].dir]) })) };
});
fs.writeFileSync(path.join(ROOT, 'shared/js/lectures.js'), '// written by tools/pages.mjs: [week, title, folder]\nwindow.LECTURES = ' + JSON.stringify(menu, null, 1) + ';\n');
console.log('home page, 5 course pages, README tables');
