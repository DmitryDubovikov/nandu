const steps = [-4, 7, -3, 2];
const signed = n => n > 0 ? '+' + n : String(n).replace('-', '−');
const x = n => 32 + (n + 7) * 26;
const axis = Array.from({length: 17}, (_, i) => {
  const u = x(i - 7);
  return `<path d="M${u} 135v12" stroke="#94a4b9"/>
    <text x="${u}" y="168">${signed(i - 7).replace('+','')}</text>`;
}).join('');
let route = [], last = '', choices;

function draw() {
  let now = 0, arrows = '', wentLeft = false;
  route.forEach((i, k) => {
    const from = x(now), delta = steps[i];
    now += delta;
    if (now < 0) wentLeft = true;
    const to = x(now), y = 25 + 30*k, tip = -Math.sign(delta)*9;
    arrows += `<path stroke="#71baff" stroke-width="2.5" fill="none" d="M${from} ${y}H${to}l${tip} -5m${-tip} 5l${tip} 5"/>
      <text x="${(from + to)/2}" y="${y - 6}" fill="#a9d7ff">${signed(delta)}</text>`;
  });
  get('svg').innerHTML = `<path d="M11 141H470l-7 -5m7 5l-7 5" stroke="#9db4ca" stroke-width="2" fill="none"/>
    <path d="M${x(0)} 8V142" stroke="#fbbe63" stroke-dasharray="3 4"/>${axis}${arrows}
    <circle cx="${x(now)}" cy="141" r="6" fill="#7ce3ad"/>`;
  [...choices.children].forEach((b,i) => { b.disabled = route.includes(i); });
  const done = route.length === 4;
  const formula = ['0', ...route.map(i => signed(steps[i]))].join(' ') + ' = ' + signed(now).replace('+','');
  get('.math').textContent = route.length ? formula : 'Старт в нуле';
  get('.last').textContent = last ? 'В прошлый раз  ' + last : '';
  get('.again').disabled = !done;
  if (done) {
    say((wentLeft ? 'Побывали левее нуля. ' : 'Весь путь прошёл справа от нуля или в самом нуле. ') +
      'Вправо 9, влево 7. Финиш на отметке 2 при любом порядке шагов.', true);
  } else {
    say('Выбери следующий шаг. Каждую кнопку можно нажать один раз за маршрут.');
  }
}
setup(`<div class="pick"></div>
  <svg viewBox="0 0 480 180" text-anchor="middle" font-size="16" aria-hidden="true"></svg>
  <div class="math"></div><div class="notelet last"></div>
  <div class="row"><button type="button" class="again">Другой порядок</button></div>`, () => {
    if (!choices) {
      choices = buttons(steps.map(signed), 'Выбери шаг', i => { route.push(i); draw(); });
      get('.pick').append(choices);
    }
    route = [];
    last = '';
    draw();
  });
get('.again').onclick = () => {
  last = get('.math').textContent;
  route = [];
  draw();
  choices.firstChild.focus({preventScroll:true});
};
