// Исходные данные — первая таблица главы. Суммы считаются заново после каждого хода.
const original = '1011101100110000010100110';
let state;
function render() {
  const sums = [Array(5).fill(0), Array(5).fill(0)];
  let errors = 0;
  all('.grid button').forEach((b, k) => {
    const i = Math.floor(k / 5), j = k % 5;
    const flip = state[k] !== original[k];
    errors += Number(flip);
    sums[0][i] += Number(state[k]);
    sums[1][j] += Number(state[k]);
    b.textContent = state[k];
    mark(b, flip);
    b.classList.toggle('gold', flip);
    b.setAttribute('aria-label', 'Строка ' + (i + 1) + ', столбец ' + (j + 1) + ', знак ' + state[k]);
  });
  const odd = sums.map((list, i) => {
    const bad = [];
    list.forEach((n, j) => {
      if (n % 2) bad.push(j + 1);
      const label = get('[data-sum="' + i + '-' + j + '"]');
      label.textContent = n;
      label.style.color = n % 2 ? 'var(--red)' : 'var(--green)';
    });
    return bad;
  });
  let message = 'Изменено клеток — ' + errors + '. ';
  if (!errors) message = 'Все строки и столбцы чётные. Нажми на клетку, чтобы изменить её знак.';
  else if (!odd[0].length && !odd[1].length) message += 'Каждая проверка пройдена, хотя таблица уже другая!';
  else {
    const list = (ns, one, many, none) => ns.length ? (ns.length === 1 ? one : many) + ' ' + ns.join(', ') : none;
    message += list(odd[0], 'Нечётная строка', 'Нечётные строки', 'Все строки чётные') + '. ' +
      list(odd[1], 'Нечётный столбец', 'Нечётные столбцы', 'Все столбцы чётные') + '.';
  }
  say(message, errors && !odd[0].length && !odd[1].length);
}
let cells = '<span></span>';
for (let j = 1; j <= 5; ++j) cells += '<span>' + j + '</span>';
cells += '<span>Сумма</span>';
for (let i = 0; i < 5; ++i) {
  cells += '<span>' + (i + 1) + '</span>';
  for (let j = 0; j < 5; ++j) cells += '<button type="button" ' +
    (i === 4 || j === 4 ? 'style="border-color:var(--blue)"' : '') + '></button>';
  cells += '<b data-sum="0-' + i + '"></b>';
}
cells += '<span>Сумма</span>';
for (let j = 0; j < 5; ++j) cells += '<b data-sum="1-' + j + '"></b>';
setup(`
  <div class="grid" style="display:grid;grid-template-columns:60px repeat(5,44px) 60px;
      gap:5px;text-align:center;align-items:center;justify-content:center">${cells}</div>
  <div class="notelet">Голубая рамка отмечает контрольные клетки, золотой фон — перевёрнутые.<br>
  Справа и снизу — число единиц. Нечётные суммы показаны красным.</div>`,
  () => { state = original.split(''); render(); });
all('.grid button').forEach((b, k) => b.onclick = () => {
  state[k] = state[k] === '0' ? '1' : '0';
  render();
});
