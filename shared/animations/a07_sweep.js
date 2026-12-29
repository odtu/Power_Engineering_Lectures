/* a07_sweep.js — moves a slider of an Anim page by itself until the reader touches one.
   const auto = Sweep();  in draw():  auto(p, 'P', 0, value)   (0 = number of the slider).  Play starts the sweep again. */
window.Sweep = function ({ pause = true } = {}) {
  let hand = false;
  addEventListener('input', (e) => { if (e.target.type !== 'range') return; hand = true; const b = document.querySelector('.play'); if (pause && b && b.textContent === 'Pause') b.click(); }, true); // capture: before the page redraws with the new value
  addEventListener('click', (e) => { if (e.target.classList && e.target.classList.contains('play') && e.target.textContent === 'Pause') hand = false; });
  return (p, key, idx, v) => {
    if (hand) return p[key];
    const inp = document.querySelectorAll('.sl input')[idx];
    if (inp) { inp.value = v; p[key] = +inp.value; const b = inp.nextElementSibling; b.innerHTML = String(+(+inp.value).toFixed(3)).replace('-', '−') + b.innerHTML.replace(/^[−\d.]+/, ''); } else p[key] = v;
    return p[key];
  };
};
