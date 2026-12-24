const rules = [
  ['2x', x => 2 * x],
  ['x · x + 1', x => x * x + 1],
  ['2ˣ', x => 2 ** x],
  ['x + 1', x => x + 1]
];
let secret, tested, remaining, solved;
const ask = buttons([1, 2, 3, 4, 5], 'Узнать значение', i => {
  tested.push(i + 1);
  update();
});
const pick = buttons(rules.map(r => r[0]), 'Назвать формулу', i => {
  if (!tested.length) return;
  const x = tested.find(x => value(i, x) !== value(secret, x));
  if (x) {
    say(`При x = ${x} у этого правила выходит ${value(i, x)}, а у ящика ${value(secret, x)}. Проверь другое правило.`);
  } else if (remaining.length > 1) {
    say('Эта формула подходит, но есть и другие. Задай ящику ещё один вопрос.');
  } else {
    solved = true;
    update();
    say('Верно! f(x) = ' + rules[secret][0] + '. Остальные правила дали бы другой ответ хотя бы на одном входе.', true);
  }
});
pick.children[2].innerHTML = '2<sup>x</sup>';
function value(i, x) {return rules[i][1](x);}
function update() {
  remaining = rules.map((r,i) => i).filter(i => tested.every(x => value(i, x) === value(secret, x)));
  Array.from(ask.querySelectorAll('button')).forEach((b,i) => {b.disabled = solved || tested.includes(i + 1);});
  Array.from(pick.children).forEach((b,i) => {
    b.disabled = solved || !tested.length;
    mark(b, solved && i === secret);
  });
  get('.history').innerHTML = tested.length ? tested.map(x =>
    `<span class="tile">f(${x}) = ${value(secret, x)}</span>`).join('') : 'Ящик ждёт вопроса';
  get('.next').hidden = !solved;
  if (!tested.length) say('Выбери x. Какой вход поможет различить все четыре правила?');
  else if (remaining.length === 1) say('Теперь подходит ровно одно правило. Назови его.');
  else say('Пока подходит несколько правил. Сравни их значения и выбери другой вход.');
}
function resetBox() {
  secret = Math.floor(Math.random() * rules.length);
  tested = [];
  solved = false;
  update();
}
setup(`<div class="queries"></div><div class="row history"></div>
  <div class="choices"></div><div class="row"><button class="next" type="button">Ещё партия</button></div>`, () => {
  if (!ask.querySelector('b')) ask.prepend(Object.assign(document.createElement('b'), {textContent:'Вход x'}));
  get('.queries').replaceChildren(ask);
  get('.choices').replaceChildren(pick);
  get('.next').onclick = resetBox;
  resetBox();
});
