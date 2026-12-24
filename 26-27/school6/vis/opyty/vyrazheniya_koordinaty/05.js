const factors = [-6, -2, 2, 6];
const X = x => 227 + 30 * x, Y = y => 207 - 30 * y;
const num = n => String(n).replace('-', '−');
const operand = n => n < 0 ? '(' + num(n) + ')' : num(n);
const ratio = (a,b) => {
  if (Number.isInteger(a/b)) return num(a/b);
  let p = Math.abs(a), q = Math.abs(b);
  while (q) [p,q] = [q,p % q];
  return (a*b < 0 ? '−' : '') + Math.abs(a)/p + '/' + Math.abs(b)/p;
};
const textAt = (x,y,v) => `<text x="${x}" y="${y}" text-anchor="middle" fill="#b1c4d9" font-size="15">${v}</text>`;
let inverse, k, x, move;
function render() {
  all('.kind button').forEach((b,i) => mark(b,i===Number(inverse)));
  all('.coefficient button').forEach((b,i) => mark(b,factors[i]===k));
  const rule = 'y = ' + num(k) + (inverse ? ' : x' : 'x');
  let ink = '';
  for (let i = -6; i <= 6; i++) {
    ink += `<path d="M${X(i)} 27V387 M47 ${Y(i)}H407" fill="none" stroke="${i ? '#2c3c4e' : '#9db1c7'}" stroke-width="${i ? 1 : 2}"/>`;
    ink += textAt(X(i),409,num(i)) + textAt(20,Y(i)+5,num(i));
  }
  ink += textAt(425,Y(0)+5,'x') + textAt(X(0),17,'y');
  if (inverse) {
    const min = Math.abs(k) / 6;
    for (const side of [-1,1]) {
      let d = '';
      for (let i=0; i<=200; i++) {
        const a = side*(min+(6-min)*i/200);
        d += (i===0?'M':' L') + X(a).toFixed(2) + ' ' + Y(k/a).toFixed(2);
      }
      ink += `<path d="${d}" fill="none" stroke="#ffbe56" stroke-width="3"/>`;
    }
  } else {
    const a = 6/Math.abs(k);
    ink += `<path d="M${X(-a)} ${Y(-k*a)}L${X(a)} ${Y(k*a)}" stroke="#ffbe56" stroke-width="3"/>`;
  }
  if (x || !inverse) {
    const y = inverse ? k/x : k*x;
    const val = inverse ? ratio(k,x) : num(y);
    const action = inverse ? ' : ' : ' · ';
    get('.math').textContent = rule + '     →     y = ' + num(k) + action + operand(x) + ' = ' + val;
    if (Math.abs(y) <= 6) {
      ink += `<path d="M${X(x)} 207 V${Y(y)} H227" stroke="#6dbbff" stroke-width="2.5" fill="none"/>
        <circle cx="${X(x)}" cy="${Y(y)}" r="6" fill="#8fe6ad" stroke="#102233" stroke-width="2"/>`;
      if (!x) say('При x = 0 произведение равно нулю. Прямая проходит через начало координат, хотя частное 0 : 0 найти нельзя.',true);
      else say((y>0 ? (x>0 ? 'I' : 'II') : (x>0 ? 'IV' : 'III')) + ' четверть. ' +
        (inverse ? 'Произведение x · y' : 'Частное y : x') + ' равно ' + num(k) + '. Поменяй знак числа k.',true);
    } else {
      const edge = y>0 ? 27 : 387;
      const sign = y>0 ? 1 : -1;
      ink += `<path d="M${X(x)} 207V${edge} M${X(x)-6} ${edge+sign*9} L${X(x)} ${edge} L${X(x)+6} ${edge+sign*9}" fill="none" stroke="#6dbbff" stroke-width="2.5"/>`;
      say('Точка за ' + (y>0 ? 'верхним' : 'нижним') + ' краем сетки. Её ордината равна ' + val + '. Приблизь x к нулю.');
    }
  } else {
    get('.math').textContent = rule + '     →     ' + num(k) + ' : 0 не определено';
    ink += '<path d="M227 27V387" stroke="#fe887e" stroke-width="2" stroke-dasharray="6 6"/>';
    say('Ноль не подходит. На вертикальной оси произведение x · y всегда равно нулю, а нам нужно ' + num(k) + '.');
  }
  get('svg').innerHTML = ink;
}
function reset() {
  inverse = false; k = 2;
  if (!move) {
    get('.kind').append(buttons(['Прямая', 'Обратная'], 'Вид пропорциональности', i => { inverse=Boolean(i); render(); }));
    get('.coefficient').append(buttons(factors.map(n=>'k = '+num(n)), 'Коэффициент пропорциональности', i => { k=factors[i]; render(); }));
    move = slider('x', -6, 6, n => { x=n; render(); });
  }
  move(2);
}
setup('<div class="kind"></div><div class="coefficient"></div><div class="math"></div>' +
  '<svg viewBox="0 0 446 420" style="max-width:425px" role="img" aria-label="График пропорциональности и точка с выбранной абсциссой"></svg>', reset);
