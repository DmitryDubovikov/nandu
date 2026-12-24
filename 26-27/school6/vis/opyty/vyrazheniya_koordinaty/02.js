const terms = [
  ['4xy', 'xy', 4], ['−x', 'x', -1], ['+6', '', 6], ['+3x', 'x', 3],
  ['−yx', 'xy', -1], ['−2x', 'x', -2], ['−8', '', -8]
];
const kinds = ['xy', 'x', ''];
const piles = ['с xy', 'с x', 'без букв'];
let group, chosen, done;
function paint() {
  all('.pieces button').forEach((b, i) => {
    b.disabled = done.has(terms[i][1]);
    mark(b, chosen.has(i));
  });
  get('.aim').textContent = group < kinds.length ? 'Собери слагаемые ' + piles[group] : 'Все кучки собраны';
  get('.test').disabled = group >= kinds.length || !chosen.size;
}
function check() {
  const key = kinds[group];
  for (const i of chosen) {
    if (terms[i][1] !== key) {
      return say('Проверь карточку ' + terms[i][0] + '. Сейчас нужны только слагаемые ' + piles[group] + '.');
    }
  }
  const needed = terms.filter(t => t[1] === key);
  if (chosen.size !== needed.length) {
    return say(key === 'xy' ? 'Найди ещё одно слагаемое. Помни, что yx = xy.' :
      'Пока есть не все слагаемые ' + piles[group] + '. Проверь оставшиеся карточки.');
  }
  const n = needed.reduce((a,t) => a + t[2], 0);
  const result = String(n).replace('-', '−') + (n ? key : '');
  const line = document.createElement('div');
  line.textContent = needed.map(t => t[0]).join(' ').replace(/^\+/, '') + ' = ' + result;
  get('.results').append(line);
  done.add(key); chosen.clear(); group++;
  paint();
  if (!n) say('Кучка исчезла! Коэффициенты −1, 3 и −2 в сумме дают ноль.', true);
  else if (group === kinds.length) say('Готово! Всё выражение упростилось до 3xy − 2.', true);
  else say('Получилось ' + result + '. В произведении yx буквы можно поменять местами.', true);
}
function reset() {
  chosen = new Set(); done = new Set(); group = 0;
  get('.results').textContent = '';
  get('.pieces').replaceChildren(buttons(terms.map(t => t[0]), 'Слагаемые', i => {
    if (chosen.has(i)) chosen.delete(i); else chosen.add(i);
    say('Чтобы убрать карточку из кучки, нажми на неё ещё раз.');
    paint();
  }));
  get('.test').onclick = check;
  paint();
  say('Выбирай карточки, затем нажимай «Проверить».');
}
setup('<div class="math aim"></div><div class="pieces"></div><div class="row">' +
  '<button type="button" class="test">Проверить</button></div><div class="math results"></div>', reset);
