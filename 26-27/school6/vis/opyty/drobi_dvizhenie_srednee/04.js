let equalDistance, rest;
function render() {
  all('.mode button').forEach((b, i) => mark(b, equalDistance === Boolean(i)));
  mark(get('.pause'), rest);
  get('.pause').textContent = rest ? 'Убрать остановку' : 'Добавить час отдыха';
  const slow = equalDistance ? 3 : 2;
  const hours = [...Array(slow).fill(12), ...Array(2).fill(18)];
  if (rest) hours.splice(slow, 0, 0);
  const total = hours.reduce((a, b) => a + b, 0);
  const mean = total / hours.length;
  const fmt = n => String(n).replace('.', ',');
  const bars = hours.map((v, i) => {
    const x = 40 + (6 - hours.length) * 34.5 + i * 69;
    return `<g transform="translate(${x},0)">
      <rect y="${200 - v * 9}" width="49" height="${v * 9}" fill="${v === 12 ? '#527cb8' : '#9568b6'}"/>
      <text x="24.5" y="${v ? 166 : 190}">${v}</text><text x="24.5" y="223">${v ? (i+1)+'-й ч' : 'отдых'}</text></g>`;
  }).join('');
  get('svg').innerHTML = `<g text-anchor="middle" font-size="16">${bars}
    <path d="M30,200 H448" stroke="#a4b5c9"/>
    <path d="M30,${200-9*mean} H448" stroke="#63eda0" stroke-width="2" stroke-dasharray="6 4"/>
    <text x="483" y="${206-9*mean}" fill="#63eda0" font-weight="bold">${fmt(mean)}</text></g>`;
  get('svg').setAttribute('aria-label','Километры за каждый час — ' + hours.join(', '));
  get('.math').textContent = `(${hours.join(' + ')}) : ${hours.length} = ${fmt(mean)} км/ч`;
  get('.journey').textContent = `${slow} ч по 12 км и 2 ч по 18 км.${rest ? " Ещё 1 ч отдыха." : ""} Весь путь ${12*slow} + 36 = ${total} км. Всего часов — ${hours.length}.`;
  if (rest) say(`Путь остался прежним, а часов стало больше. За час отдыха пройдено 0 км. Считаем всё время от старта до финиша, вместе с остановкой.`);
  else say(equalDistance ? 'По 36 км на каждом участке. За первые три часа путь такой же, как за последние два. Средняя скорость меньше 15 км/ч.' :
    'Поровну часов. Каждая скорость встречается дважды. Здесь можно взять среднее арифметическое двух скоростей.', true);
}
function reset() {
  equalDistance = false;
  rest = false;
  if (!get('.mode button')) get('.mode').append(buttons(['Поровну часов', 'Поровну километров'],
    'Участки пути', i => { equalDistance = Boolean(i); render(); }));
  render();
}
setup(`<div class="mode"></div><div class="notelet journey"></div>
  <svg viewBox="0 0 516 235" role="img"></svg>
  <div class="notelet">Один столбик — километры за час. Пунктир — сколько получилось в среднем.</div>
  <div class="math"></div><div class="row"><button class="pause" type="button"></button></div>`, reset);
get('.pause').onclick = () => { rest = !rest; render(); };
