let selected;
function draw(){
  all('.row button').forEach((b,i)=>mark(b,selected.has(i)));
  const steps=Array.from(selected).sort((a,b)=>a-b);
  const n=steps.length, sum=steps.reduce((a,b)=>a+b,0);
  const total=3*n+4*sum;
  const numbers=steps.map(i=>3+4*i);
  get('.math').textContent=n?numbers.join(' + ')+' = 3 · '+n+' + 4 · '+sum+' = '+total:'Выбери номера домов';
  get('.notelet').textContent=n?'Шаги от дома 3: '+steps.join(' + ')+' = '+sum:'Второе нажатие отменяет выбор.';
  say(total===94?'Сумма 94! На каждый дом приходится одна тройка.':
    n===2?'Шагов между домами: '+(steps[1]-steps[0])+'. В сумме учитываем путь от начала ряда до каждого дома.':
    'У каждого выбранного дома одна тройка и своё число шагов по 4.',total===94);
}
function reset(){selected=new Set();draw();}
setup('<div class="notelet"></div><div class="math"></div>',reset);
const group=buttons(Array.from({length:25},(_,i)=>3+i*4),'Номера домов',i=>{
  if(selected.has(i))selected.delete(i);
  else if(selected.size<6)selected.add(i);
  else {say('Для 94 достаточно проверить до шести домов. Сними один из выбранных номеров.');return;}
  draw();
});
group.style.cssText='display:grid;grid-template-columns:repeat(5,62px);gap:6px';
lab.prepend(group);
draw();
