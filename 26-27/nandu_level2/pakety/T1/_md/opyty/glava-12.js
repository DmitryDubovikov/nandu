// По горизонтали одно деление соответствует порции товара на один заказ.
const tickets=[[3,1,2,1,335],[1,4,1,2,325],[0,1,1,1,140]];
const target=[2,2,1,1], names=['Чай','Лимонад','Вафли','Кексы'];
let copies;
const buttonsByTicket=tickets.map((ticket,i)=>{
  const group=buttons(['−','+'],'Чек '+(i+1),j=>{
    copies[i]+=j?1:-1;
    draw();
  });
  const label=document.createElement('b');
  label.style.minWidth='105px';
  group.prepend(label);
  const text=document.createElement('span');
  text.style.minWidth='235px';
  text.textContent=ticket.slice(0,4).join(',  ')+'  ('+ticket[4]+' песо)';
  group.append(text);
  return group;
});
setup(`<div class="notelet">В каждом чеке по порядку идут чай, лимонад, вафли, кексы.</div>
  <svg viewBox="0 0 560 222" role="img" aria-label="Сколько заказов можно собрать из каждого товара"></svg>
  <div class="math"></div>`,()=>{
  get('svg').before(...buttonsByTicket);
  copies=[0,0,0];
  draw();
});
function draw(){
  const total=tickets[0].map((_,j)=>copies.reduce((sum,k,i)=>sum+k*tickets[i][j],0));
  const portions=target.map((n,i)=>total[i]/n);
  const low=Math.min(0,Math.floor(Math.min(...portions)));
  const high=Math.max(3,Math.ceil(Math.max(...portions)));
  const unit=348/(high-low), zero=121-low*unit;
  const done=portions[0]>0 && portions.every(n=>n===portions[0]);
  buttonsByTicket.forEach((g,i)=>{
    g.firstChild.textContent=`Чек ${i+1} × ${copies[i]<0?'(−'+(-copies[i])+')':copies[i]}`;
    const row=g.querySelectorAll('button');
    row[0].disabled=copies[i]===-2;
    row[1].disabled=copies[i]===2;
  });
  let svg=portions.map((q,i)=>{
    const end=zero+q*unit, color=q<0?'#eea25a':done?'#54c696':'#68a7e7';
    return `<g transform="translate(0 ${53+i*46})">
      <text font-size="17" y="6">${names[i]}</text>
      <rect x="${Math.min(zero,end)}" width="${Math.abs(q)*unit}" y="-13" height="26" rx="4" fill="${color}"/>
      <text x="553" text-anchor="end" y="6" font-size="17">${String(total[i]).replace('-','−')} : ${target[i]}</text>
      </g>`;
  }).join('');
  for(let i=low;i<=high;i++){
    const x=zero+i*unit;
    svg+=`<path d="M${x} 31V214" stroke="${i?'#436183':'#d9e9f9'}" stroke-dasharray="${i?'4 3':'none'}"/>
      <text x="${x}" y="22" font-size="15" text-anchor="middle">${String(i).replace('-','−')}</text>`;
  }
  get('svg').innerHTML=svg;
  const terms=copies.flatMap((k,i)=>k?[((k<0?'− ':'+ ')+(Math.abs(k)===2?'2 · ':'')+tickets[i][4])]:[]);
  get('.math').textContent=(terms.length?terms.join(' ').replace(/^\+ /,'')+' = ':'Сумма по чекам — ')+String(total[4]).replace('-','−')+' песо';
  if(done) say(`Все полоски дошли до отметки ${portions[0]}. Раздели ${total[4]} песо на ${portions[0]}, чтобы узнать цену одного заказа.`,true);
  else if(copies.every(k=>k===0)) say('Прибавь чек кнопкой «+». Справа от каждой полоски делим число порций на нужное для одного заказа.');
  else if(portions.some(q=>q<0)) say('Полоска левее нуля означает, что этого товара вычли больше, чем взяли.');
  else if(portions.slice(1).every(q=>q>portions[0])) say('Сравни лишние товары с чеком без чая. Можно ли убрать лишнее, сохранив все чашки?');
  else say('Постарайся выровнять все четыре полоски по одной отметке правее нуля.');
}
