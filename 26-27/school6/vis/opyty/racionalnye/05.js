const fmt = v => String(v).replace('-', '−');
const gcd = (a, b) => b ? gcd(b, a % b) : a;
let setNum, setDen, p = 7, q = 4;
function draw() {
  const g = gcd(Math.abs(p), q);
  const n = p / g, d = q / g;
  const isInt = d === 1, isNat = isInt && n > 0;
  const value = isInt ? fmt(n) : fmt(n) + '/' + d;
  const raw = fmt(p) + '/' + q;
  get('.math').textContent = raw === value ? raw : raw + ' = ' + value;
  const y = isNat ? 151 : isInt ? 95 : 39;
  get('svg').innerHTML = `
    <rect x="8" y="6" width="464" height="191" rx="12" fill="#bd98ff" fill-opacity=".1" stroke="#bd98ff" stroke-width="2"/>
    <text x="26" y="39" fill="#d7bcfc">Рациональные</text>
    <rect x="32" y="62" width="416" height="122" rx="12" fill="#70acff" fill-opacity=".1" stroke="#70acff" stroke-width="2"/>
    <text x="53" y="95" fill="#9fd1ff">Целые</text>
    <rect x="56" y="118" width="368" height="53" rx="12" fill="#7edcad" fill-opacity=".1" stroke="#7edcad" stroke-width="2"/>
    <text x="76" y="151" fill="#97edc6">Натуральные</text>
    <text text-anchor="middle" x="344" y="${y}" fill="#ffbf68" font-weight="bold">${value}</text>`;
  say(!isInt ? 'Одна рамка. Числитель не делится на знаменатель без остатка.' :
    isNat ? 'Три рамки. Получилось целое число больше нуля.' :
      n === 0 ? 'Две рамки. Ноль — целое число. Натуральные числа в этом учебнике начинаются с единицы.' :
        'Две рамки. Получилось отрицательное целое число.', isNat);
}
setup(`<div class="math"></div><svg viewBox="0 0 480 205" font-size="19" aria-hidden="true"></svg>`,
  () => {
    if (!setNum) {
      setDen = slider('Знаменатель', 1, 6, v => { q = v; draw(); });
      setNum = slider('Числитель', -12, 12, v => { p = v; draw(); });
    }
    setNum(7);
    setDen(4);
  });
