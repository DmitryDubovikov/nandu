// Закрашиваем по одной из 24 долей. После ответа объединяем их в равные группы.
let numerator, select, history;
const gcd = (a, b) => b ? gcd(b, a % b) : a;

function draw(group = 1) {
  const n = numerator;
  const bar = (y, step) => Array.from({length: 24 / step}, (_, i) =>
    `<rect x="${24 + i * step * 20}" y="${y}" width="${20 * step}" height="32"
           fill="${i * step < n ? '#386794' : '#1b2939'}" stroke="#b8cce0"/>`).join('');
  get('svg').innerHTML = bar(6, 1) + bar(56, group);
  get('svg').setAttribute('aria-label', `Закрашено ${n} из 24 долей. Внизу закрашено ${n/group} из ${24/group}.`);
  get('.record').textContent = `${n}/24` + (group > 1 ? ` = ${n/group}/${24/group}` : '');
}

function change(n) {
  numerator = n;
  draw();
  all('.prediction button').forEach(b => mark(b, false));
  say('Какой будет десятичная запись этой дроби?');
}

function answer(i, selected) {
  const n = numerator, g = gcd(n, 24), d = 24 / g;
  const finite = d % 3 !== 0;
  draw(g);
  all('.prediction button').forEach(b => mark(b, b === selected));
  if (finite) get('.record').textContent += ' = ' + String(n / 24).replace('.', ',');
  history[n] = finite;
  // Сохраняем результаты для соседних числителей.
  get('.history').textContent = Object.keys(history).map(k => k + (history[k] ? ' ✓' : ' …')).join('   ·   ');
  const correct = (i === 0) === finite;
  const why = finite ? `Сократили на ${g}. Остался знаменатель ${d}. Среди его простых множителей есть только двойки.` :
    (g === 1 ? 'Сократить нечем.' : `Сократили на ${g}.`) + ` В знаменателе ${d} по-прежнему есть множитель 3.`;
  const found = Object.keys(history).some(k => history[k] && history[k-1] === false && history[+k+1] === false);
  say((correct ? 'Верно! ' : 'Проверь знаменатель. ') + why +
    (found ? ' Тройка соседних дробей найдена. При знаменателе 24 цифры кончаются, когда числитель делится на 3.' : ''), correct);
}

function reset() {
  history = {};
  get('.history').textContent = 'Пока нет ответов';
  if (!select) {
    get('.prediction').append(buttons(['Конечная', 'Бесконечная'], 'Десятичная запись', answer));
    select = slider('Числитель', 1, 23, change);
  }
  select(8);
}
setup(`<div class="math record"></div><svg viewBox="0 0 528 94" role="img"></svg>
  <div class="notelet">Наверху — 24 доли. Внизу после твоего ответа объединим доли, если дробь можно сократить.</div>
  <div class="prediction"></div>
  <div class="notelet">Проверенные числители · ✓ конечная запись · … бесконечная</div>
  <div class="row history"></div>`, reset);
