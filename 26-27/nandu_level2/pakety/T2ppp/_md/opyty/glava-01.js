// Отрезок между рядами измеряем с обеих сторон, от одного левого края.
let shortSide = 2, longSide = 4;
let setShort, setLong;
function draw() {
  const a = shortSide, b = longSide;
  const valid = a < b, match = 4*a === 3*b;
  const u = 17, y = 126, x = 225 - u*Math.max(4*a,3*b)/2;
  let svg = '';
  function row(n, w, h, start, color) {
    for (let i = 0; i < n; i++) {
      const left = x+i*w*u;
      svg += '<rect x="'+left+'" y="'+start+'" width="'+(w*u)+'" height="'+(h*u)+
        '" fill="'+color+'" fill-opacity=".22" stroke="'+color+'" stroke-width="2"/>';
      svg += '<text x="'+(left+w*u/2)+'" y="'+(start+h*u/2+5)+'" text-anchor="middle">'+w+'</text>';
    }
  }
  row(3,b,a,y-u*a,'#5fd38d');
  row(4,a,b,y,'#5ba8f5');
  for (let i = 0; i <= Math.max(4*a,3*b); i++) {
    svg += '<path d="M'+(x+u*i)+' '+(y-4)+'v8" stroke="#c6d1df"/>';
  }
  const near = x+u*Math.min(3*b,4*a), gap = Math.abs(3*b-4*a);
  if (gap) svg += '<path d="M'+near+' '+y+'h'+(u*gap)+'" stroke="#ffbb52" stroke-width="4"/>';
  get('svg').innerHTML = svg;
  get('.math').textContent = 'Сверху 3 · '+b+' = '+(3*b)+'     Снизу 4 · '+a+' = '+(4*a);
  if (!valid) say('Для стоячей детали нижняя сторона должна быть короче боковой. Сравни свои числа.');
  else if (!match) say((4*a < 3*b ? 'Верхний' : 'Нижний')+' ряд длиннее. Разница в кирпичах равна '+gap+'. Смотри на золотой отрезок.');
  else if (a === 3) say('Края совпали! Одна и та же длина 12 делится и на 3, и на 4. А если удвоить обе стороны детали?', true);
  else say('Ряды совпали. Попробуй уменьшить обе стороны вдвое. Сохранилось ли равенство?',true);
}
function reset() {
  if (!setShort) return;
  setShort(2);
  setLong(4);
}
setup('<svg viewBox="0 0 450 273" role="img" aria-label="Три детали сверху, четыре снизу"></svg>'+
      '<div class="math" style="white-space:pre-wrap"></div>', reset);
setLong = slider('Длинная сторона',2,8,n=>{longSide=n;draw()});
setShort = slider('Короткая сторона',1,6,n=>{shortSide=n;draw()});
reset();
