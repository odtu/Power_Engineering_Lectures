/* For the animations and interactive pages inside a slide: after a click in the page the browser sends all keys to the page, not to the slides.
   This script passes the keys of the lecture (arrows, Page Up/Down, M, O, N, …) on to deck.js. Outside a slide it does nothing.
   A page keeps a key for itself with preventDefault(). Text fields keep their keys, and so does a slider that was reached with Tab. */
(function () {
  'use strict';
  if (window.parent === window) return;
  let tab = false;
  addEventListener('pointerdown', () => { tab = false; }, true);
  addEventListener('keydown', (e) => { if (e.key === 'Tab') tab = true; }, true);
  addEventListener('change', (e) => { if (!tab && e.target.tagName === 'SELECT') e.target.blur(); }, true); // the next arrow changes the slide, not the choice
  const start = () => addEventListener('keydown', (e) => { // after the listeners of the page
    if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey) return;
    const t = e.target, tag = t.tagName, nav = /^(Arrow|Page|Home$|End$)/.test(e.key);
    if (!nav && !/^([a-z.\d]|Enter|Escape|Backspace)$/i.test(e.key)) return;
    if (tag === 'SELECT' || tag === 'TEXTAREA' || t.isContentEditable || (tag === 'INPUT' && !/^(range|checkbox|radio|button)$/.test(t.type) && !/^Page/.test(e.key))) return;
    if (tab && nav && tag === 'INPUT') return;
    if (e.key === 'Enter' && /^(BUTTON|A|SUMMARY|INPUT)$/.test(tag)) return;
    e.preventDefault();
    parent.postMessage({ powerlab: 'key', key: e.key, shiftKey: e.shiftKey }, '*');
  });
  if (document.readyState === 'complete') start(); else addEventListener('load', start);
})();
