// Выбираем моменты отдельно для каждой корзины. Менять ответ можно в любом порядке.
const green = ['g', 'g + 10', 'g + 10'];
const blue = ['b', 'b', 'b − 12'];
let g, b;
function show() {
  all('button[data-col]').forEach(el => {
    const picked = el.dataset.col === 'green' ? g : b;
    mark(el, Number(el.dataset.row) === picked);
  });
  const lhs = blue[b] || '?', rhs = g === 0 ? 'g' : g === null ? '?' : '(g + 10)';
  get('.math').textContent = lhs + ' = 3 · ' + rhs;
  if (b === null || g === null) {
    say(b === null && g === null ? 'Найди, о каком моменте говорится для каждой корзины.' :
      b === null ? 'Теперь выбери строку для синей корзины.' : 'Теперь выбери строку для зелёной корзины.');
  } else if (b !== 2) {
    say('Когда Соня сказала «теперь», она уже унесла 12 яблок. Найди строку после этого действия.');
  } else if (g !== 0) {
    say('В этой строке в зелёной уже есть 10 добавленных яблок. Вернись к словам «чем было сначала».');
  } else {
    say('Верно! «Теперь» отправляет нас в последнюю строку, «сначала» — в первую.', true);
  }
}
const rows = ['Сначала', 'Переложили 10', 'Унесли 12'];
const grid = rows.map((r, i) =>
  '<span>' + r + '</span><button type="button" data-col="green" data-row="' + i +
  '" aria-label="Зелёная, ' + r + '">' + green[i] +
  '</button><button type="button" data-col="blue" data-row="' + i +
  '" aria-label="Синяя, ' + r + '">' + blue[i] + '</button>').join('');
setup('<div class="notelet">Сначала в зелёной корзине g яблок, в синей b.</div>' +
  '<div style="display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:8px;align-items:center;max-width:500px;margin:12px auto">' +
  '<b>Момент</b><b style="color:var(--green);text-align:center">Зелёная</b>' +
  '<b style="color:var(--blue);text-align:center">Синяя</b>' + grid + '</div>' +
  '<div class="math"></div>', () => {
  g = b = null;
  all('button[data-col]').forEach(el => {
    el.onclick = () => {
      if (el.dataset.col === 'green') g = Number(el.dataset.row);
      else b = Number(el.dataset.row);
      show();
    };
  });
  show();
});
