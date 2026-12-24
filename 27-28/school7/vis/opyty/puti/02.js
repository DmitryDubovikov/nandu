const points = {А:[38,137],Б:[145,54],В:[145,220],Г:[259,137],Д:[373,54],Е:[373,220],Ж:[480,137]};
const roads = {АБ:6,АВ:11,БВ:4,БГ:1,БД:13,ВГ:2,ВЕ:7,ГД:3,ГЕ:8,ГЖ:14,ДЖ:10,ЕЖ:9};
const order = Object.keys(points);
const closed = new Set();
let d, from, setLength;
function draw() {
  let body = '';
  for(const [e,w] of Object.entries(roads)){
    const [a,b]=e, [x,y]=points[a], [u,v]=points[b], xm=(x+u)/2,ym=(y+v)/2;
    const used=from[b]===a || from[a]===b;
    const c=used?'#78c2ff':'#5a6d83';
    body+=`<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${c}" stroke-width="${used?4:2}"/>
      <rect x="${xm-16}" y="${ym-11}" width="32" height="22" rx="5" fill="#131923"/>
      <text x="${xm}" y="${ym+6}" fill="${e==='ГЖ'?'#ffc460':'#dce6fa'}">${w}</text>`;
  }
  for(const [v,[x,y]] of Object.entries(points)){
    const c = closed.has(v)?'#5be39e':v in d?'#80c4ff':'#8c9cab';
    body+=`<circle cx="${x}" cy="${y}" r="18" fill="#131923" stroke="${c}" stroke-width="3"/>
      <text x="${x}" y="${y+6}" fill="${c}">${v}</text>
      <text x="${x}" y="${y+(y<100?-28:42)}" font-size="20" fill="${c}">${d[v]??'—'}</text>`;
  }
  get('svg').innerHTML=body;
  all('.row[role] button').forEach((b,i)=>{
    const v=order[i];
    b.disabled=closed.has(v)||!(v in d)||closed.has('Ж');
    b.textContent=`${v} · ${d[v]??'—'}${closed.has(v)?' ✓':''}`;
  });
}
function choose(v){
  const open = order.filter(u=>!closed.has(u)&&u in d);
  const best = Math.min(...open.map(u=>d[u]));
  if(d[v]!==best){
    say(`У ${v} стоит ${d[v]}. Среди открытых пометок есть и меньшая. Проверь все сёла с синими числами.`);
    return;
  }
  closed.add(v);
  const changes=[];
  for(const [e,w] of Object.entries(roads)){
    if(!e.includes(v)) continue;
    const u=e.replace(v,'');
    if(closed.has(u)) continue;
    const next=d[v]+w;
    if(next<(d[u]??Infinity)){
      changes.push(`${u} получает ${d[v]} + ${w} = ${next}${u in d?' вместо '+d[u]:''}`);
      d[u]=next;
      from[u]=v;
    } else if(next===d[u]){
      changes.push(`для ${u} есть ещё путь длиной ${next}`);
    }
  }
  draw();
  if(v==='Ж'){
    let path=[v];
    while(path[0]!=='А') path.unshift(from[path[0]]);
    say(`Финиш закрыт. Один из кратчайших путей — ${path.join('–')}. Длина — ${d.Ж} км. Первая пометка у Ж была ${7+roads.ГЖ} км.`,true);
  } else {
    const nextOpen = order.filter(u=>!closed.has(u)&&u in d);
    const min = Math.min(...nextOpen.map(u=>d[u]));
    const tied = nextOpen.filter(u=>d[u]===min).length>1;
    say(`Закрыли ${v}. `+(changes.length?changes.join(', ')+'. ':'Открытые пометки не изменились. ')+
      (tied?'Наименьшие пометки равны, выбирай любую из них.':'Кого закроешь теперь?'));
  }
}
function restart(w){
  roads.ГЖ=w;
  d={А:0};from={};closed.clear();
  choose('А');
}
setup(`<svg viewBox="0 0 520 282" font-size="18" font-weight="600" text-anchor="middle" role="img" aria-label="Долина. Числа у сёл — расстояния от А, у дорог — длины."></svg>
  <div class="notelet">Закрытые сёла отмечены зелёным. Нажми на село с наименьшей открытой пометкой.</div>`,
  ()=>setLength?setLength(14):restart(14));
get('.foot').before(buttons(order,'Какое село закрыть?',i=>choose(order[i])));
setLength=slider('Длина Г–Ж в км',1,18,restart);
setLength(14);
