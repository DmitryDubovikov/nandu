'use strict';
// Все опыты работают локально и не зависят от порядка других подсказок.
const tab = Array.from(document.querySelectorAll('details > summary'))
  .find(el => el.textContent.startsWith('Опыт · '));
const panel = tab.parentElement;
panel.classList.add('opyt');
const lab = document.createElement('div');
lab.className = 'lab';
panel.append(lab);

function setup(markup, reset) {
  lab.innerHTML = markup + '<div class="foot"><output aria-live="polite" aria-atomic="true"></output>' +
    '<button type="button" class="reset">Сначала</button></div>';
  lab.querySelector('.reset').onclick = reset;
  reset();
}
const get = selector => lab.querySelector(selector);
const all = selector => Array.from(lab.querySelectorAll(selector));
function say(message, correct = false) {
  const out = get('output');
  out.textContent = message;
  out.classList.toggle('ok', correct);
}
function buttons(values, label, click) {
  const row = document.createElement('div');
  row.className = 'row';
  row.setAttribute('role', 'group');
  row.setAttribute('aria-label', label);
  values.forEach((value, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = value;
    b.onclick = () => click(i, b);
    row.append(b);
  });
  return row;
}
function slider(label, min, max, update) {
  const wrap = document.createElement('div');
  wrap.className = 'row';
  wrap.innerHTML = '<b></b><button type="button" aria-label="Уменьшить">−</button>' +
    '<input type="range"><button type="button" aria-label="Увеличить">+</button>';
  const bar = wrap.querySelector('input');
  bar.setAttribute('aria-label', label);
  bar.min = min;
  bar.max = max;
  function set(n) {
    bar.value = n;
    const value = bar.valueAsNumber;
    wrap.querySelector('b').textContent = label + ' = ' + value;
    wrap.querySelector('button').disabled = value === min;
    wrap.lastChild.disabled = value === max;
    update(value);
  }
  bar.oninput = () => set(bar.value);
  wrap.querySelector('button').onclick = () => set(bar.valueAsNumber - 1);
  wrap.lastChild.onclick = () => set(bar.valueAsNumber + 1);
  lab.prepend(wrap);
  return set;
}
function mark(b, active) {
  b.setAttribute('aria-pressed', String(active));
}
