let divisor, setDivisor;
const choices = buttons(['Только достаточно', 'Только необходимо', 'И то и другое', 'Ни то ни другое'],
  'Мой прогноз', test);
function select(d) {
  divisor = d;
  Array.from(choices.children).forEach(b => mark(b, false));
  get('.math').textContent = 'Условие — число делится на ' + d + '. Цель — число делится на 12.';
  get('.forward').textContent = '';
  get('.backward').textContent = '';
  say('Выбери прогноз. Представь два числа — ' + d + ' и 12. Может ли какое-нибудь из них стать контрпримером?');
}
function explain(from, to) {
  if (from === to) return 'Да. Это одно и то же условие.';
  if (from % to) return 'Нет. Число ' + from + ' делится на ' + from + ', но не делится на ' + to + '.';
  return 'Да. ' + from + ' = ' + to + ' × ' + from / to + ', поэтому любое кратное ' + from + ' делится на ' + to + '.';
}
function test(i) {
  const enough = divisor % 12 === 0;
  const needed = 12 % divisor === 0;
  const correct = enough ? (needed ? 2 : 0) : (needed ? 1 : 3);
  Array.from(choices.children).forEach((b, j) => mark(b, i === j));
  get('.forward').textContent = 'Достаточно? ' + explain(divisor, 12);
  get('.backward').textContent = 'Необходимо? ' + explain(12, divisor);
  if (i === correct) say('Верно! ' + (correct === 3 ? 'Вот и четвёртый случай. Для каждого направления есть свой контрпример.' :
    'Попробуй изменить делитель и получить другой ответ.'), true);
  else say('Посмотри на обе проверки и выбери ответ ещё раз.');
}
function reset() {
  if (!setDivisor) setDivisor = slider('Делитель', 2, 24, select);
  setDivisor(6);
}
setup('<div class="math"></div><div class="choices"></div>' +
  '<div class="row forward"></div><div class="row backward"></div>', reset);
get('.choices').append(choices);
