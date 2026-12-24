let setD, setH, d, h;
function draw() {
  const D = 55 + d*46, y = 310 - 46*h, x = 308;
  const a = d*h/2, b = (8-d)*h/2;
  const fmt = n => String(n).replace('.', ',');
  let ticks = '';
  for(let i=1;i<8;i++) ticks += '<path stroke="#aebcd0" d="M'+(55+46*i)+' 310v5"/>';
  get('svg').innerHTML =
    '<polygon points="55,310 '+x+','+y+' '+D+',310" fill="#ffb84a" fill-opacity=".36" stroke="#ffb84a" stroke-width="2"/>'+
    '<polygon points="423,310 '+x+','+y+' '+D+',310" fill="#60b3ff" fill-opacity=".36" stroke="#60b3ff" stroke-width="2"/>'+
    '<path d="M'+D+' 310L'+x+' '+y+'" stroke="#f2f6ff" stroke-width="3"/>' +
    '<path d="M308 '+y+'V310" stroke="#76edc4" stroke-width="2" stroke-dasharray="6 5"/>' +
    '<path d="M308 300h10v10" fill="none" stroke="#76edc4" stroke-width="2"/>'+ticks+
    '<g text-anchor="middle" font-size="17"><text x="'+x+'" y="'+(y-12)+'">B</text>' +
    '<text x="55" y="333">A</text><text x="'+D+'" y="333">D</text><text x="423" y="333">C</text>' +
    '<text x="'+((55+D)/2)+'" y="355" fill="#ffc266">'+d+' см</text>' +
    '<text x="'+((D+423)/2)+'" y="355" fill="#8ecbff">'+(8-d)+' см</text></g>';
  get('.calc').innerHTML = '<div style="color:#ffc266">S(ABD) = '+d+' · '+h+' : 2 = '+fmt(a)+' см²</div>'+
    '<div style="color:#8ecbff">S(DBC) = '+(8-d)+' · '+h+' : 2 = '+fmt(b)+' см²</div>';
  say(a === b ? 'Поровну! BD — медиана. Измени высоту и сравни площади снова.' :
    a === 3*b ? 'Слева втрое больше! Отношение площадей 3 : 1 при любой высоте.' :
    'Площади относятся как '+d+' : '+(8-d)+'. '+(a<b ? 'Слева меньше.' : 'Справа меньше.'), a === b || a === 3*b);
}
setup('<svg viewBox="0 0 478 370" role="img" aria-label="Треугольник ABC с подвижной точкой D на стороне AC"></svg>'+
  '<div class="calc math"></div>', () => {
  if (!setD) {
    setH = slider('Высота, см', 2, 6, n => { h = n; draw(); });
    setD = slider('AD, см', 1, 7, n => { d = n; draw(); });
  }
  h = 3;
  setD(2);
  setH(3);
});
