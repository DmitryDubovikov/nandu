const numbers = [1, 2, 3, 4, 5, 6];
let active;
const picks = buttons(numbers, 'Числа в наборе', i => {
  if (active.size === 1 && active.has(numbers[i])) {
    say('Оставь в наборе хотя бы одно число. Чтобы сменить его, сначала добавь другое.');
    return;
  }
  if (active.has(numbers[i])) active.delete(numbers[i]);
  else active.add(numbers[i]);
  draw();
});
function draw() {
  Array.from(picks.children).forEach((b, j) => mark(b, active.has(numbers[j])));
  const group = numbers.filter(n => active.has(n));
  const yes = group.find(n => 12 % n === 0);
  const no = group.find(n => 12 % n !== 0);
  get('.set').textContent = 'В наборе ' + group.join(', ');
  const answer = (target, ok) => {
    const slot = get(target);
    slot.textContent = ok ? 'Истинно' : 'Ложно';
    slot.classList.toggle('ok', ok);
  };
  answer('.every', !no);
  answer('.some', !!yes);
  if (no && yes) say('Число ' + no + ' опровергает «каждое». А ' + yes +
    ' подтверждает «найдётся», ведь 12 : ' + yes + ' = ' + 12 / yes + '.');
  else if (yes) say('Подходят все. Значит, и один пример уже есть — хотя бы ' + yes + '.', true);
  else say('В наборе осталось только 5. Оно не делит 12, других чисел в наборе нет. Оба утверждения ложны.', true);
}
setup('<div class="notelet">Нажми на число, чтобы убрать или вернуть его. В наборе должно остаться хотя бы одно число.</div>' +
  '<div class="picks"></div><div class="math set"></div>' +
  '<div class="row">Каждое число из набора делит 12. <strong class="every"></strong></div>' +
  '<div class="row">В наборе найдётся делитель числа 12. <strong class="some"></strong></div>', () => {
    active = new Set(numbers);
    draw();
  });
get('.picks').append(picks);
