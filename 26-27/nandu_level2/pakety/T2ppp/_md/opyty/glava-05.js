// Высота из T может встретить прямую HK внутри основания, в его конце или за ним.
let move, position=1, guess=-1, moved=false;
function draw() {
  const x=55+position*80;
  let grid='';
  for(let i=0;i<5;i++) for(let j=0;j<(i===4?1:2);j++)
    grid+='<rect x="'+(55+80*i)+'" y="'+(40+80*j)+'" width="80" height="80" fill="none" stroke="#72869e"/>';
  const altitude='<path d="M'+x+' 40V200m0 -12h-12v12" stroke="#ffb957" fill="none" stroke-width="2.5" stroke-dasharray="6 4"/>'+
    '<text x="'+(x+10)+'" y="126">2x</text>';
  get('svg').innerHTML = grid+
    '<polygon points="55,200 215,200 '+x+',40" fill="#5ba8f5" fill-opacity=".3" stroke="#5ba8f5" stroke-width="3"/>'+
    '<path d="M215 200H455" stroke="#5ba8f5" stroke-width="2" stroke-dasharray="7 5"/>'+
    '<text x="42" y="29">L</text><text x="42" y="223">H</text><text x="208" y="223">K</text><text x="'+(x-6)+'" y="29">T</text>'+
    '<circle cx="'+x+'" cy="40" r="5" fill="#d6e7fa"/>'+
    (moved?altitude+'<text x="124" y="223">2x</text>':'');
  all('.choices button').forEach((b,i)=>mark(b,i===guess));
  get('.math').textContent=moved?'S(HKT) = 2x · 2x : 2 = 2x²':'Что будет с площадью? Один шаг равен x.';
  if(!moved) say(guess<0?'Выбери свой прогноз.':'Теперь передвинь T вправо.');
  else {
    const where=position<2?'Высота падает между H и K.':position===2?'Высота из T пришла в K.':'Высота вышла за K на продолжение HK.';
    const why=guess===1?'Верно! ':guess<0?'':'Проверь прогноз. ';
    say(why+where+' Основание то же, а до прямой HK по-прежнему две клетки.',guess===1);
  }
}
function reset() {
  if(!move) return;
  guess=-1;
  moved=false;
  position=1;
  move(1);
}
setup('<div class="choices"></div><svg viewBox="0 0 510 239" role="img" aria-label="Треугольник HKT на клетчатой фигуре"></svg><div class="math"></div>',reset);
move=slider('Шагов от L вправо',1,5,n=>{if(position!==n)moved=true;position=n;draw()});
get('.choices').append(buttons(['Увеличится','Не изменится','Уменьшится'],'Прогноз для площади',i=>{guess=i;draw()}));
lab.prepend(get('.choices'));
reset();
