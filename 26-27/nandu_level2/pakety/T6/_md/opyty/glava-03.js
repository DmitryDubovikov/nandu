const nodes = [1,2,3,4,5,6,7];
const pos = [null,[42,124],[166,124],[166,240],[42,240],[104,34],[308,194],[449,239]];
const edges = [[1,2],[2,3],[3,4],[4,1],[1,5],[2,5],[3,6],[6,7]];
const linked = (a,b) => edges.some(e => e.includes(a) && e.includes(b));
let stack, restoring, factors, record;
function neighbours(n) {
  return nodes.filter(v => v !== n && !stack.includes(v) && linked(n,v));
}
function draw(target) {
  let svg = '';
  for (const [a,b] of edges) {
    const [x,y] = pos[a], [u,v] = pos[b];
    const off = stack.includes(a) || stack.includes(b);
    const focus = [a,b].includes(target) && (!stack.includes(a===target?b:a));
    svg += `<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${focus?'#f0a83c':off?'#364355':'#cfdae6'}" stroke-width="${focus?5:3}" ${off?'stroke-dasharray="6 6"':''}/>`;
  }
  nodes.forEach(n => {
    const [x,y] = pos[n];
    const selected = n===target;
    const muted = stack.includes(n) && !selected;
    const tone = muted ? '#697c91' : '#cfdae6';
    svg += `<circle cx="${x}" cy="${y}" r="22" fill="#142133" stroke-width="3" stroke="${selected?'#f0a83c':tone}"/>
      <text x="${x}" y="${y+7}" text-anchor="middle" font-size="21" style="fill:${tone}">${n}</text>`;
  });
  get('svg').innerHTML = svg;
  get('.math').textContent = 'Отложили по порядку ' + (stack.join(' → ') || '…');
  get('.notelet').textContent = factors.join(', ');
  all('.stars button').forEach((b,i) => { b.disabled = stack.includes(i+1) || restoring; });
  get('.count').hidden = !restoring || !stack.length;
  get('.prompt').textContent = stack.length ? 'Вернём звезду '+stack.at(-1)+'. Сколько у неё цветов на выбор?' : '';
}
function removeStar(i) {
  const n = i+1, near = neighbours(n);
  if (near.length>2) {
    draw(n);
    say(`У звезды ${n} ещё три соседа (${near.join(', ')}). Попробуй сначала отложить другую.`);
  } else if (near.length===2 && !linked(...near)) {
    draw(n);
    say(`Соседи ${near[0]} и ${near[1]} не соединены. Они могут запретить один цвет или два.`);
  } else {
    stack.push(n);
    restoring = stack.length===3;
    draw(restoring ? stack.at(-1) : null);
    say(restoring ? 'Остался квадрат. Раскрасим его и вернём звёзды в обратном порядке.' :
      `Звезда ${n} отложена. Проверь, у кого теперь стало меньше соседей.`,true);
  }
}
function restore(i) {
  const n = stack.at(-1), near = neighbours(n);
  const reason = near.length===1 ? `Сосед один, звезда ${near[0]}. Её цвет запрещён.` :
    'Звёзды 1 и 2 соединены. Они запрещают два разных цвета.';
  if (i+1 !== 3-near.length) {
    say(`${reason} Сколько осталось из трёх?`);
    return;
  }
  stack.pop();
  record.push(i+1);
  factors.push(`для звезды ${n} — ${i+1} ${i ? 'цвета' : 'цвет'}`);
  draw(stack.at(-1));
  say(stack.length ? `Верно! ${reason} Переходим к следующей звезде.` :
    `Все звёзды вернулись. Каждую раскраску квадрата можно закончить 4 способами, ведь ${record.join(' · ')} = 4.`,true);
}
function reset() {
  stack = [];
  restoring = false;
  factors = [];
  record = [];
  draw();
  say('Выбери звезду, которую можно отложить.');
}
setup('<svg viewBox="0 0 490 280" style="max-width:450px" role="img" aria-label="Созвездие и отложенные звёзды"></svg>' +
  '<div class="math"></div><div class="stars"></div><div class="count"><div class="prompt row"></div></div><div class="notelet"></div>', reset);
get('.stars').append(buttons(nodes,'Отложить звезду',removeStar));
get('.count').append(buttons([1,2,3],'Количество доступных цветов',restore));
reset();
