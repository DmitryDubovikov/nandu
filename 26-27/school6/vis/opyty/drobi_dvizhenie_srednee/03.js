// Источник и получатель выбираются теми же кнопками, работает и с клавиатуры.
let values, source, moves;
function render() {
  const step = Math.floor(216 / Math.max(6, ...values));
  const total = values.reduce((a, b) => a + b, 0);
  const done = values.every(v => v === values[0]);
  all('.stacks button').forEach((b, i) => {
    const v = values[i];
    b.disabled = done || (source === null && !v);
    b.style.opacity = done ? '1' : '';
    mark(b, source === i);
    b.setAttribute('aria-label', `Столбик ${i+1}, клеток ${v}`);
    b.innerHTML = `<svg width="50" height="222" viewBox="0 0 50 222" aria-hidden="true"
      style="width:50px;margin:0">${Array.from({length:v}, (_, j) =>
      `<rect x="3" y="${220 - step*(j+1)}" width="44" height="${step-2}" rx="2" fill="${
        done ? '#5fd38d' : i === source && j === v-1 ? '#ffc367' : '#648bc7'}"/>`).join('')}</svg>${v}`;
  });
  get('.math').textContent = values.join(' + ') + ' = ' + total;
  get('.count').textContent = 'Сделано ходов · ' + moves.length;
  get('.undo').disabled = !moves.length && source === null;
  if (done) say(`У всех поровну! Сумма не изменилась. Среднее равно ${total} : ${values.length} = ${values[0]}.` +
    (moves.length === 2 ? ' Хватило двух ходов.' : ' Попробуй ещё раз, хватит двух ходов.'), true);
  else say(source === null ? 'Выбери столбик, с которого снимешь верхнюю клетку.' :
    'Теперь выбери, куда положить золотую клетку. Нажми на тот же столбик, чтобы отменить выбор.');
}
function choose(i) {
  if (source === null) source = i;
  else {
    if (source !== i) {
      moves.push(values.slice());
      values[source]--;
      values[i]++;
    }
    source = null;
  }
  render();
}
function reset() {
  values = [5, 2, 3, 2];
  source = null;
  moves = [];
  render();
}
setup(`<div class="math"></div>
  <div class="row stacks" role="group" aria-label="Столбики">${'<button type="button"></button>'.repeat(4)}</div>
  <div class="row"><span class="count"></span><button class="undo" type="button">Ход назад</button></div>`, reset);
all('.stacks button').forEach((b, i) => { b.onclick = () => choose(i); });
get('.undo').onclick = () => {
  if (source !== null) source = null;
  else values = moves.pop();
  render();
};
