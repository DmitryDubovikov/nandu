const faces=[2,3,5,7,8];
let digits, found;
setup('<div class="spin"></div><div class="math remainders"></div><div class="math result"></div><div class="row found"></div>',()=>{
  if(!get('.spin button')) ['Первая','Вторая','Третья'].forEach((name,index)=>{
    const row=buttons(faces,name+' цифра',i=>{
      if(index<2 && digits[index]!==faces[i]){
        found.clear();
        digits[2]=null;
      }
      digits[index]=faces[i];
      draw();
    });
    row.insertAdjacentHTML('afterbegin','<b>'+name+'</b>');
    get('.spin').append(row);
  });
  digits=[null,null,null];found=new Set();
  draw();
});
function draw(){
  const [a,b,c]=digits;
  const tile=d=>'<span class="tile '+(d===null?'':'blue')+'">'+(d===null?'·':d%3)+'</span>';
  all('.spin .row').forEach((row,j)=>[...row.querySelectorAll('button')].forEach((button,i)=>{
    mark(button,digits[j]===faces[i]);
    button.disabled=j===2 && (a===null || b===null);
  }));
  get('.remainders').innerHTML='Остатки '+digits.map(tile).join(' + ');
  get('.result').textContent='';
  get('.found').replaceChildren();
  if(a===null||b===null) return say('На волчке пять цифр. Первые два запуска выбери сам.');
  if(c===null) return say('Пока сумма остатков '+(a%3+b%3)+'. Какой остаток нужен для делимости на 3?');
  const sum=a%3+b%3+c%3;
  const value=100*a+10*b+c;
  get('.result').textContent=value+' → сумма цифр '+(a+b+c)+' → сумма остатков '+sum;
  if (sum%3===0) found.add(value);
  get('.found').innerHTML=[...found].sort().map(n=>'<span class="tile">'+n+'</span>').join('');
  if (sum%3) return say('Остаток от деления '+sum+' на 3 равен '+sum%3+'. Число '+value+' не подходит. Измени третью цифру.');
  const done=found.size===faces.filter(d=>(a+b+d)%3===0).length;
  if(!done) return say('Число '+value+' делится на 3. Найди другие последние цифры с тем же остатком.');
  const task = a%3===2 || b%3===2 ? 'Замени одну из первых цифр другой с тем же остатком и сравни результат.' : 'Теперь попробуй начать с 22, а затем с 52.';
  say('Все подходящие окончания найдены. Нужен остаток '+c%3+'. '+task,true);
}
