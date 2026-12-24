const lists = [
  ['Гитара', ['Лев', 'Ася', 'Вера', 'Илья'], '#5ba8f5'],
  ['Флейта', ['Илья', 'Лиза', 'Вера'], '#5fd38d']
];
const names = [...new Set(lists.flatMap(list => list[1]))];
function count() {
  const kept = all('.lists button[aria-pressed=false]');
  const left = names.map(name => kept.filter(b => b.textContent === name).length);
  get('.math').textContent = 'Осталось записей: ' + kept.length;
  const missing = left.indexOf(0);
  if (missing >= 0) {
    say('Имя «' + names[missing] + '» совсем исчезло. Верни одну запись с этим именем.');
  } else if (left.includes(2)) {
    say(kept.length === 7 ? 'Какие имена встретились в обоих списках?' :
      'Некоторые имена ещё повторяются. Убери одну из двух записей.');
  } else {
    say('Каждое имя осталось один раз! Две лишние записи вычеркнуты. В ансамбле 4 + 3 − 2 = 5 музыкантов.', true);
  }
}
function strike(b, on) {
  mark(b, on);
  b.style.textDecoration = on ? 'line-through 2px #f2686c' : 'none';
}
function reset() {
  all('.lists button').forEach(b => strike(b, false));
  count();
}
setup('<div class="lists" style="width:max-content;max-width:100%;margin:auto"></div><div class="math"></div>', reset);
for (const [title, row, color] of lists) {
  const line = buttons(row, title, (_, b) => {
    strike(b, b.getAttribute('aria-pressed') !== 'true');
    count();
  });
  const label = document.createElement('b');
  label.textContent = title;
  label.style.color = color;
  line.prepend(label);
  line.style.justifyContent = 'flex-start';
  get('.lists').append(line);
}
reset();
