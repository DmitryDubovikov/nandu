const points = {А:[52,141],Б:[172,58],В:[172,224],Г:[346,58],Д:[346,224],Е:[465,141]};
const roads = {АБ:4,АВ:6,БВ:2,БГ:5,ВГ:3,ВД:4,ГД:6,ГЕ:2,ДЕ:1};
let setLength;
function draw(w){
  roads.ГЕ=w;
  const d={А:0},count={А:1},closed=new Set();
  while(closed.size<Object.keys(points).length) {
    const v=Object.keys(d).filter(a=>!closed.has(a)).sort((a,b)=>d[a]-d[b])[0];
    closed.add(v);
    for(const e of Object.keys(roads)) if(e.includes(v)){
      const u=e.replace(v,''),n=d[v]+roads[e];
      if(!(u in d)||n<d[u]){ d[u]=n; count[u]=count[v]; }
      else if(n===d[u]) count[u]+=count[v];
    }
  }
  let body='';
  for(const [e,n] of Object.entries(roads)){
    const [a,b]=e,[x,y]=points[a],[u,v]=points[b],xm=(x+u)/2,ym=(y+v)/2;
    const fits=Math.abs(d[a]-d[b])===n;
    body+=`<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${fits?'#62c995':'#748297'}" stroke-width="3" ${fits?'':'stroke-dasharray="6 7"'}/>
      <rect x="${xm-12}" y="${ym-11}" width="24" height="22" rx="5" fill="#131923"/>
      <text x="${xm}" y="${ym+6}">${n}</text>`;
  }
  for(const [v,[x,y]] of Object.entries(points)){
    const dy=y<100?-29:'АЕ'.includes(v)?65:42;
    body+=`<circle cx="${x}" cy="${y}" r="19" stroke="#5be39e" stroke-width="2" fill="#131923"/>
      <text x="${x}" y="${y+6}">${v}</text>
      <text x="${x}" y="${y+dy}"><tspan fill="#8fc5ff">${d[v]} км</tspan><tspan fill="#ffc365"> · ${count[v]}</tspan></text>`;
  }
  get('svg').innerHTML=body;
  const g=d.Г+w,m=d.Д+roads.ДЕ;
  get('.sums').textContent=`Через Г получаем ${d.Г} + ${w} = ${g} км. Через Д получаем ${d.Д} + ${roads.ДЕ} = ${m} км.`;
  get('.math').textContent=`До Е — ${d.Е} км. Путей — ${g===m?count.Г+' + '+count.Д+' = ':''}${count.Е}.`;
  say(g===m?'Обе суммы равны. Можно прийти в Е и из Г, и из Д.':
    g<m?'Теперь выгоднее идти через Г. Расстояние до Е сократилось, а два пути через Д выбыли.':
    'Расстояние до Е осталось 11 км, но все три пути через Г выбыли. Остались два пути через Д.',true);
}
setup(`<div class="notelet">Синим указаны расстояния от А, золотым — числа кратчайших путей. Для пунктирных троп сложение не сходится.</div>
  <svg viewBox="0 0 518 284" font-size="18" font-weight="600" text-anchor="middle" role="img" aria-label="Бухты острова. Длины подписаны на тропах."></svg>
  <div class="sums"></div><div class="math"></div>`,()=>setLength?setLength(2):draw(2));
setLength=slider('Длина Г–Е в км',1,6,draw);
setLength(2);
