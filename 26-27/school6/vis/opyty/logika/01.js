const numbers = [2, 3, 4, 5, 6, 7, 8];
const statements = [
  {text: 'Больше 5', test: x => x > 5, neg: 'не больше 5'},
  {text: 'Не меньше 5', test: x => x >= 5, neg: 'меньше 5'}
];
let mode, chosen;
const modes = buttons(statements.map(s => s.text), 'Исходная фраза о числе', i => choose(i));
const chips = buttons(numbers, 'Числа, для которых фраза ложна', (i, b) => {
  chosen[i] = !chosen[i];
  mark(b, chosen[i]);
  say('Нажми «Проверить», когда отметишь все подходящие числа.');
});
function choose(i) {
  mode = i;
  chosen = numbers.map(() => false);
  Array.from(modes.children).forEach((b, j) => mark(b, i === j));
  Array.from(chips.children).forEach(b => mark(b, false));
  say('Нажимай на числа, для которых выбранная фраза ложна. Повторный щелчок снимает отметку.');
}
function check() {
  const s = statements[mode];
  const bad = numbers.findIndex((n, i) => chosen[i] === s.test(n));
  if (bad < 0) {
    say('Верно! Отрицание — «число ' + s.neg + '». Пятёрка ' +
      (mode ? 'подходит под исходную фразу, поэтому её оставили без отметки.' :
              'равна самой себе. Под исходную фразу она не подходит, и её надо отметить.'), true);
    return;
  }
  const n = numbers[bad];
  const why = n === 5 ? '5 равно 5.' : n + (n < 5 ? ' меньше' : ' больше') + ' 5.';
  say(why + ' Для числа ' + n + ' фраза «' + s.text.toLowerCase() + '» ' +
    (chosen[bad] ? 'истинна. Сними с него отметку.' : 'ложна. Отметь его.'));
}
setup('<div class="notelet">Выбери фразу о числе</div><div class="choice"></div>' +
  '<div class="notelet">Отметь числа, для которых она ложна</div><div class="nums"></div>' +
  '<div class="row"><button type="button" class="blue check">Проверить</button></div>', () => choose(0));
get('.choice').append(modes);
get('.nums').append(chips);
get('.check').onclick = check;
