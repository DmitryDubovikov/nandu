// Для двух мячей по цене одного любую из двух одинаковых вещей можно считать бесплатной.
const toys=[Array(4),Array(7)];
const figures=[
  '<circle cy="8" r="7" fill="#f7bf89"/><path d="M-4 15L-11 32H11L4 15Z" fill="#df89a6"/><path d="M-8 7Q0 -7 8 7L0 4Z" fill="#b5734c"/>',
  '<circle cy="17" r="13" fill="#76bfed"/><path d="M-7 6Q8 17 -7 28M7 6Q-8 17 7 28" stroke="#204f74" stroke-width="2" fill="none"/>'
];
const rows=toys.map((row,i)=>{
  const box=document.createElement('div');
  box.className='row';
  for(let j=0;j<row.length;j++){
    if(j%2===0){
      const pair=document.createElement('span');
      pair.style.cssText='display:flex;gap:4px;border:1px solid #47617d;padding:5px;border-radius:10px';
      box.append(pair);
    }
    const b=document.createElement('button');
    b.type='button';
    const product=(i?'Мяч ':'Кукла ')+(j+1);
    b.innerHTML=`<svg viewBox="-16 0 32 34" aria-hidden="true" style="margin:0 auto;width:32px">${figures[i]}</svg>${j+1}`;
    b.setAttribute('aria-label',product);
    b.onclick=()=>{
      mark(b,b.getAttribute('aria-pressed')!=='true');
      draw();
    };
    box.lastChild.append(b);
    row[j]=b;
  }
  return box;
});
setup(`<div class="notelet">«Радуга» · скидка 40 %</div><div class="math dolls"></div>
  <div class="notelet">«Глобус» · два мяча по цене одного</div><div class="math balls"></div>`,()=>{
  get('.dolls').before(rows[0]);
  get('.balls').before(rows[1]);
  toys.flat().forEach(b=>mark(b,false));
  draw();
});
function draw(){
  const [d,b]=toys.map(row=>row.map(x=>x.getAttribute('aria-pressed')==='true'));
  get('.dolls').textContent=d.map(on=>on?'d · 60/100':'d').join(' + ');
  get('.balls').textContent=b.map(on=>on?'0':'b').join(' + ');
  let hint;
  if (d[0]||d[2]) hint='У куклы в начале пары полная цена. Посмотри на её номер.';
  else if(b[6]) hint='Седьмой мяч остался один. Какую цену назначили мячу без пары?';
  else if([0,2,4].some(i=>b[i]&&b[i+1])) hint='Два мяча по цене одного. За один мяч в каждой паре всё-таки платят.';
  else if(!d[1]||!d[3]) hint='У каждой пары кукол есть своя вторая кукла. Проверь обе пары.';
  else if(![0,2,4].every(i=>b[i]||b[i+1])) hint='У кукол всё верно. Посмотри, в какой паре мячей ещё нет бесплатного.';
  say(hint||'Верно! В «Радуге» две куклы идут за полную цену и две за 60 %. В «Глобусе» платят за 4 мяча.', !hint);
}
