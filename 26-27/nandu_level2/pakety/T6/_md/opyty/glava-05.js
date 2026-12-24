const floors = [1,2,3,4,5,6,7,8];
const canGo = (a,b) => [4,5].includes(Math.abs(a-b));
const pos = n => [44+((n-1)%4)*123, n>4?40:164];
let path;
function draw() {
  const here = path.at(-1);
  let svg = '';
  for (const a of floors) {
    for (const b of floors) {
      if (b<=a || !canGo(a,b)) continue;
      const [x,y] = pos(a), [u,v] = pos(b);
      const used = path.includes(a) && path.includes(b) && Math.abs(path.indexOf(a)-path.indexOf(b))===1;
      svg += `<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${used?'#f0a83c':'#66788a'}" stroke-width="${used?6:3}"/>`;
    }
  }
  floors.forEach(n => {
    const [x,y] = pos(n);
    const ink = here===n ? '#f0a83c' : path.includes(n) ? '#5ba8f5' : '#cfdae6';
    svg += `<circle cx="${x}" cy="${y}" r="24" stroke="${ink}" stroke-width="3" fill="${path.includes(n)?'#1c3751':'#0d1117'}"/>
      <text x="${x}" y="${y+7}" text-anchor="middle" font-weight="700" font-size="21">${n}</text>`;
    if (here===n) svg += `<circle cx="${x}" cy="${y}" r="31" stroke="${ink}" stroke-width="2" fill="none"/>`;
  });
  get('svg').innerHTML = svg;
  get('.math').textContent = path.join(' → ') || 'Выбери начальный этаж';
  get('.undo').disabled = !path.length;
  all('.floors button').forEach((b,i) => {
    mark(b,path.includes(i+1));
    b.disabled = path.length===8;
  });
  if (!here) return say('Этаж, с которого начинаешь, тоже считается.');
  const left = floors.filter(n => !path.includes(n));
  if (!left.length) return say('Все восемь этажей по одному разу! Прочитай путь с другого конца. Это тот же обход.',true);
  if (!left.some(n => canGo(here,n))) {
    const rest = left.length===1 ? `Остался этаж ${left[0]}.` : `Остались этажи ${left.join(', ')}.`;
    return say(`Тупик. ${rest} Чтобы продолжить, пришлось бы повторить остановку. Начни с другого места.`);
  }
  say(`Сейчас ты на этаже ${here}. Какие поездки на 4 или 5 этажей ещё возможны?`);
}
function choose(i) {
  const here = path.at(-1), next = i+1;
  if (path.includes(next)) return say(`На этаже ${next} ты уже был. Дважды заходить нельзя.`);
  if (here && !canGo(here,next)) {
    return say(`Разность номеров равна ${Math.abs(here-next)}. Лифт едет только на 4 или на 5 этажей.`);
  }
  path.push(next);
  draw();
}
function reset() {
  path = [];
  draw();
}
setup('<svg viewBox="0 0 456 204" style="max-width:490px" role="img" aria-label="Разрешённые поездки и пройденный путь"></svg>' +
  '<div class="math"></div><div class="floors"></div><div class="row"><button type="button" class="undo">Отменить шаг</button></div>', reset);
get('.undo').onclick = () => { path.pop(); draw(); };
get('.floors').append(buttons(floors,'Ехать на этаж',choose));
reset();
