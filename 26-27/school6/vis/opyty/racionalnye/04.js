const numbers = [-3, 3, -0.5, 0.5, 0];
const fmt = v => String(v).replace('-', '−').replace('.', ',');
const term = v => v < 0 ? '(' + fmt(v) + ')' : fmt(v);
let b, known, pick;

function draw() {
  [...pick.children].forEach((el,i) => mark(el, numbers[i] === b));
  const rows = [2,1,0,-1,-2].map(a => {
    const answer = a >= 0 || -a <= known;
    return `<div style="display:grid;grid-template-columns:1fr 2em 1fr;color:${a >= 0 ? 'inherit' : answer ? '#80deb2' : '#fcbd65'}">
      <span style="text-align:right">${term(a)} · ${term(b)}</span><span>=</span>
      <span style="text-align:left">${answer ? fmt(a*b) : '?'}</span></div>`;
  });
  get('.math').innerHTML = rows.join('');
  get('.guess').replaceChildren();
  if (known < 2) {
    const next = -1 - known;
    const n = (known+1)*(Math.abs(b) || 1);
    const options = [-n, 0, n];
    get('.guess').append(buttons(options.map(fmt), 'Произведение', i => {
      if (options[i] !== next*b) {
        say(b === 0 ? 'Здесь есть множитель ноль. Как он влияет на произведение?' :
          'Сравни первые две строки. После нуля шаг останется тем же.');
      } else {
        known++;
        draw();
      }
    }));
    say((known ? 'Верно! ' : '') + 'Чему равно ' + term(next) + ' · ' + term(b) + '?');
  } else {
    say(b === 0 ? 'Все произведения равны нулю. Шаг тоже нулевой.' :
      'В каждом следующем произведении вычитаем ' + term(b) + '. Значит, ответ ' +
      (b < 0 ? 'растёт' : 'уменьшается') + ' на ' + fmt(Math.abs(b)) + '.', true);
  }
}
setup(`<div class="notelet">Выбери второй множитель</div><div class="pick"></div>
  <div class="math"></div><div class="guess"></div>`, () => {
  if (!pick) {
    pick = buttons(numbers.map(fmt), 'Второй множитель', i => {
      b = numbers[i];
      known = 0;
      draw();
    });
    get('.pick').append(pick);
  }
  b = numbers[0];
  known = 0;
  draw();
});
