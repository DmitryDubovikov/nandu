let change;
setup('<div class="notelet">Строка — вторая цифра талона, столбец — третья.</div><div class="grid" role="img"></div><div class="math"></div>',()=>{
  if(!change){
    const grid=get('.grid');
    grid.style.cssText='display:grid;grid-template-columns:repeat(11,34px);width:max-content;margin:10px auto;gap:2px;font:15px var(--mono)';
    for(let a=-1;a<=9;a++)for(let b=-1;b<=9;b++){
      const cell=document.createElement('span');
      cell.style.cssText='text-align:center;border-radius:3px;line-height:29px;color:#a8b8ce';
      if(a===-1||b===-1)cell.textContent=Math.max(a,b)<0?'':Math.max(a,b);
      else {cell.dataset.pair=String(a)+b;cell.style.border='1px solid #35495d';}
      grid.append(cell);
    }
    change=slider('Сумма t',0,18,draw);
  }
  change(8);
});
function draw(t){
  const lo=Math.max(0,t-9), hi=Math.min(9,t);
  const pairs=[];
  all('[data-pair]').forEach(cell=>{
    const s=cell.dataset.pair;
    const on=Number(s[0])+Number(s[1])===t;
    if(on)pairs.push(s);
    cell.textContent=on?s:'';
    cell.style.background=on?(t>9?'#805319':'#206144'):'transparent';
    cell.style.color='#fff';
  });
  get('.grid').setAttribute('aria-label','Пары с суммой '+t+': '+pairs.join(', '));
  get('.math').textContent='N = '+(t<=9?t+' + 1':'19 − '+t)+' = '+pairs.length;
  say('Первая цифра пары от '+lo+' до '+hi+' включительно. '+(t===9?'Подходят все десять цифр!':t>9?'Меньше взять нельзя, вторая превысит 9.':'Больше взять нельзя, вторая станет отрицательной.'),t===9);
}
