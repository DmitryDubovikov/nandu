let change;
setup(`<svg viewBox="0 0 420 322" role="img" aria-label="Треугольник MNR в прямоугольнике восемь на шесть и три отсекаемых уголка"></svg>
  <div class="math"></div>`, () => {
  if (!change) change = slider('Высота M над нижней стороной', 1, 5, draw);
  change(2);
});
function draw(h) {
  const y = 292 - 44*h;
  const top = 8*(6-h)/2, left = 4*h/2, right = 4*6/2;
  const rest = 48 - top - left - right;
  const violet = '#c58af9', gold = '#f0a83c', green = '#5fd38d', blue = '#5ba8f5';
  const area = (points, color) =>
    `<polygon points="${points}" fill="${color}" fill-opacity=".32" stroke="${color}" stroke-width="2" stroke-linejoin="round"/>`;
  const grid = Array.from({length:7},(_,i) => `M${78+44*i} 28v264`).join('') +
               Array.from({length:5},(_,i) => `M34 ${72+44*i}h352`).join('');
  const label = (x,y,t) =>
    `<text x="${x}" y="${y}" font-size="17" text-anchor="middle" style="paint-order:stroke;stroke:#14202d;stroke-width:3px">${t}</text>`;
  get('svg').innerHTML = `
    <path d="${grid}" stroke="#5e7084" fill="none"/>
    ${area('34,28 386,28 34,'+y, violet)}
    ${area('34,292 210,292 34,'+y, gold)}
    ${area('386,28 386,292 210,292', green)}
    ${area('34,'+y+' 210,292 386,28', blue)}
    ${label(16,y+5,'M')}${label(210,315,'N')}${label(387,20,'R')}
    ${label(108,34+(y-28)*.33,top)}
    ${label(78,298-(292-y)*.34,left)}
    ${label(330,210,right)}
    ${label(210,(320+y)/3+6,rest)}`;
  const ink = (n,c) => `<span style="color:${c}">${n}</span>`;
  get('.math').innerHTML = `S(MNR) = 48 − ${ink(top,violet)} − ${ink(left,gold)} − ${ink(right,green)} = ${ink(rest,blue)}`;
  if (rest === 20) {
    say('Верно! Справа катеты всегда 4 и 6, площадь равна 12. За шаг вверх верхний уголок теряет 4 клетки, нижний слева получает 2. Синему достаются ещё 2.', true);
  } else {
    say(rest < 20 ? 'Площадь пока меньше 20. Подними M на один шаг. Как изменятся площади двух левых уголков?' :
        'Площадь больше 20. Опусти M на один шаг и проверь, сколько клеток потеряет синий треугольник.');
  }
}
