const fmt = n => String(n).replace('-', '−');
const sub = (m,n) => fmt(m) + ' − ' + (n < 0 ? '(' + fmt(n) + ')' : n);
const x = n => 240 + 33*n;
const axis = Array.from({length: 13}, (_, i) => {
  const u = x(i - 6);
  return `<path d="M${u} 56v12" stroke="#99adc4"/>
    <text x="${u}" y="90">${fmt(i - 6)}</text>`;
}).join('');
let setA, setB, a = -5, b = 2;
function draw(swapped = false) {
  const d = b - a, tip = -Math.sign(d)*9;
  get('svg').innerHTML = `
    <path d="M16 62H465l-8 -5m8 5l-8 5" stroke="#9db4ca" stroke-width="2" fill="none"/>
    ${axis}
    <circle cx="${x(a)}" cy="62" r="8" stroke="#ffbd64" stroke-width="3" fill="none"/>
    <circle cx="${x(b)}" cy="62" r="5" fill="#7ed5f3"/>
    ${d ? `<text x="${x(a)}" y="25" fill="#ffbd64">A</text><text x="${x(b)}" y="25" fill="#7ed5f3">B</text>
      <path d="M${x(a)} 40H${x(b)}l${tip} -5m${-tip} 5l${tip} 5" stroke="#80c9ff" stroke-width="2.5" fill="none"/>` :
      `<text x="${x(a)}" y="37" fill="#7ed5f3">A = B</text>`}
    <path d="M${x(a)} 102v8H${x(b)}v-8" stroke="#c09bff" stroke-width="2" fill="none"/>
    <text x="${(x(a)+x(b))/2}" y="132" fill="#d6b6ff">${Math.abs(d)}</text>`;
  get('.math').textContent = 'A → B   ' + sub(b,a) + ' = ' + fmt(d);
  get('.dist').textContent = 'Расстояние   |' + fmt(d) + '| = ' + Math.abs(d);
  const ok = Math.abs(d) === 3 && a < 0 && b < 0;
  say(!d ? 'Точки совпали. И разность, и расстояние равны нулю.' :
    (ok ? 'Обе точки левее нуля, расстояние равно трём. ' : '') +
    (d > 0 ? 'От A к B идём вправо. ' : 'От A к B идём влево. ') +
    (swapped ? 'Направление сменилось, длина осталась прежней.' : 'Что изменится при обмене точек?'), ok || !d);
}
setup(`<svg viewBox="0 0 480 145" text-anchor="middle" font-size="18" aria-hidden="true"></svg>
  <div class="math"></div><div class="math dist"></div>
  <div class="row"><button type="button" class="swap">Поменять A и B местами</button></div>`,
  () => {
    if (!setA) {
      setB = slider('B', -6, 6, v => { b = v; draw(); });
      setA = slider('A', -6, 6, v => { a = v; draw(); });
    }
    setA(-5);
    setB(2);
  });
get('.swap').onclick = () => {
  const first = a;
  setA(b);
  setB(first);
  draw(true);
};
