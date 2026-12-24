const targets = [120,115,155,500,1230];
const values = [5,0,10,30,15,25,20,0];
let target, chosen, shifts, move;
function draw() {
  const delta = shifts*30;
  all('.targets button').forEach((b,i)=>mark(b,target===targets[i]));
  all('.doors button').forEach((b,i)=>mark(b,chosen===values[i]));
  let svg = '';
  for (let j=0;j<2;j++) {
    svg += '<text x="'+(35+j*66)+'" y="16">'+(1+2*shifts+j)+'</text>';
  }
  values.forEach((v,i)=>{
    const on = v===chosen;
    const x=4+i%2*66, y=24+Math.floor(i/2)*42;
    svg+='<rect x="'+x+'" y="'+y+'" width="62" height="38" rx="6" stroke="'+
         (on?'#f0a83c':'#50667c')+'" fill="'+(on?'#372a15':v?'#1a2738':'none')+'"'+
         (v?'':' stroke-dasharray="3 4"')+'/>';
    if(v) svg+='<text x="'+(x+31)+'" y="'+(y+25)+'" font-size="18">'+(on?v+delta:'?')+'</text>';
  });
  get('svg').innerHTML=svg;
  const dest=chosen===null?null:chosen+delta;
  const column=1+2*shifts+values.indexOf(chosen)%2;
  get('.math').textContent=chosen===null?'Найди число '+target:chosen+' + '+shifts+' · 30 = '+dest+'   ·   цель '+target;
  if(chosen===null) say('Выбери одну из шести занятых ячеек слева. Справа появится её копия.');
  else if(dest===target) say('Получилось! Строка '+(1+Math.floor(values.indexOf(chosen)/2))+', столбец '+column+
    '. '+(chosen===30?'Остаток 0 указывает на последнюю дверцу пары, с числом 30.':'За каждый сдвиг номер столбца вырос на 2, число на дверце на 30.'),true);
  else if((target-chosen)%30!==0) say('С этой дверцы до '+target+' шагами по 30 не добраться. Проверь разность '+target+' − '+chosen+'.');
  else say(dest<target?'Начало подходит. Сдвинь копию ещё правее.':'Проскочили нужное число. Уменьши число сдвигов.');
}
function reset() {
  target=targets[0]; chosen=null;
  if(move) move(0);
}
setup('<div class="notelet">Какое число ищем?</div><div class="targets"></div>'+
      '<div class="row" style="align-items:flex-start;gap:45px">'+
      '<div class="doors" role="group" aria-label="Первая пара столбцов" style="display:grid;grid-template-columns:repeat(2,62px);grid-template-rows:20px repeat(4,38px);gap:4px;text-align:center"><span>1</span><span>2</span></div>'+
      '<svg role="img" aria-label="Столбцы после сдвига" width="136" height="192" viewBox="0 0 136 192" style="width:136px;margin:0" text-anchor="middle"></svg></div>'+
      '<div class="math"></div>',reset);
get('.targets').append(buttons(targets,'Искомое число',i=>{target=targets[i];chosen=null;move(0);}));
values.forEach((v,i)=>{
  const b=document.createElement('button');
  b.type='button';
  b.disabled=!v;
  b.style.minHeight='38px';
  b.textContent=v||'';
  b.setAttribute('aria-label','Строка '+(1+Math.floor(i/2))+', столбец '+(1+i%2)+', '+(v||'пусто'));
  if(!v) b.style.cssText+=';background:none;border-style:dashed';
  b.onclick=()=>{chosen=v;draw();};
  get('.doors').append(b);
});
move=slider('Сдвигов по два столбца',0,41,n=>{shifts=n;draw();});
reset();
