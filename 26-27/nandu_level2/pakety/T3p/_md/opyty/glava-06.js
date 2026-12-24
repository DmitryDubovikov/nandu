const shelves = [[0,1],[2,3,4],[5,6,7,8]], boxes = new Set();
function showBoxes() {
  const empty=[];
  shelves.forEach((s,i)=>{
    if (!s.some(n=>boxes.has(n))) empty.push(i+1);
    const row=all('.shelves .row')[i];
    row.querySelector('b').style.color=boxes.size===4 && empty.includes(i+1) ? 'var(--gold)' : '';
  });
  all('.shelves button').forEach((b,i)=>{
    b.textContent=boxes.has(i) ? '■' : '·';
    mark(b,boxes.has(i));
    b.classList.toggle('gold',boxes.has(i));
  });
  const count=get('.math');
  if (boxes.size<4) {
    count.textContent='Коробок на полках ' + boxes.size + ' из 4';
    return say('Выбери ещё ' + (4-boxes.size) + (boxes.size===3 ? ' ячейку.' : ' ячейки.'));
  }
  count.textContent='1' + ' − 1'.repeat(empty.length) + ' = ' + ['1','0','−1'][empty.length];
  if (empty.length===2) say('Пусты полки 1 и 2. Эту расстановку вычли дважды! Чтобы осталось 0, верни её один раз.', true);
  else if (empty.length) say('Пуста только полка ' + empty[0] + '. Вычли один раз, осталось 0. Найди расстановку, которую вычтут дважды.');
  else say('Каждая полка занята. Расстановка остаётся в счёте один раз. Попробуй освободить целую полку.',true);
}
setup('<div class="shelves" style="width:330px;max-width:100%;margin:auto"></div><div class="math"></div>',()=>{
  boxes.clear();
  get('.shelves').replaceChildren();
  shelves.forEach((s,i)=>{
    const label='Полка '+(i+1);
    const row=buttons(s,label,j=>{
      if (boxes.has(s[j])) boxes.delete(s[j]);
      else if (boxes.size<4) boxes.add(s[j]);
      else return say('Все четыре коробки на полках. Нажми на коробку, которую хочешь переставить.');
      showBoxes();
    });
    row.style.justifyContent='flex-start';
    Array.from(row.children).forEach((b,j)=>b.setAttribute('aria-label',label+', ячейка '+(j+1)));
    const title=document.createElement('b'); title.textContent=label; row.prepend(title);
    get('.shelves').append(row);
  });
  showBoxes();
});
