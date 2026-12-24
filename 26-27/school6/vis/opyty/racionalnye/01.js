const fmt = n => String(n).replace('-', '−');
const x = n => 240 + 34 * n;
const axis = Array.from({length: 13}, (_, i) => {
  const u = x(i - 6);
  return `<path d="M${u} 64v12" stroke="#99adc4"/>
    <text x="${u}" y="98">${fmt(i - 6)}</text>`;
}).join('');
let setPoint, a, count;

function draw() {
  const reflected = count % 2 === 1;
  const b = reflected ? -a : a;
  const label = !count ? 'старт' : !a ? 'точки совпали' : reflected ? 'отражение' : 'вернулись';
  const display = a < 0 ? '(' + fmt(a) + ')' : fmt(a);
  get('svg').innerHTML = `
    <path d="M16 70H465l-8 -5m8 5l-8 5M240 36V78" stroke="#9db4ca" stroke-width="2" fill="none"/>
    ${axis}
    <path d="M240 70H${x(b)}" stroke="#c19eff" stroke-width="5"/>
    <circle cx="${x(a)}" cy="70" r="8" stroke="#ffbc60" stroke-width="3" fill="none"/>
    <circle cx="${x(b)}" cy="70" r="5" fill="${reflected ? '#72d9ab' : '#ffbc60'}"/>
    <text x="${Math.max(80, Math.min(x(b), 400))}" y="25" fill="${reflected ? '#72d9ab' : '#ffbc60'}">${label}</text>`;
  get('.math').textContent = count && !reflected ?
    `−(−${display}) = ${fmt(a)}    |${fmt(a)}| = ${Math.abs(a)}` : !reflected ? `|${fmt(a)}| = ${Math.abs(a)}` :
    `−${display} = ${fmt(b)}    |${fmt(b)}| = |${fmt(a)}| = ${Math.abs(a)}`;
}
setup(`<svg viewBox="0 0 480 112" text-anchor="middle" font-size="17" aria-hidden="true"></svg>
  <div class="math"></div><div class="row"><button type="button" class="mirror">Отразить</button></div>`,
  () => {
    if (!setPoint) setPoint = slider('Число', -6, 6, v => {
      a = v;
      count = 0;
      draw();
      say('Где окажется точка после отражения в нуле?');
    });
    setPoint(-4);
  });
get('.mirror').onclick = () => {
  count++;
  draw();
  say(a === 0 ? 'Ноль остаётся на месте при каждом отражении.' :
    count % 2 ? 'Точка сменила сторону. Расстояние до нуля осталось прежним. Отрази ещё раз.' :
      'Второе отражение вернуло точку на место.', true);
};
