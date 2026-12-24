const points = {А:[42,123],Б:[140,52],В:[140,137],Г:[140,223],Д:[255,52],Е:[255,223],Ж:[370,52],З:[370,223],И:[475,137]};
const flights = ['АБ','АВ','АГ','БВ','БД','ГЕ','ДЕ','ДЖ','ЕЗ','ЖЗ','ЖИ','ЗИ'];
const off = new Set();
let dist, step;
function draw() {
  let body = '';
  for (const e of flights) {
    const [a,b]=e, [x,y]=points[a], [u,v]=points[b];
    const used = a in dist && b in dist && Math.abs(dist[a]-dist[b]) === 1;
    const color = off.has(e) ? '#ff8383' : used ? '#58b7ff' : '#536782';
    body += `<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${color}" stroke-width="3" ${off.has(e)?'stroke-dasharray="4 8"':''}/>`;
  }
  for (const [v,[x,y]] of Object.entries(points)) {
    const c = !(v in dist) ? '#9aafc6' : dist[v] === step ? '#ffbf65' : '#5be39e';
    const dy = 'ГЕЗВ'.includes(v) ? 42 : -28;
    body += `<circle cx="${x}" cy="${y}" r="19" fill="#131923" stroke="${c}" stroke-width="3"/>
      <text x="${x}" y="${y+6}" fill="${c}">${v}</text>`;
    if (v in dist) body += `<text x="${x}" y="${y+dy}" fill="${c}">${dist[v]}</text>`;
  }
  get('svg').innerHTML = body;
  all('.row[role] button').forEach((b,i)=>mark(b,off.has(flights[i])));
  const next = new Set();
  for (const e of flights) if(!off.has(e)) {
    for (const a of e) if (dist[a]===step)
      for (const b of e) if (!(b in dist)) next.add(b);
  }
  const done = 'И' in dist;
  get('.next').disabled = done || !next.size;
  get('.next').onclick = () => {
    ++step;
    for (const v of next) dist[v] = step;
    draw();
  };
  if (done) {
    say(`Перелётов до И — ${step}. Пересадок — ${step-1}. ` +
      (step>4?'Оба прежних кратчайших пути прерваны.':
        off.size===1?'У путей А–Б–Д–Ж–И и А–Г–Е–З–И нет общих рейсов. Один отменённый рейс не прервёт оба пути.':
        'Сохранился хотя бы один путь из четырёх перелётов.'),step>4);
  } else if(!next.size) {
    say('Новых аэропортов нет. До И не добраться. Верни один из рейсов.');
  } else {
    const front = Object.keys(dist).filter(v=>dist[v]===step).join(', ');
    say(`Волна ${step} — ${front}. Кто попадёт в следующую волну?`);
  }
}
function restart() {dist = {А:0}; step = 0; draw();}
setup(`<svg viewBox="0 0 518 280" font-size="19" font-weight="600" text-anchor="middle" role="img" aria-label="Номера волн от А. Отменённые рейсы показаны пунктиром."></svg>
  <div class="row"><button type="button" class="next">Следующая волна</button></div>
  <div class="notelet">Нажми на рейс, чтобы отменить его или вернуть. После изменения карты начни волну из А.</div>`,
  ()=>{off.clear(); restart();});
get('.foot').before(buttons(flights.map(e=>e[0]+'–'+e[1]),'Отменённые рейсы',i=>{
  const e=flights[i];
  if(off.has(e)) off.delete(e); else off.add(e);
  restart();
}));
draw();
