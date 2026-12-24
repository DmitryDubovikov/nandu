// Ночь появляется только после неудавшегося подъёма.
let height, down, setHeight, route;
const slide = buttons(['0 м', '1 м', '2 м'], 'Ночной спуск', i => {
  down = i;
  start(height);
});
const move = buttons(['День', 'До выхода'], 'Движение улитки', i => {
  do {
    const morning = route.length % 2 === 1;
    const h = route[route.length - 1];
    route.push(morning ? Math.min(height, h + 3) : h - down);
  } while (i && route[route.length - 1] < height);
  draw();
});

function start(n) {
  height = n;
  route = [0];
  Array.from(slide.querySelectorAll('button')).forEach((b,i) => mark(b, down === i));
  draw();
}
function draw() {
  const k = route.length - 1, h = route[k], day = Math.floor(k / 2) + 1;
  const done = h === height;
  move.firstChild.textContent = done ? 'На воле' : (k % 2 ? 'Ночь ' : 'День ') + day;
  for (const b of move.children) b.disabled = done;
  const y = h => 218 - 180 * h / height;
  const x = i => 56 + i * Math.min(45, 440 / Math.max(1, 2 * (height - 3) + 1));
  let s = `<text x="40" y="43" text-anchor="end">${height} м</text>
    <text x="48" y="25">Край колодца</text>
    <path d="M48 38H510" stroke="#5fd38d" stroke-width="2" stroke-dasharray="6 4"/>
    <path d="M48 218H510" stroke="#93a1b1"/>
    <text x="40" y="223" text-anchor="end">0 м</text>`;
  for (let i = 1; i <= k; i++) {
    const color = i % 2 ? '#f0a83c' : '#5ba8f5';
    s += `<path d="M${x(i-1)} ${y(route[i-1])}L${x(i)} ${y(route[i])}" stroke="${color}" stroke-width="3" ${i%2 ? '' : 'stroke-dasharray="5 3"'}/>`;
    if (i % 2) s += `<text x="${x(i)}" y="241" text-anchor="middle">${(i+1)/2}</text>`;
  }
  s += `<circle cx="${x(k)}" cy="${y(h)}" r="6" fill="${done ? '#5fd38d' : '#f0a83c'}"/>`;
  get('svg').innerHTML = s;
  get('.math').textContent = !k ? 'Утро первого дня · 0 м' :
    (k % 2 ? 'День ' : 'Ночь ') + Math.ceil(k / 2) + ' · ' + route[k-1] +
    (k % 2 ? ' + ' + (h - route[k-1]) : ' − ' + down) + ' = ' + h + ' м';
  if (done) say(`На ${day}-й день улитка выбралась. ` +
    (h - route[k-1] < 3 ? 'До края оставалось меньше 3 м. Даже вечера ждать не пришлось!' :
    'Ночью сползать в колодец уже незачем.'), true);
  else if (!k) say('За день улитка поднимается на 3 м. На какой день она выйдет?');
  else say('До края осталось ' + (height - h) + ' м. ' + (k % 2 ?
    'Впереди ночь.' : 'Сейчас начнётся новый подъём.'));
}
setup(`<div class="night"></div><svg viewBox="0 0 520 248" aria-label="Подъёмы и спуски улитки по дням" role="img"></svg>
   <div class="notelet">Внизу — номера дней. Золотым показан подъём, синим — ночной спуск.</div>
   <div class="math"></div><div class="steps"></div>`, () => {
  get('.night').replaceChildren(slide);
  if (!slide.querySelector('b')) slide.prepend(Object.assign(document.createElement('b'), {textContent:'Ночной спуск'}));
  get('.steps').replaceChildren(move);
  down = 2;
  if (!setHeight) setHeight = slider('Глубина, м', 2, 12, start);
  setHeight(10);
});
