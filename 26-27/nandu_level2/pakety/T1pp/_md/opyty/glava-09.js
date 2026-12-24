// При перестановке долива сохраняем стартовый запас и результат прошлого опыта.
let amount, supply, which, day, setLitres;
const refill = ['Долив', 6];
const beds = [['Огурцы', -9], ['Помидоры', -11], ['Перцы', -4]];
const options = [[refill, ...beds], [...beds, refill]];
const last = ['', ''];
function draw() {
  const plan = options[which];
  const height = 4 * supply;
  get('svg').innerHTML =
    '<rect x="15" y="' + (145 - height) + '" width="102" height="' + height + '" fill="#5ba8f5" fill-opacity=".5"/>' +
    '<path d="M15 12 V145 H117 V12" fill="none" stroke="#a6d6ff" stroke-width="2"/>' +
    '<text x="66" y="170" text-anchor="middle">' + supply + ' л</text>' +
    plan.map(([name, n], i) => {
      const y = 12 + i * 41;
      return '<rect x="153" y="' + y + '" width="249" height="34" rx="6" fill="' +
        (i < day ? '#194232' : i === day ? '#4a3618' : '#1a2738') + '"/>' +
        '<text x="166" y="' + (y + 23) + '">' + (i + 1) + '. ' + name + '</text>' +
        '<text text-anchor="end" x="390" y="' + (y + 23) + '">' +
        (n > 0 ? '+' + n : '−' + (-n)) + ' л' + (i < day ? ' ✓' : '') + '</text>';
    }).join('');
  get('.notelet').textContent = last.filter(Boolean).join(' · ');
}
function runDay() {
  const [name, change] = options[which][day];
  const after = supply + change;
  const button = get('.next');
  if (after < 0) {
    last[which] = (which ? 'Долив в конце' : 'Долив в начале') + ' — остановка, день ' + (day + 1);
    button.disabled = true;
    say('Нужно ' + (-change) + ' л, есть только ' + supply + ' л. Полива не будет. ' +
      (which && amount >= 18 ? 'Поздний долив не успевает помочь.' : 'Добавь воды в начале и проверь ещё раз.'));
  } else {
    const msg = name + '. ' + supply + (change > 0 ? ' + ' : ' − ') + Math.abs(change) + ' = ' + after + ' л.';
    supply = after;
    day++;
    if (day === 4) {
      button.disabled = true;
      last[which] = (which ? 'Долив в конце' : 'Долив в начале') + ' — круг пройден';
      say(msg + (last[1 - which] ? ' Сравни оба порядка при том же запасе.' :
        ' Пройди круг с другим порядком.'), true);
    } else say(msg + ' Хватит ли воды на следующий шаг?');
  }
  draw();
}
function begin(k) {
  which = k;
  day = 0;
  supply = amount;
  all('.order button').forEach((b, i) => mark(b, which === i));
  get('.next').disabled = false;
  draw();
  say('Удастся ли закончить все четыре дня? Проверь по шагам.');
}
setup('<div class="order"></div><svg role="img" aria-label="Запас воды и порядок действий в круге" ' +
  'viewBox="0 0 410 180" style="max-width:480px"></svg><div class="row">' +
  '<button type="button" class="next">Пройти день</button></div><div class="notelet"></div>', () => {
    if (!setLitres) {
      get('.order').append(buttons(['Долив в начале', 'Долив в конце'], 'Порядок действий', begin));
      get('.next').onclick = runDay;
      setLitres = slider('Литров вначале', 14, 26, n => {
        amount = n;
        last.fill('');
        begin(which);
      });
    }
    which = 0;
    setLitres(18);
  });
