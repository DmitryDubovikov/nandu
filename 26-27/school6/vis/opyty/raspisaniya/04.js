const jobs = [['рубашки',70,30,'#5fd38d'], ['скатерти',90,60,'#bd9cf7'],
  ['носки',20,50,'#ffc367'], ['джинсы',40,80,'#78bdff']];
const order = [];
const add = buttons(jobs.map(j=>j[0]),'Следующая партия',i=>{
  order.push(i);
  draw();
});
const controls = buttons(['Убрать последнюю','Порядок Джонсона'],'Изменить порядок',i=>{
  if (i===0) order.pop();
  else order.splice(0,order.length,2,3,1,0);
  draw();
});
function draw() {
  jobs.forEach((j,i)=> {add.children[i].disabled = order.includes(i)});
  controls.children[0].disabled = !order.length;
  let end1 = 0, end2 = 0, idle = 0, chart = '';
  const text=(x,y,s,c='#e8eef6')=>`<text x="${x}" y="${y}" text-anchor="middle" fill="${c}">${s}</text>`;
  const x=t=>82+1.28*t;
  function stripe(a,b,y,c,name) {
    return `<rect x="${x(a)+1}" y="${y}" width="${x(b)-x(a)-2}" height="27" rx="3" fill="${c}" fill-opacity=".24" stroke="${c}"/>`+
      text(x((a+b)/2),y+19,name[0]);
  }
  chart += text(40,27,'стирка') + text(40,62,'сушка');
  for (let t=0;t<=350;t+=50) chart += `<path d="M${x(t)} 4v72" stroke="#34465a"/>` + text(x(t),95,t,'#b6c6d6');
  ['Партия','Стирка','Сушка','Кто ждёт и сколько'].forEach((s,i)=>{
    chart += text([62,185,299,454][i],131,s,'#b6c6d6');
  });
  order.forEach((j,i)=>{
    const [name,w,d,c] = jobs[j], start1 = end1;
    end1 += w;
    const start2 = Math.max(end1,end2), gap = end1-end2, y = 165+31*i;
    const note = gap>0 ? 'сушилка '+gap+' мин' : gap<0 ? 'бельё '+(-gap)+' мин' : 'никто';
    if (gap>0) idle += gap;
    end2 = start2+d;
    chart += stripe(start1,end1,8,c,name)+stripe(start2,end2,43,c,name);
    chart += text(62,y,name,c)+text(185,y,start1+'–'+end1)+text(299,y,start2+'–'+end2)+text(454,y,note);
  });
  if (!order.length) chart+=text(277,184,'Выбери первую партию белья.');
  get('svg').innerHTML=chart;
  get('.math').textContent=`Конец сушки: ${end2} мин. Простой сушилки: ${idle} мин.`;
  if (order.length<4) say(order.length?'Выбери следующую партию. Сначала прикинь, когда она попадёт в сушилку.':
    'На шкале и в таблице указаны минуты. Буква на полоске — первая буква названия партии.');
  else say(end2===250?'Получилось 250 минут! Из них 220 минут сушилка работала и 30 минут ждала.' :
    `Стирка заняла 220 минут, сушка тоже 220. Сушилка ждала ещё ${idle} мин. Попробуй сократить её простой.`,end2===250);
}
setup('<div class="orders"></div><svg viewBox="0 0 555 272" role="img" font-size="16" aria-label="Стирка и сушка по минутам"></svg>' +
  '<div class="math"></div><div class="controls"></div>',()=>{
  order.length=0;
  draw();
});
get('.orders').append(add);
get('.controls').append(controls);
