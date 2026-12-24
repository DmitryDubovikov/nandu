const items = [['плащ', 4, 5, '#bd9cf7'], ['шляпа', 1, 10, '#5fd38d'], ['костюм дракона', 6, 8, '#78bdff']];
let order;
function draw(previous) {
  let days = 0, chart = '';
  const waits = [], delays = [];
  const label = (x,y,v,fill='#e8eef6') => `<text x="${x}" y="${y}" text-anchor="middle" fill="${fill}">${v}</text>`;
  ['Очередь','Дней работы','Срок','Готово','Опоздание'].forEach((s,i) => {
    chart += label([86,222,312,400,497][i],20,s,'#b6c6d6');
  });
  order.forEach((index,i) => {
    const [name,time,due,color] = items[index], y = 54 + 34*i;
    days += time;
    waits.push(days);
    const late = Math.max(0, days-due);
    delays.push(late);
    chart += label(86,y,(i+1)+'. '+name,color) + label(222,y,time) + label(312,y,due) +
      label(400,y,days) + label(497,y,late,late ? '#ff9396' : '#5fd38d');
  });
  get('svg').innerHTML = chart;
  const sum = waits.reduce((a,b) => a+b), worst = Math.max(...delays);
  get('.math').textContent = 'Сумма ожиданий: '+waits.join(' + ')+' = '+sum+' дн.';
  get('.worst').textContent = 'Самое большое опоздание: '+worst+' дн.';
  const result = sum === 17 ? 'Сумма ожиданий самая маленькая. А что с опозданием?' :
    worst === 2 ? 'Опоздать меньше нельзя. А для суммы 17 дней шляпу пришлось бы шить первой.' :
    'Проверь, у кого из соседей срок раньше.';
  say((previous ? `До обмена сумма ожиданий была ${previous.sum} дн., самое большое опоздание ${previous.worst} дн. ` : '') + result, worst===2 || sum===17);
  return {sum, worst};
}
let current;
setup('<svg viewBox="0 0 555 139" font-size="16" role="img" aria-label="Очередь, длительности, сроки, дни готовности и опоздания"></svg>' +
  '<div class="controls"></div><div class="math"></div><div class="math worst"></div>', () => {
  order = [0,1,2];
  current = draw();
});
get('.controls').append(buttons(['Поменять 1 и 2','Поменять 2 и 3'],'Обмен соседей',i => {
  [order[i],order[i+1]] = [order[i+1],order[i]];
  current = draw(current);
}));
