let wide, tall, w, h;
function grid(x, y, a, b, label) {
  const cols = 3*a, rows = 2*b, side = 24, width = side*cols, height = side*rows;
  let code = '<rect x="'+x+'" y="'+y+'" width="'+width+'" height="'+height+'" fill="#5ba8f5" fill-opacity=".12"/>' +
    '<rect x="'+x+'" y="'+y+'" width="'+(side*a)+'" height="'+(side*b)+'" fill="#ffb64b" fill-opacity=".68"/>';
  for (let i=1; i<cols; i++) code += '<path d="M'+(x+i*side)+' '+y+'v'+height+'" stroke="'+(i%a ? '#919fb3' : '#def1ff')+'" stroke-width="'+(i%a ? 1 : 2)+'"/>';
  for (let i=1; i<rows; i++) code += '<path d="M'+x+' '+(y+i*side)+'h'+width+'" stroke="'+(i%b ? '#919fb3' : '#def1ff')+'" stroke-width="'+(i%b ? 1 : 2)+'"/>';
  return code + '<rect x="'+x+'" y="'+y+'" width="'+width+'" height="'+height+'" stroke="#def1ff" stroke-width="2" fill="none"/>'+
    '<g text-anchor="middle" font-size="17"><text x="'+(x+width/2)+'" y="'+(y-13)+'">'+cols+'</text>' +
    '<text x="'+(x-16)+'" y="'+(y+height/2+6)+'">'+rows+'</text><text x="'+(x+width/2)+'" y="211">'+label+
    '</text><text x="'+(x+width/2)+'" y="236">'+(cols*rows)+' см²</text></g>';
}
function draw() {
  get('svg').innerHTML = grid(46,128,1,1,'Было') + grid(302-36*w,176-48*h,w,h,'Стало');
  get('.math').textContent = '6 · '+w+' · '+h+' = '+(6*w*h)+' см²';
  const result = w === 1 && h === 1 ? 'Копия пока такая же. Увеличь ширину вдвое.' :
    w === h ? 'Отношение сторон по-прежнему 3 : 2. Обе длины выросли в '+w+' раза, а площадь — в '+(w*h)+' '+(w*h===4?'раза.':'раз.') :
      'Теперь отношение сторон '+(3*w)+' : '+(2*h)+' вместо 3 : 2. На месте одной золотой клетки теперь прямоугольник '+w+' × '+h+'. Площадь всей фигуры тоже выросла в '+(w*h)+' '+(w*h<5?'раза.':'раз.');
  say(result, w===h && w>1);
}
setup('<svg viewBox="0 0 454 253" role="img" aria-label="Прямоугольник и его копия на сантиметровой сетке"></svg>'+
  '<div class="notelet">Сторона клетки — 1 см. Золотым отмечена одна исходная клетка и её копия.</div><div class="math"></div>', () => {
  if (!wide) {
    tall = slider('Во сколько раз увеличить высоту', 1, 3, n => { h=n; draw(); });
    wide = slider('Во сколько раз увеличить ширину', 1, 3, n => { w=n; draw(); });
  }
  h=1;
  wide(1);
  tall(1);
});
