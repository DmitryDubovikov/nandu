let stamps;
function draw(){
  const count=n=>stamps.filter(x=>x===n).length;
  const done=count(2)===2;
  all('.row button').forEach((b,i)=>{
    const value=stamps[i] || (done ? 1 : 0);
    b.textContent=value || '·';
    b.setAttribute('aria-label','Место '+(i+1)+(value?', цифра '+value:', свободно'));
    mark(b,!!stamps[i]);
    b.classList.toggle('gold',value===7);
    b.style.cssText='font:24px var(--mono);min-width:64px;min-height:60px';
  });
  say(done?'Две единицы встали сами. Сумма 20. Сними семёрку, чтобы заново выбрать места для двоек.':
    count(7)<2?'Поставь '+(count(7)?'ещё одну семёрку.':'две семёрки на любые места.') :
    count(2)===0?'Свободны четыре места. Для двух двоек есть 3 + 2 + 1 = 6 пар мест. Выбери одну.':'Выбери место для второй двойки.',done);
}
function reset(){stamps=Array(6).fill(0);draw();}
setup('<div class="notelet">Нажми на свободное место, чтобы поставить штамп. Повторное нажатие снимает штамп.</div>',reset);
lab.prepend(buttons(Array(6).fill('·'),'Шесть мест',(i)=>{
  if(stamps[i]===7) stamps=stamps.map((v,j)=>v===2||j===i?0:v);
  else if(stamps[i]===2) stamps[i]=0;
  else if(stamps.filter(v=>v===7).length<2) stamps[i]=7;
  else if(stamps.filter(v=>v===2).length<2) stamps[i]=2;
  else {say('Единицы заняли свободные места. Сними одну из двоек или семёрок.');return;}
  draw();
}));
draw();
