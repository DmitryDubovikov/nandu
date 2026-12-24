const points = {А:[38,123],Б:[145,37],В:[145,209],Г:[259,123],Д:[373,37],Е:[373,209],Ж:[480,123]};
const roads = {АБ:6,АВ:11,БВ:4,БГ:1,БД:13,ВГ:2,ВЕ:7,ГД:3,ГЕ:8,ГЖ:14,ДЖ:10,ЕЖ:9};
const order=Object.keys(roads).sort((a,b)=>roads[a]-roads[b]);
const chosen=new Set();
function parts(ignore){
  const groups=Object.keys(points).map(a=>[a]);
  for(const e of chosen){
    if(e===ignore) continue;
    const left=groups.find(g=>g.includes(e[0])),right=groups.find(g=>g.includes(e[1]));
    if(left!==right){
      left.push(...right);
      groups.splice(groups.indexOf(right),1);
    }
  }
  return groups.map(group=>group.sort().join(''));
}
function draw(){
  const groups=parts(),total=[...chosen].reduce((s,e)=>s+roads[e],0);
  const cycle=new Set([...chosen].filter(e=>parts(e).length===groups.length));
  let body='';
  for(const e of order){
    const [a,b]=e,[x,y]=points[a],[u,v]=points[b],xm=(x+u)/2,ym=(y+v)/2;
    const c=cycle.has(e)?'#ff8581':chosen.has(e)?'#6fe0a6':'#65748a';
    body+=`<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${c}" stroke-width="${chosen.has(e)?5:2}"/>
      <rect x="${xm-16}" y="${ym-11}" width="32" height="22" rx="5" fill="#131923"/>
      <text x="${xm}" y="${ym+6}" fill="${chosen.has(e)?c:'#c3d2e6'}">${roads[e]}</text>`;
  }
  for(const [v,[x,y]] of Object.entries(points)) {
    body+=`<circle cx="${x}" cy="${y}" r="19" stroke="#96abc3" stroke-width="2" fill="#131923"/>
      <text x="${x}" y="${y+6}">${v}</text>`;
  }
  get('svg').innerHTML=body;
  all('.row[role] button').forEach((b,i)=>mark(b,chosen.has(order[i])));
  get('.math').textContent=`Кабель — ${total} км. Дорог — ${chosen.size}.`;
  get('.groups').textContent=`Отдельных частей — ${groups.length}. ${groups.map(g=>g.split('').join(', ')).join('  /  ')}`;
  if(cycle.size){
    const e=[...cycle].sort((a,b)=>roads[b]-roads[a])[0];
    say(`Красным отмечены дороги в циклах. Сними кабель с самой длинной красной дороги ${e[0]}–${e[1]}. Число частей останется прежним.`);
  } else if(groups.length>1){
    say('Соедини два разных куска. Какая из оставшихся дорог позволит сделать это дешевле всего?');
  } else if(total===28){
    say('Все сёла связаны. Хватило 28 км кабеля, и каждое из шести соединений необходимо.',true);
  } else {
    say(`Все сёла связаны. Попробуй сэкономить ещё ${total-28} км. Добавь короткую дорогу и поищи в новом цикле дорогу подлиннее.`);
  }
}
setup(`<div class="notelet">Нажимай на дороги, чтобы проложить кабель или снять его. Длины даны в километрах.</div>
  <svg viewBox="0 0 520 246" font-size="18" font-weight="600" text-anchor="middle" role="img" aria-label="Дороги долины. Толстыми линиями показан проложенный кабель."></svg>
  <div class="math"></div><div class="notelet groups"></div>`,()=>{chosen.clear();draw();});
get('.foot').before(buttons(order.map(e=>e[0]+'–'+e[1]+' · '+roads[e]),'Дороги с кабелем',i=>{
  const e=order[i];
  if(chosen.has(e)) chosen.delete(e); else chosen.add(e);
  draw();
}));
draw();
