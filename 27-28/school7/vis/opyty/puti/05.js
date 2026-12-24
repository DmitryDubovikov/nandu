const points = {А:[51,149],Б:[240,54],В:[429,149],Г:[240,244]};
const roads={АБ:3,БВ:4,АГ:5,ВГ:6,АВ:9};
const order=Object.keys(roads), chosen=new Set();
function route(edges){
  const stack=['А'], walk=[];
  while(stack.length){
    const v=stack[stack.length-1];
    const i=edges.findIndex(e=>e.includes(v));
    if(i<0) walk.push(stack.pop());
    else stack.push(edges.splice(i,1)[0].replace(v,''));
  }
  return walk.reverse().join('–');
}
function draw(){
  const streets=order.concat([...chosen]),odd=[];
  let extra=0,body='';
  for(const [e,w] of Object.entries(roads)){
    const [a,b]=e,[x,y]=points[a],[u,v]=points[b],xm=(x+u)/2,ym=(y+v)/2;
    body+=`<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="#8a9eb7" stroke-width="3"/>`;
    if(chosen.has(e)){
      extra+=w;
      const off=ym>149?-8:8;
      body+=`<line x1="${x}" y1="${y+off}" x2="${u}" y2="${v+off}" stroke="#71bbff" stroke-width="4"/>`;
    }
    body+=`<rect x="${xm-13}" y="${ym-12}" width="26" height="26" rx="6" fill="#131923"/>
      <text x="${xm}" y="${ym+6}">${w}</text>`;
  }
  for(const [v,[x,y]] of Object.entries(points)){
    const degree=streets.filter(e=>e.includes(v)).length;
    if(degree%2) odd.push(v);
    const c=degree%2?'#ffbf65':'#62d995';
    body+=`<circle cx="${x}" cy="${y}" r="19" stroke="${c}" stroke-width="3" fill="#131923"/>
      <text x="${x}" y="${y+6}" fill="${c}">${v}</text>
      <text x="${x}" y="${y+(v==='Б'?-28:42)}" fill="${c}">${degree}</text>`;
  }
  get('svg').innerHTML=body;
  all('.row[role] button').forEach((b,i)=>mark(b,chosen.has(order[i])));
  get('.math').textContent=`27 + ${extra} = ${27+extra} (в сотнях метров)`;
  get('.walk').textContent=odd.length?'Нечётные вершины — '+odd.join(', ')+'.':'Можно пройти так — '+route(streets)+'.';
  if(odd.length) say('С таким набором повторов вернуться в начало не получится. Попробуй соединить две нечётные вершины путём.');
  else if(extra===7) say('Все степени чётные. Теперь попробуй доказать, что меньше чем 7 сотен метров повтора не хватит.',true);
  else say('Можно вернуться в начало! Запиши длину и проверь, можно ли обойтись меньшим повтором.',true);
}
setup(`<div class="notelet">Числа у букв — степени. Нажми на улицу, чтобы добавить или убрать второй проход. Он показан синим.</div>
  <svg viewBox="0 0 480 306" font-size="19" font-weight="600" text-anchor="middle" role="img" aria-label="Улицы посёлка и степени перекрёстков"></svg>
  <div class="math"></div><div class="walk"></div>`,()=>{chosen.clear();draw();});
get('.foot').before(buttons(order.map(e=>e[0]+'–'+e[1]+' · '+roads[e]),'Пройти дважды',i=>{
  const e=order[i];
  if(chosen.has(e)) chosen.delete(e); else chosen.add(e);
  draw();
}));
draw();
