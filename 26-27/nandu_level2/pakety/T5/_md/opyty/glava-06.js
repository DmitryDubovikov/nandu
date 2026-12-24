const values = [3,5,9,15,25], factors = [[3],[5],[3,3],[3,5],[5,5]];
let doors;
function draw() {
  const chosen = doors.filter(d=>d!==null);
  const list = chosen.flatMap(d=>factors[d]);
  const product = chosen.reduce((p,d)=>p*values[d],1);
  all('.doors .row').forEach((row,i)=>{
    Array.from(row.querySelectorAll('button')).forEach((b,j)=>mark(b,j===doors[i]));
  });
  get('.math').textContent = doors.map(d=>d===null?'□':values[d]).join(' · ')+(chosen.length===3?' = '+product:'');
  const single = [];
  let root = 1;
  get('.pairs').innerHTML = [3,5].map(p=>{
    const n = list.filter(k=>k===p).length;
    const pairs = Math.floor(n/2);
    root *= p**pairs;
    if (n%2) single.push(p);
    return '<div class="row"><b>'+(p===3?'Тройки':'Пятёрки')+'</b>'+
      ('<span class="tile blue">'+p+' · '+p+'</span>').repeat(pairs)+
      (n%2 ? '<span class="tile gold">'+p+'</span>' : '')+(!n?'пока нет':'')+'</div>';
  }).join('');
  if (!chosen.length) return say('Нажми на число в строке каждой двери. Повторять числа можно.');
  const trouble = single.length===2 ? 'Без пары остались 3 и 5. ' :
    single.length===1 ? 'Без пары остался множитель '+single[0]+'. ' : 'Все множители уже в парах. ';
  if (chosen.length<3) return say(trouble+(chosen.length===2?'Какая табличка завершит квадрат?':'Выбери ещё одну табличку.'));
  if (single.length) return say('Квадрата нет. '+trouble+'Замени одну из табличек.');
  say('Квадрат получился! Берём по одному множителю из каждой пары. '+product+' = '+root+' · '+root+'. '+
    (new Set(chosen).size===3?'Все три таблички разные.':'Получится ли с тремя разными?'),true);
}
function reset() {
  doors = [null,null,null];
  draw();
}
setup('<div class="doors"></div><div class="math"></div><div class="pairs"></div>'+
  '<div class="notelet">Синим отмечены пары, золотым отмечены одиночные множители.</div>',reset);
['Первая','Вторая','Третья'].forEach((name,i)=>{
  const row = buttons(values,name+' дверь', j=>{doors[i]=j;draw();});
  const title = document.createElement('b');
  title.textContent = name;
  row.prepend(title);
  get('.doors').append(row);
});
reset();
