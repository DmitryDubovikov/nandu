const hives = new Set();
const column = i=>i%6+1;
const closedBy = i=>[...hives].find(h=>Math.abs(column(h)-column(i))<2);
function drawMeadow() {
  const columns=[...hives].map(column).sort();
  all('.field button').forEach((b,i)=>{
    const busy=hives.has(i), closed=closedBy(i)!==undefined;
    b.textContent=busy ? 'У' : closed ? '×' : column(i);
    mark(b,busy);
    b.classList.toggle('gold',busy);
    b.style.color=closed&&!busy ? '#fc9195' : '';
    b.setAttribute('aria-label',(i<6?'Верхний':'Нижний')+' ряд, столбец '+column(i)+
      (busy?', улей':closed?', закрыт':', свободен'));
  });
  get('.math').textContent='Столбцы с ульями — ' + (columns.join(', ')||'пока нет');
  if (!columns.length) return say('Выбери участок. Крестики покажут, куда нельзя поставить следующий улей.');
  if (columns.length===3) return say('Три улья на месте. Измени ряд одного улья, сохранив столбец. Помешает ли он соседям?',true);
  if (Array.from({length:6},(_,i)=>i).every(i=>closedBy(i)!==undefined))
    return say('Третий улей поставить некуда. Сними один улей и попробуй сдвинуть его к краю.');
  say('Один улей закрывает и верх, и низ соседних столбцов. Поставь следующий улей или сними этот.');
}
function place(i) {
  if (hives.has(i)) hives.delete(i);
  else {
    const h=closedBy(i);
    if(h!==undefined) return say('Участки касаются ' + (column(h)===column(i)||Math.floor(h/6)===Math.floor(i/6) ? 'стороной' : 'углом') +
      '. Мешает улей в столбце ' + column(h) + '.');
    if(hives.size===3) return say('Все три улья уже стоят. Сначала сними один.');
    hives.add(i);
  }
  drawMeadow();
}
setup('<div class="field"></div><div class="math"></div><div class="notelet">У — улей, × — закрытый участок. Цифры показывают номера свободных столбцов.</div>',()=>{
  hives.clear();
  const field=get('.field');
  field.replaceChildren(...['Верхний ряд','Нижний ряд'].map((name,row)=>
    buttons([1,2,3,4,5,6],name,i=>place(6*row+i))));
  drawMeadow();
});
