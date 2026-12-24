let width, depth, corner, setWidth, setDepth;
setup(`<div class="place"></div>
  <svg viewBox="0 0 504 297" role="img" aria-label="Прямоугольный вырез на верхней стороне листа">
    <g class="sheet"></g>
    <g font-size="17" text-anchor="middle">
      <text x="252" y="289">12</text><text x="477" y="152">7</text>
    </g>
  </svg><div class="math"></div><div class="notelet">Пунктиром отмечен прежний край. Все длины в сантиметрах.</div>`, reset);
function reset() {
  width = 4; depth = 2; corner = 0;
  if (!setDepth) {
    setDepth = slider('Глубина, см', 1, 5, n => {depth = n; draw(true);});
    setWidth = slider('Ширина, см', 2, 8, n => {width = n; draw(true);});
    get('.place').append(buttons(['Посередине', 'В углу'], 'Положение выреза', i => {corner=i; draw(true);}));
  }
  setWidth(width); setDepth(depth);
  draw(false);
}
function draw(changed) {
  all('.place button').forEach((b,i) => mark(b,corner===i));
  const a = corner ? 48 : 252 - 17*width, b = a + 34*width, y = 28 + 34*depth;
  const start = corner ? y : 28, end = corner ? '' : 'V28';
  get('.sheet').innerHTML = `<path d="M48 ${start}V266H456V28H${b}V${y}H${a}${end}Z" fill="#233e57" stroke="#a1b3c6" stroke-width="2"/>
    <g stroke-width="4" fill="none">
      <path d="M${a} 28H${b}" stroke="#5ba8f5" stroke-dasharray="6 4"/>
      <path d="M${a} ${y}H${b}" stroke="#5ba8f5"/>
      <path d="M${a} 28V${y}" stroke="#f0a83c" stroke-dasharray="${corner ? '6 4' : 'none'}"/>
      <path d="M${b} 28V${y}" stroke="#f0a83c"/>
    </g>
    <g font-size="17" text-anchor="middle">
      <text x="${(a+b)/2}" y="${y+23}">${width}</text>
      <text x="${b+16}" y="${(28+y)/2+5}">${depth}</text>
    </g>`;
  get('.math').textContent = !changed ? 'До выреза P = 2 · (12 + 7) = 38 см' :
    'P = 38 + ' + width + ' − ' + width + ' + ' + depth + (corner ? ' − ' : ' + ') + depth + ' = ' + (corner ? 38 : 38+2*depth) + ' см';
  if (!changed) say('Сначала измени ширину выреза. Сравни длины двух синих отрезков.');
  else if (corner) say('В углу убрали по одному отрезку каждого цвета и добавили по одному такой же длины. Периметр прежний!',true);
  else say('Синие отрезки заменили друг друга. Периметр вырос на две стенки, всего на ' + 2*depth + ' см. Проверь, что будет в углу.');
}
