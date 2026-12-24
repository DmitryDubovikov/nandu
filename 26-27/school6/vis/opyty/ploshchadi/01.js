const names = ['Слева сверху', 'Справа сверху', 'Справа снизу'];
const colors = ['#c29afa', '#64dbe8', '#ffa3bc'];
const fmt = x => String(x).replace('.', ',');
let x, removed, move;
const controls = buttons(names, 'Какой угол убрать или вернуть?', i => {
  removed[i] = !removed[i];
  draw();
});
function draw() {
  const legs = [[x, 4], [6-x, 3], [6, 1]];
  const areas = legs.map(([a, b]) => a*b/2);
  const L = 87 + x*44;
  const corners = ['87,31 ' + L + ',31 87,207', L + ',31 351,31 351,163', '87,207 351,207 351,163'];
  const triangle = '87,207 ' + L + ',31 351,163';
  let shape = '<rect x="87" y="31" width="264" height="176" fill="none" stroke="#689ad1" stroke-width="2"/>';
  for (let i = 1; i < 6; i++) shape += '<path d="M'+(87+44*i)+' 31v176" stroke="#43536d"/>';
  for (let j = 1; j < 4; j++) shape += '<path d="M87 '+(31+44*j)+'h264" stroke="#43536d"/>';
  let total = 24, expression = '24', todo = 0;
  areas.forEach((area,i) => {
    const b = controls.children[i];
    b.disabled = area === 0;
    mark(b, area > 0 && removed[i]);
    b.textContent = area ? (removed[i] ? 'Вернуть' : 'Убрать') + ' №' + (i+1) : 'Нет №' + (i+1);
    b.setAttribute('aria-label', b.textContent + '. ' + names[i]);
    if (!area) return;
    if (removed[i]) {
      total -= area;
      expression += ' − ' + fmt(area);
    } else {
      todo++;
      shape += '<polygon points="'+corners[i]+'" fill="'+colors[i]+'" fill-opacity=".38"/>';
    }
  });
  shape += '<polygon points="'+triangle+'" stroke="#ffbe56" stroke-width="2.4" fill="#ffbe56" fill-opacity=".27"/>';
  shape += '<g font-size="16" text-anchor="middle"><text x="'+L+'" y="22">L</text>' +
    '<text x="75" y="225">K</text><text x="368" y="168">M</text><text x="219" y="230">6 см</text>' +
    '<text x="46" y="123">4 см</text></g>';
  get('svg').innerHTML = shape;
  get('.corner-areas').innerHTML = legs.map(([a,b],i) => '<div style="color:'+colors[i]+'">№'+(i+1)+' · '+names[i]+
    (areas[i] ? ' — '+a+' · '+b+' : 2 = '+fmt(areas[i])+' см²' : ' · нет угла')+'</div>').join('');
  get('.math').textContent = expression + (total === 24 ? '' : ' = '+fmt(total)) + ' см²';
  const clue = x === 0 ? 'Слева сверху угол исчез. ' : x === 6 ? 'Справа сверху угол исчез. ' : '';
  say(clue + (todo ? 'Убери все цветные углы. Сейчас посчитана вся закрашенная часть.' :
    'Остался KLM. Его площадь ' + fmt(total) + ' см². ' + (x === 3 ? 'Сначала было 11 см². Площадь уменьшилась на половину клетки.' : 'Теперь измени положение L.')), !todo);
}
setup('<svg viewBox="0 0 438 240" role="img" aria-label="Треугольник KLM в прямоугольнике из 24 клеток"></svg>' +
  '<div class="corner-areas" style="text-align:center"></div><div class="controls"></div><div class="math"></div>', () => {
  if (!move) {
    get('.controls').append(controls);
    move = slider('Клеток слева до L', 0, 6, value => { x = value; draw(); });
  }
  removed = [false, false, false];
  move(2);
});
