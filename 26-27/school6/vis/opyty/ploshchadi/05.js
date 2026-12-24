const areas = [100, 106, 64, 90];
let goal, setSide;
const options = buttons(areas.map(n => n+' см²'), 'Площадь квадрата', i => choose(i));
function choose(i) {
  goal = areas[i];
  Array.from(options.children).forEach((b,k) => mark(b, k===i));
  setSide(5);
}
function draw(n) {
  const square = n*n, larger = (n+1)*(n+1);
  const match = square===goal, between = square<goal && goal<larger;
  // Раскладываем заданное число плиток рядами длиной n.
  // Лишние плитки выносим вправо, пустые места оставляем в квадрате.
  const x = 70, y = 26, cell = 18;
  let tiles = '';
  for(let k=0; k<Math.max(square,goal); k++) {
    const extra = k>=square, empty = k>=goal;
    const col = extra ? (k-square)%9 : k%n;
    const row = extra ? Math.floor((k-square)/9) : Math.floor(k/n);
    tiles += '<rect x="'+((extra ? 325 : x)+cell*col)+'" y="'+(y+cell*row)+'" width="17" height="17" fill="'+
      (extra ? '#ffba54' : empty ? '#35455a' : match ? '#65ddb5' : '#62b2f9')+'"/>';
  }
  const edge = cell*n;
  get('svg').innerHTML = tiles+'<path d="M'+(x-1)+' '+(y-1)+'h'+(edge+1)+'v'+(edge+1)+'h-'+(edge+1)+'Z" stroke="#e0ebfd" stroke-width="1.5" fill="none"/>' +
    '<g font-size="16" text-anchor="middle"><text x="'+(x+edge/2)+'" y="17">'+n+' см</text>' +
    '<text x="39" y="'+(y+edge/2+5)+'">'+n+' см</text><text x="406" y="17">'+
    (square<goal ? 'Лишних клеток · '+(goal-square) : match ? 'Точно!' : 'Не хватает '+(square-goal))+'</text></g>';
  get('.math').textContent = n+' · '+n+' = '+square+' см²';
  say(match ? 'Все клетки уложены в квадрат. √'+goal+' = '+n+'.' :
    between ? n+'² = '+square+' < '+goal+' < '+larger+' = '+(n+1)+'². Между '+n+' и '+(n+1)+' нет целого числа. Сторону нельзя выразить целым числом сантиметров.' :
    square<goal ? 'Квадрат мал. Увеличь сторону на 1 см и попробуй снова.' :
      'Есть пустые клетки. Уменьши сторону на 1 см.', match||between);
}
setup('<div class="choices"></div><svg viewBox="0 0 510 258" role="img" aria-label="Квадрат из сантиметровых клеток и остаток"></svg>'+
  '<div class="math"></div>', () => {
  if(!setSide) {
    get('.choices').append(options);
    setSide = slider('Сторона, см', 5, 12, draw);
    lab.prepend(get('.choices'));
  }
  choose(0);
});
