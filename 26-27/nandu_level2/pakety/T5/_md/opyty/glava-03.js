const cards = [1,3,4,5,6,8], names = ['на столе','в первой стопке','во второй стопке'];
let where, found;
function draw() {
  const sums = [0,0,0], piles = [[],[],[]];
  cards.forEach((n,i) => {
    sums[where[i]] += n;
    piles[where[i]].push(n);
  });
  all('.cards button').forEach((b,i) => {
    b.classList.toggle('blue',where[i]===1);
    b.classList.toggle('gold',where[i]===2);
    b.setAttribute('aria-label','Карточка '+cards[i]+', '+names[where[i]]+'. Переместить '+['в первую стопку','во вторую стопку','на стол'][where[i]]);
  });
  [1,2,0].forEach((n,i)=>{
    const row = all('.pile')[i];
    const name = ['На столе','Первая стопка','Вторая стопка'][n];
    row.innerHTML = '<b style="min-width:150px">'+name+'</b>'+piles[n].map(k=>
      '<span class="tile '+['','blue','gold'][n]+'">'+k+'</span>').join('')+
      (piles[n].length ? '<b>Сумма '+sums[n]+'</b>' : 'Пусто');
  });
  const [left,a,b] = sums;
  if (a===b && a) found.add(a);
  get('.notelet').textContent = found.size ? 'Найденные суммы в одной стопке · '+[...found].sort((u,v)=>u-v).join(', ') : 'Пока нет двух равных непустых стопок.';
  if (!a && !b) return say('Нажми на карточку. Синим отмечена первая стопка, золотым вторая.');
  if (a===b) return say('Есть две стопки по '+a+'! На столе осталось '+left+'. '+(left===1 ? 'Поместится ли ещё по единице в обе стопки?' : 'Попробуй получить другую сумму.'),true);
  const diff = Math.abs(a-b);
  if (!left) return say('На столе ничего нет. Можно ли разделить нечётную сумму 27 поровну?');
  say((a>b ? 'В первой' : 'Во второй')+' стопке на '+diff+' больше. '+
    (diff>left ? 'Оставшихся карточек не хватит, придётся переложить одну из взятых.' : 'Чем дополнить меньшую сумму?'));
}
function clearPiles() {
  where = cards.map(()=>0);
  draw();
}
setup('<div class="cards"></div><div class="row pile"></div><div class="row pile"></div><div class="row pile"></div>'+
  '<div class="notelet"></div><div class="row"><button type="button" class="clear">Вернуть карточки на стол</button></div>',
  ()=>{found = new Set(); clearPiles();});
get('.cards').append(buttons(cards,'Карточки',i=>{where[i]=(where[i]+1)%3;draw();}));
get('.clear').onclick = clearPiles;
clearPiles();
