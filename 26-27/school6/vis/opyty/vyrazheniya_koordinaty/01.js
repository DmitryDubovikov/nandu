let k, x, s, t, move;
const num = v => String(v).replace('-', '−');
const mul = [-2, 2, -3, 3];
function render() {
  const a = 3 * Math.abs(k), b = 5 * Math.abs(k);
  get('.orig').textContent = num(k) + '(3x − 5)';
  get('.term').textContent = a + 'x';
  get('.const').textContent = b;
  all('.factors button').forEach((el, i) => mark(el, mul[i] === k));
  all('.sign').forEach((el, i) => {
    const choice = i === 0 ? s : t;
    el.textContent = choice === 0 ? '?' : choice === 1 ? '+' : '−';
    el.setAttribute('aria-label', (i === 0 ? 'Знак при x' : 'Знак перед числом') + ' — ' +
      (choice === 0 ? 'выбери' : choice === 1 ? 'плюс' : 'минус'));
  });
  const lhs = k * (3 * x - 5), rhs = s * a * x + t * b;
  get('.values').textContent = 'Со скобками ' + num(lhs) + '   |   Без скобок ' + (s && t ? num(rhs) : '?');
  if (!s || !t) return say('Нажимай на знаки вопроса. Повторное нажатие меняет плюс на минус и обратно.');
  if (s === Math.sign(k) && t === -s)
    return say('Верно! ' + num(k) + ' · 3 = ' + num(3 * k) + ', а ' + num(k) + ' · (−5) = ' + num(-5 * k) + '. Поменяй множитель.', true);
  if (lhs === rhs) return say('Совпало только при x = 0. Тогда первое слагаемое равно нулю при обоих знаках. Сдвинь ползунок.');
  say(s !== Math.sign(k) ? 'Проверь знак произведения ' + num(k) + ' · 3.' :
    'Проверь знак второго произведения. В скобках стоит −5.');
}
function reset() {
  k = -2; s = t = 0;
  if (!move) {
    get('.factors').append(buttons(mul.map(num), 'Множитель', i => {
      k = mul[i]; render();
    }));
    all('.sign').forEach((el, i) => {
      el.onclick = () => { if (i === 0) s = s === 1 ? -1 : 1; else t = t === 1 ? -1 : 1; render(); };
    });
    move = slider('x', -4, 4, n => { x = n; render(); });
  }
  move(0);
}
setup('<div class="row factors">Множитель</div>' +
  '<div class="math row"><span class="orig"></span> → <button type="button" class="sign gold"></button>' +
  '<span class="term"></span><button type="button" class="sign gold"></button><span class="const"></span></div>' +
  '<div class="math values"></div>', reset);
