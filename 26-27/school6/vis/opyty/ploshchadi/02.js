let move;
function draw(n) {
  // Сетка шириной 12 см. Точки A и B на третьей и девятой отметках.
  const x = 42 + 34*n, A = 144, B = 348, y = 170;
  const atEnd = x === A || x === B, inside = A < x && x < B;
  let svg = '';
  for (let i = 0; i <= 12; i++) svg += '<path stroke="#37465d" d="M'+(42+34*i)+' 34V170"/>';
  for (let j = 0; j <= 4; j++) svg += '<path stroke="#37465d" d="M42 '+(34+34*j)+'H450"/>';
  svg += '<path d="M42 170H450" stroke="#aab9d4" stroke-dasharray="5 5"/>';
  if (!atEnd) {
    const side = inside || x < A ? A : B;
    svg += '<polygon points="'+side+',170 '+x+',170 '+x+',34" fill="'+(inside ? '#ffc367' : '#f58c94')+
      '" fill-opacity=".34" stroke="'+(inside ? '#ffc367' : '#f58c94')+'"/>';
  }
  const p = inside ? x : A;
  svg += '<polygon points="'+p+',170 '+B+',170 '+x+',34" fill="#5ba8f5" fill-opacity=".35"/>' +
    '<polygon points="144,170 348,170 '+x+',34" fill="none" stroke="#edf2ff" stroke-width="2.5"/>';
  const dir = x <= A ? 12 : -12;
  svg += '<path d="M'+x+' 34V170" stroke="#7ae5b5" stroke-width="2.5" stroke-dasharray="6 4"/>' +
    '<path d="M'+x+' 158h'+dir+'v12" stroke="#7ae5b5" fill="none" stroke-width="2"/>' +
    '<g text-anchor="middle" font-size="16"><text x="'+x+'" y="23">C</text>' +
    '<text x="144" y="192">'+(x===A ? 'A = H' : 'A')+'</text>' +
    '<text x="348" y="192">'+(x===B ? 'B = H' : 'B')+'</text>' +
    (atEnd ? '' : '<text x="'+x+'" y="192" fill="#7ae5b5">H</text>') +
    '<text x="246" y="218">AB = 6 см · CH = 4 см</text></g>';
  get('svg').innerHTML = svg;
  const ah = Math.abs(n-3), bh = Math.abs(n-9);
  const large = Math.max(ah,bh), small = Math.min(ah,bh);
  const calc = inside ? ah+' · 4 : 2 + '+bh+' · 4 : 2 = '+(2*ah)+' + '+(2*bh)
    : atEnd ? '6 · 4 : 2' : large+' · 4 : 2 − '+small+' · 4 : 2 = '+(2*large)+' − '+(2*small);
  get('.math').textContent = calc+' = 12 см²';
  say(inside ? 'H между A и B. Складываем площади золотого и синего треугольников.' :
    atEnd ? 'Высота совпала с катетом '+(x === B ? 'BC' : 'AC')+'. Получился один прямоугольный треугольник.' :
    'H за точкой '+(x < A ? 'A' : 'B')+'. Из площади '+(x < A ? 'BHC' : 'AHC')+
    ' вычитаем площадь красного треугольника '+(x < A ? 'AHC' : 'BHC')+'. Синий ABC по-прежнему занимает 12 см².', atEnd);
}
setup('<svg viewBox="0 0 492 230" role="img" aria-label="Высота CH к основанию AB и разбиение по высоте"></svg><div class="math"></div>', () => {
  if (!move) move = slider('Клеток до C от левого края сетки', 0, 12, draw);
  move(5);
});
