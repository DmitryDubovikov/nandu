const islands = [1,2,3,4,5,6,7];
const xy = [null,[32,134],[158,37],[158,231],[284,134],[410,37],[410,231],[536,134]];
const bridges = ['12','13','24','34','45','46','57','67'];
const found = new Set();
let pair;
function draw() {
  const swap = n => pair.length===2 && pair.includes(n) ? pair[1-pair.indexOf(n)] : n;
  const fresh = [];
  let svg = '';
  for (const e of bridges) {
    const [a,b] = e.split('').map(Number);
    const [x,y] = xy[a], [u,v] = xy[b];
    const current = [swap(a),swap(b)].sort().join('');
    const changed = !bridges.includes(current);
    if (changed) fresh.push(current);
    svg += `<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${changed?'#f2686c':'#91a7bc'}" stroke-width="${changed?6:3}"/>`;
  }
  islands.forEach(n => {
    const [x,y] = xy[n];
    const ink = pair.includes(n) ? '#f0a83c' : '#cfdae6';
    svg += `<circle cx="${x}" cy="${y}" r="24" fill="#142133" stroke="${ink}" stroke-width="3"/>
      <text x="${x}" y="${y+7}" text-anchor="middle" font-size="22">${swap(n)}</text>`;
  });
  get('svg').innerHTML = svg;
  all('.islands button').forEach((b,i) => mark(b,pair.includes(i+1)));
  get('.math').textContent = pair.length===2 ? `Обмен ${pair[0]} ↔ ${pair[1]}` : 'Схема до обмена';
  if (pair.length===0) say('Выбери первый остров. Сравни, куда ведут мосты с разных островов.');
  else if (pair.length===1) say('Выбери второй остров. Нажатие на тот же номер отменит выбор.');
  else if (fresh.length) {
    say(`Красным отмечены новые пары. Например, раньше между ${fresh[0][0]} и ${fresh[0][1]} моста не было. Проверь другой обмен.`);
  } else {
    found.add([...pair].sort().join(' ↔ '));
    say(found.size===2 ? 'Оба обмена найдены. Любой обход останется возможным, если заменить в нём номера выбранной пары. Повторный обмен вернёт прежний обход.' :
      'Все связи сохранились! У этих островов одни и те же соседи. Попробуй найти ещё одну такую пару.',true);
  }
  get('.notelet').textContent = found.size ? 'Подходящие обмены — '+[...found].join(', ') : 'Каждый обмен начинаем с исходной схемы.';
}
function reset() {
  pair = [];
  found.clear();
  draw();
}
setup('<svg viewBox="0 0 568 268" style="max-width:510px" role="img" aria-label="Номера островов и мосты между ними"></svg>' +
  '<div class="math"></div><div class="islands"></div><div class="notelet"></div>', reset);
get('.islands').append(buttons(islands,'Номера для обмена',i => {
  if (pair.length===2) pair = [];
  if (pair[0]===i+1) pair = []; else pair.push(i+1);
  draw();
}));
reset();
