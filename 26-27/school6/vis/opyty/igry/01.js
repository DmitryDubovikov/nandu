let history, picked;
function draw() {
  const values = history.at(-1).values;
  const sum = values.reduce((a, b) => a + b, 0);
  const last = history.at(-1);
  const done = values.length === 1;
  const row = buttons(values, 'Числа на доске', i => {
    if (picked.includes(i)) picked = picked.filter(x => x !== i);
    else if (picked.length < 2) picked.push(i);
    draw();
    get('.board button:nth-child(' + (i + 1) + ')').focus({preventScroll:true});
  });
  Array.from(row.children).forEach((b, i) => {
    mark(b, picked.includes(i));
    b.disabled = done || (picked.length === 2 && !picked.includes(i));
  });
  get('.board').replaceChildren(row);
  get('.math').textContent = 'Сумма на доске = ' + sum;
  get('.log').textContent = last.note;
  get('.back').disabled = history.length === 1;
  for (const b of all('[data-op]')) b.disabled = picked.length !== 2;
  say(done ? 'Осталось ' + sum + '. Число нечётное. Попробуй получить другое число.' :
      ['Выбери два числа на доске.', 'Выбери ещё одно число.', 'Что станет с общей суммой? Выбери действие.'][picked.length], done);
}
setup('<div class="board"></div><div class="math"></div><div class="notelet log"></div>' +
      '<div class="row"><button data-op="+">Сложить</button><button data-op="−">Вычесть</button>' +
      '<button class="back">Ход назад</button></div>', () => {
  history = [{values:[1, 2, 3, 4, 5, 6], note:'Вначале на доске шесть чисел.'}];
  picked = [];
  draw();
});
for (const b of all('[data-op]')) b.onclick = () => {
  const values = history.at(-1).values;
  const [x, y] = picked.map(i => values[i]).sort((a, b) => b - a);
  const op = b.dataset.op;
  const v = op === '+' ? x + y : x - y;
  const delta = x + y - v;
  const note = x + ' ' + op + ' ' + y + ' = ' + v + '. ' +
    (delta ? 'Общая сумма уменьшилась на ' + delta + ' (дважды по ' + y + ').' : 'Общая сумма не изменилась.');
  history.push({values:values.filter((_, i) => !picked.includes(i)).concat(v), note});
  picked = [];
  draw();
};
get('.back').onclick = () => { history.pop(); picked = []; draw(); };
