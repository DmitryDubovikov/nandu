let side;
const choices=['3 спуска','5 спусков'].map((name,i)=>{
  const group=buttons(['Левее','Правее'],name,j=>{
    side[i]=2*j-1;
    draw();
  });
  const label=document.createElement('b');
  label.textContent=(i?'Б. ':'А. ')+name+' и 2 поездки';
  label.style.minWidth='220px';
  group.prepend(label);
  return group;
});
setup(`<svg viewBox="0 0 540 175" role="img" aria-label="Цены покупок относительно суммы в кошельке">
  <path d="M18 88H523L513 82M523 88L513 94M270 80V96" stroke="#cbdcec" fill="none" stroke-width="2"/>
  <text text-anchor="middle" x="270" y="68" font-size="16">В кошельке</text>
  <text text-anchor="middle" x="270" y="116" font-size="18">m</text>
  <g class="marks"></g>
  </svg><div class="math"></div>`,()=>{
    get('svg').before(...choices);
    side=[0,0];
    draw();
});
function draw(){
  const money=[45,65];
  const labels=side.map((s,i)=>s?'m '+(s<0?'−':'+')+' '+money[i]:'?');
  get('.marks').innerHTML=side.map((s,i)=>{
    const row=choices[i].querySelectorAll('button');
    mark(row[0],s===-1);
    mark(row[1],s===1);
    if(!s) return '';
    const x=270+3*s*money[i], y=i?136:40, color=i?'#ffc367':'#83c7ff';
    return `<path d="M270 ${y}H${x}V88" fill="none" stroke="${color}" stroke-width="2" stroke-dasharray="5 3"/>
      <circle cx="${x}" cy="88" r="6" fill="${color}"/>
      <text x="${x}" y="${i?159:26}" text-anchor="middle" font-size="16" style="fill:${color}">${i?'Б':'А'} = ${labels[i]}</text>`;
  }).join('');
  get('.math').innerHTML=`3s + 2b = ${labels[0]}<br>5s + 2b = ${labels[1]}`;
  if(side[0]>0) say('После первой покупки остались бы деньги. Могла ли она стоить больше, чем было в кошельке?');
  else if(side[1]<0) say('На вторую покупку денег не хватит. Больше или меньше её цена, чем сумма в кошельке?');
  else if(side.includes(0)) say('Цены растут слева направо. Поставь обе отметки относительно m.');
  else say('От первой цены до m ещё 45 песо, от m до второй ещё 65. Разница равна 45 + 65 песо. Сколько дополнительных спусков оплатил бы Тео?',true);
}
