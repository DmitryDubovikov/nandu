// Стороны обоих квадратов постоянны. При сдвиге изменятся высоты трапеций.
let x=2, y=2, prediction=-1, tested=false;
const moves=[[-1,0],[1,0],[0,-1],[0,1]];
function draw() {
  const outer=[[0,0],[7,0],[7,7],[0,7]];
  const inner=[[x,y],[x+3,y],[x+3,y+3],[x,y+3]];
  const heights=[y,4-x,4-y,x];
  const areas=heights.map(h=>5*h);
  const colors=['#5ba8f5','#5fd38d','#c58af9','#f0a83c'];
  const pos=([a,b])=>[139+42*a,13+42*b];
  let svg='';
  for(let i=0;i<4;i++) {
    const j=(i+1)%4;
    const vertices=[outer[i],outer[j],inner[j],inner[i]].map(pos);
    svg+='<polygon points="'+vertices.join(' ')+'" fill="'+colors[i]+'" fill-opacity=".25" stroke="'+colors[i]+'" stroke-width="2"/>';
    if(tested) {
      const center=vertices.reduce(([u,v],[a,b])=>[u+a/4,v+b/4],[0,0]);
      svg+='<text x="'+center[0]+'" y="'+(center[1]+7)+'" font-size="21" text-anchor="middle">'+areas[i]+'</text>';
    }
  }
  const [cx,cy]=pos([x+1.5,y+1.5]);
  svg+='<text x="'+cx+'" y="'+(cy+7)+'" text-anchor="middle" font-size="20">3 × 3</text>';
  get('svg').innerHTML=svg;
  all('.choices button').forEach((b,i)=>mark(b,i===prediction));
  all('.move button').forEach((b,i)=>{
    const [dx,dy]=moves[i];
    b.disabled=x+dx<1||x+dx>3||y+dy<1||y+dy>3;
  });
  get('.math').textContent=tested?areas.join(' + ')+' = '+areas.reduce((a,b)=>a+b)+' кв. ед.':'Как изменится площадь рамки?';
  if(!tested) say(prediction<0?'Выбери прогноз и передвинь окошко.':'Теперь сдвинь окошко на один шаг.');
  else {
    const result = prediction===1?'Верно! ':prediction===-1?'':'Сравни с прогнозом. ';
    say(result+'Площадь рамки всегда 7 · 7 − 3 · 3 = 40. '+
      (x===2&&y===2?'Окошко в центре. Теперь у трапеций равны и высоты, и площади.':'Где рамка шире, там площадь трапеции больше. Верни окошко в центр и сравни.'),prediction===1);
  }
}
function reset() {
  x=y=2;
  tested=false;
  prediction=-1;
  draw();
}
setup('<div class="choices"></div><svg viewBox="0 0 572 320" role="img" aria-label="Квадратная рамка, разрезанная на четыре трапеции"></svg>'+
  '<div class="move"></div><div class="math"></div><div class="notelet">У каждой трапеции основания 7 и 3. Её площадь равна (7 + 3) : 2 · высота.</div>',reset);
get('.choices').append(buttons(['Увеличится','Не изменится','Уменьшится'],'Прогноз для площади рамки',i=>{prediction=i;draw()}));
get('.move').append(buttons(['← Влево','Вправо →','↑ Вверх','↓ Вниз'],'Сдвинуть окошко',i=>{
  const [dx,dy]=moves[i];
  x+=dx;
  y+=dy;
  tested=true;
  draw();
}));
reset();
