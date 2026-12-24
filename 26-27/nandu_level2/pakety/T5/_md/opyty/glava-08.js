const options = [[2,5,6,8,9],[1,3,4,7],[0,1,2,4,5,8]];
let first, third, picked;
function draw() {
  const complete = first!==null && third!==null;
  all('.boxes .row').forEach((row,i)=>{
    Array.from(row.querySelectorAll('button')).forEach((b,j)=>{
      const digit = options[i][j];
      mark(b, i===2?picked.has(digit):digit===(i?third:first));
      b.disabled = i===2 && !complete;
    });
  });
  get('.check').disabled = !complete || !picked.size;
  get('.prefix').innerHTML = [first,7,third,null].map(n=>'<div style="text-align:center">'+
    '<span class="tile">'+(n??'□')+'</span><div class="notelet">'+(n===null?'?':n%3)+'</div></div>').join('');
  get('.math').textContent = complete ? 'Сумма остатков первых трёх цифр равна '+(first%3+1+third%3) : '';
  if (!complete) return say('Составь начало номера. Под каждой цифрой виден её остаток от деления на 3.');
  say('Выбери все подходящие последние цифры. Повторное нажатие снимает выбор.');
}
function check() {
  const sum = first+7+third;
  const wrong = [...picked].find(n=>(sum+n)%3);
  if (wrong!==undefined) return say('У номера '+first+'7'+third+wrong+' сумма цифр '+(sum+wrong)+', остаток '+(sum+wrong)%3+'. Проверь последнюю цифру.');
  const good = options[2].filter(n=>(sum+n)%3===0);
  if (good.length>picked.size) return say('Все выбранные цифры подходят. Есть ещё цифры с таким же остатком.');
  say('Верно! '+good.map(d=>''+first+7+third+d).join(', ')+'. Нужен остаток '+good[0]%3+'. Замени первую цифру, сохранив её остаток.', true);
}
function reset() {
  first = third = null;
  picked = new Set();
  draw();
}
setup('<div class="row prefix"></div><div class="math"></div><div class="boxes"></div>'+
  '<div class="row"><button type="button" class="check">Проверить</button></div>',reset);
options.forEach((values,i)=>{
  const label = ['Первая','Третья','Последние'][i];
  const row = buttons(values,label+' '+(i===2?'цифры':'цифра'),j=>{
    const n = values[j];
    if (i===2) {
      if (picked.has(n)) picked.delete(n); else picked.add(n);
    } else {
      if (i===0) first=n; else third=n;
      picked.clear();
    }
    draw();
  });
  const title = document.createElement('b');
  title.textContent = label;
  row.prepend(title);
  get('.boxes').append(row);
});
get('.check').onclick=check;
reset();
