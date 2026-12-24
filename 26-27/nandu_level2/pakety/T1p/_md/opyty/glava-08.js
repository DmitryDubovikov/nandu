let change;
const strips = [0,1].map(i =>
  `<g transform="translate(15,${i*94+20})">
    <text font-size="16"></text>
    <rect y="12" height="38" fill="#183856" stroke="#5ba8f5"/>
    <rect y="12" height="38" fill="#593d1b" stroke="#f0a83c"/>
    <text y="37" text-anchor="middle" font-size="16"></text>
    <text y="37" text-anchor="middle" font-size="16"></text>
    <path stroke="#cfdae6" stroke-width="1.2" stroke-dasharray="4 3" fill="none"/>
   </g>`).join('');
setup(`<div class="notelet">Синим показаны взрослые, золотым — дети.</div>
 <svg viewBox="0 0 552 216" role="img" aria-label="Пассажиры до и после станции">${strips}
    <g class="target"><path d="M0 121V180" stroke="#5fd38d" stroke-width="2.5"/>
      <text y="202" text-anchor="middle" font-size="16">отсюда вправо 3/5 →</text></g>
 </svg>
 <div class="math"></div>`,()=>{
   if (!change) change=slider('Детей до станции',12,36,draw);
   change(16);
 });
function draw(x) {
  const adults=3*x, children=x+84, total=4*x+84;
  const scale=2.25;
  all('svg > g:not(.target)').forEach((g,i)=>{
    const n=i?children:x, parts=i?5:4;
    const [a,c]=g.querySelectorAll('rect');
    const [t,u,v]=g.querySelectorAll('text');
    t.textContent=i?`После станции   ·   ${adults} + ${n} = ${total}`:`До станции   ·   ${adults} + ${n} = ${4*x}`;
    a.setAttribute('width',adults*scale);
    c.setAttribute('x',adults*scale);
    c.setAttribute('width',n*scale);
    u.setAttribute('x',adults*scale/2);
    v.setAttribute('x',(adults+n/2)*scale);
    u.textContent=adults;
    v.textContent=n;
    const step=(adults+n)*scale/parts;
    g.querySelector('path').setAttribute('d',Array.from({length:parts-1},(_,j)=>
      `M${(j+1)*step} 7v9m0 30v9`).join(''));
  });
  get('.target').style.transform='translateX('+(15+total*scale*2/5)+'px)';
  const d=5*children-3*total;
  get('.math').textContent=`${children}/${total} ${d>0?'>' : d<0?'<':'='} 3/5`;
  say(!d?'Совпало! Проверь, как 84 вошедших изменили число детей и общее число пассажиров.':
    d>0?'Дети заняли больше трёх пятых. Увеличь исходное число детей на один. Сколько взрослых при этом добавится в твоём примере?':
    'Дети заняли меньше трёх пятых. Сравни начало золотой части с зелёной меткой.',!d);
}
