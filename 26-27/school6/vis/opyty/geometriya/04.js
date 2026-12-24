let task, index, pos;
const points = [[-2,-1], [1,-2], [2,1], [0,-2], [-1,0]];
const modes = ['Вертикальное зеркало', '90° по часовой стрелке', 'Пол-оборота'];
const coord = v => 195 + 52*v;
const place = (x,y) => [coord(x),coord(y)];
const blue = '#80bafa', gold = '#fab54e', green = '#72dea0';
function draw(answer=false) {
  const [x,y]=points[index], [u,v]=pos;
  const target=[[-x,y],[-y,x],[-x,-y]][task];
  const good=target[0]===u && target[1]===v;
  all('.modes button').forEach((b,i)=>mark(b,i===task));
  let s='';
  for (let i=-3;i<=3;i++) {
    const d=coord(i);
    s+=`<path d="M39 ${d}H351 M${d} 39V351" stroke="#394a5e"/>`;
    for (let j=-3;j<=3;j++) s+=`<circle cx="${d}" cy="${coord(j)}" r="3" fill="#8092a5"/>`;
  }
  if (!task) s+='<path d="M195 16V374" stroke="#99c9ff" stroke-width="2" stroke-dasharray="6 5"/>';
  else s+='<text x="213" y="175">O</text><circle cx="195" cy="195" r="5" fill="#f2f7ff"/>';
  if (answer && good) {
    if (task===1) s+=`<path d="M${place(x,y)}L195 195L${place(u,v)}" fill="none" stroke="${green}" stroke-width="2"/>`;
    else s+=`<path d="M${place(x,y)}L${place(u,v)}" stroke="${green}" stroke-width="2"/>`;
  }
  s+=`<circle cx="${coord(x)}" cy="${coord(y)}" r="7" fill="${gold}"/>
      <circle cx="${coord(u)}" cy="${coord(v)}" r="13" fill="none" stroke="${answer ? good ? green : '#f57878' : blue}" stroke-width="3"/>`;
  const svg=get('svg');
  svg.innerHTML=s;
  const desc=(x,y)=>[x?Math.abs(x)+(x>0?' вправо':' влево'):'',y?Math.abs(y)+(y>0?' вниз':' вверх'):''].filter(Boolean).join(', ')||'в центре';
  svg.setAttribute('aria-label',`От центра сетки в клетках. Точка — ${desc(x,y)}. Кольцо — ${desc(u,v)}.`);
  if (!answer) return say('Поставь синее кольцо на образ точки. Щёлкни по узлу или передвинь кольцо клавишами со стрелками.');
  const advice=['Оставь ту же строку и проверь расстояние до зеркала.',
    'Считай от O. Шаг вправо повернётся вниз, вниз — влево, влево — вверх, вверх — вправо.',
    'Считай от O. Оба направления меняются на противоположные.'][task];
  if (!good) return say(advice);
  say(task===0 && !x ? 'Верно! Точка на оси остаётся на месте.' :
      ['Верно! Ось проходит посередине между точкой и образом.',
       'Верно! Два одинаковых по длине отрезка из O образуют прямой угол.',
       'Верно! Точка O делит зелёный отрезок пополам.'][task], true);
}
function select(i) { task=i; pos=[0,0]; draw(); }
setup(`<div class="modes"></div><svg viewBox="0 0 390 390" style="max-width:365px;cursor:crosshair" tabindex="0" role="application"></svg>
   <div class="row"><button class="check blue" type="button">Проверить</button>
   <button class="other" type="button">Другая точка</button></div>`,()=>{index=0;select(0);});
get('.modes').append(buttons(modes,'Преобразование',select));
select(0);
get('svg').onclick=e=>{
  const p=new DOMPoint(e.clientX,e.clientY).matrixTransform(e.currentTarget.getScreenCTM().inverse());
  pos=[p.x,p.y].map(v=>Math.max(-3,Math.min(3,Math.round((v-195)/52))));
  draw();
};
get('svg').onkeydown=e=>{
  const delta={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];
  if (!delta && e.key!=='Enter') return;
  e.preventDefault();
  if (!delta) return draw(true);
  pos=pos.map((v,i)=>Math.min(3,Math.max(-3,v+delta[i])));
  draw();
};
get('.check').onclick=()=>draw(true);
get('.other').onclick=()=>{index=(index+1)%points.length; select(task);};
