const points = [[85,35],[85,122],[85,209],[210,122],[335,35],[335,122],[335,209]];
const names = ['l₁','l₂','l₃','x','r₁','r₂','r₃'];
const links = [[0,1,2],[4,5,6],[1,3,5]];
const colors = ['#62b3ff','#64dc99','#bd9bf6'];
let on;

function draw() {
  const counts = points.map((_, j) => links.filter((line, i) => on[i] && line.includes(j)).length);
  const total = counts.reduce((a,b) => a + b, 0);
  const twice = names.filter((_, i) => counts[i] === 2);
  const rails = links.map(([a,,b], i) => {
    const [x,y] = points[a], [u,v] = points[b];
    return '<line x1="'+x+'" y1="'+y+'" x2="'+u+'" y2="'+v+'" stroke="'+
      (on[i] ? colors[i] : '#394c61')+'" stroke-width="'+(on[i] ? 10 : 3)+'"/>';
  });
  const jars = points.map(([x,y], i) => {
    const n = counts[i];
    const col = ['#54687f','#83c8ff','#ffc05c'][n];
    return '<g transform="translate('+x+' '+y+')"><circle r="25" fill="#142232" stroke="'+col+
      '" stroke-width="3"/><text text-anchor="middle" y="7" font-size="21" style="fill:'+col+'">'+n+
      '</text><text x="31" y="-12" font-size="18">'+names[i]+'</text></g>';
  });
  const chart = get('svg');
  chart.innerHTML = rails.join('') + jars.join('');
  chart.setAttribute('aria-label', names.map((s, i) => s + ' учтено ' + counts[i] + ' раз').join(', '));
  all('.row button').forEach((b,i) => mark(b, on[i]));
  get('.math').textContent = 'Слагаемых '+total+' · разных мест '+(total - twice.length);
  if (!total) say('Число в кружке показывает, сколько раз мы учли банку. Включи одну линию.');
  else if (total === 9) say('Семь мест и ещё раз '+twice.join(' и ')+'. Что останется, если из 40 вычесть сумму номеров всех семи банок?', true);
  else if (twice.length) say('Уже дважды учтено место '+twice[0]+'. Включи ещё одну стойку и найди второе такое место.');
  else if (total === 6) say('Стойки не пересекаются. Какие места среднего ряда ты уже учёл?');
  else say('На линии три места. Добавь вторую линию. Есть ли у них общая банка?');
}
function reset() {
  on = [false,false,false];
  draw();
}
setup('<svg viewBox="0 0 420 244" role="img" style="max-width:420px"></svg><div class="math"></div>', reset);
get('svg').before(buttons(['Левая стойка','Правая стойка','Средний ряд'], 'Какие линии считать', i => {
  on[i] = !on[i];
  draw();
}));
reset();
