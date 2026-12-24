const speeds = [1, 2, 4];
const X = t => 46 + 22 * t, Y = h => 248 - 11 * h;
const label = (x,y,v,anchor='middle',fill='#bccde2') =>
  `<text x="${x}" y="${y}" fill="${fill}" text-anchor="${anchor}" font-size="15">${v}</text>`;
let speed, hours, setHours;
function render() {
  const until = 20 / speed;
  get('input').parentElement.querySelector('b').textContent = 't = ' + hours + ' ч';
  get('input').nextElementSibling.disabled = hours === until;
  const h = 20 - speed * hours;
  let ink = '';
  for(let n = 0; n <= 20; n += 2) {
    ink += `<path d="M${X(n)} 28V248 M46 ${Y(n)}H486" stroke="${n ? '#2c3c4e' : '#9db1c7'}" stroke-width="${n ? 1 : 2}" fill="none"/>`;
    ink += label(X(n),271,n) + label(30,Y(n)+5,n,'end');
  }
  ink += label(46,17,'h, см','start') + label(495,253,'t, ч','start');
  for (const v of [...speeds.filter(v => v !== speed), speed]) {
    ink += `<path d="M46 28 L${X(20/v)} 248" fill="none" stroke="${v === speed ? '#ffbe56' : '#748296'}" stroke-width="${v === speed ? 3 : 1.7}" ${v === speed ? '' : 'stroke-dasharray="5 5"'}/>`;
  }
  ink += `<path d="M46 ${Y(h)}H${X(hours)}V248" stroke="#6dbbff" stroke-width="2.5" fill="none"/>
          <circle cx="${X(hours)}" cy="${Y(h)}" r="6" fill="#8fe6ad" stroke="#102233" stroke-width="2"/>`;
  get('svg').innerHTML = ink;
  get('.math').textContent = 'h = 20 − ' + speed + ' · ' + hours + ' = ' + h + ' см';
  all('.speeds button').forEach((b,i) => mark(b,speeds[i] === speed));
  if (h === 8) return say('Нашли 8 см через ' + hours + ' ч. Свеча потеряла 12 см. Смени скорость и сравни время.', true);
  if (hours === until) return say('Свеча догорела. Точка попала на ось времени. Дальше этот график не продолжаем.',true);
  say('Высота ' + (h > 8 ? 'пока больше' : 'уже меньше') + ' 8 см. Попробуй ' + (h > 8 ? 'более поздний' : 'более ранний') + ' момент.');
}
function setSpeed(v) {
  speed = v;
  get('input').max = 20 / speed;
  setHours(Math.min(hours, 20 / speed));
}
function reset() {
  if (!setHours) {
    setHours = slider('t', 0, 20, n => { hours = n; render(); });
    get('.speeds').append(buttons(speeds.map(n => n + ' см/ч'), 'Скорость горения', i => setSpeed(speeds[i])));
  }
  hours = 2;
  setSpeed(2);
}
setup('<div class="speeds"></div><div class="math"></div><svg viewBox="0 0 540 284" role="img" aria-label="Высота свечи в зависимости от времени"></svg>' +
  '<div class="notelet">Золотая линия — выбранная свеча. Пунктир — две другие. Время можно менять до конца горения.</div>', reset);
