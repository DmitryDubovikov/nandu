let last,selected;
setup('<div class="end"></div><div class="math digits"></div><div class="first"></div><div class="notelet">Отметь первые цифры. Повторное нажатие снимает метку.</div><div class="row totals"></div>',()=>{
  if (!get('.end button')) {
    get('.end').append(buttons(['Конец 0','Конец 2','Конец 4','Конец 6','Конец 8'],'Последняя цифра',i=>choose(2*i)));
    get('.first').append(buttons([...'0123456789'],'Какие первые цифры годятся?',i=>{
      if (i===0) return say('Запись 0…'+last+' не даст трёхзначного числа. Сотни не могут быть нулевыми.');
      if (i===last) return say('На конце уже стоит '+last+'. Повторять цифры нельзя.');
      if (selected.has(i)) selected.delete(i); else selected.add(i);
      draw();
    }));
  }
  get('.totals').replaceChildren();
  choose(null);
});
function choose(d) {
  last=d;selected=new Set();
  all('.end button').forEach((b,i)=>mark(b,2*i===last));
  draw();
}
function draw() {
  const done=selected.size===(last===0 ? 9 : 8);
  all('.first button').forEach((b,i)=>{b.disabled=last===null;mark(b,selected.has(i));});
  const first=Array.from(selected).at(-1);
  const middle=[...'0123456789'].find(d=>+d!==first && +d!==last);
  get('.digits').innerHTML=[first??'·',first===undefined?'·':middle,last??'·'].map((d,i)=>'<span class="tile '+(['blue','','gold'][i])+'">'+d+'</span>').join(' ');
  if(last===null) return say('Для начала выбери последнюю цифру номера.');
  if(!done) return say('Отмечено первых цифр — '+selected.size+'. '+(first===undefined?'Какие запреты действуют в начале?':'Вверху пример с последней отмеченной цифрой. Найди остальные варианты начала.'));
  if (!get('.total'+last)) get('.totals').insertAdjacentHTML('beforeend','<span class="tile total'+last+'" style="font-size:16px">…'+last+' → '+selected.size+'</span>');
  const both=get('.total0') && get('.totals').childElementCount>1;
  say((last===0?'Два запрета совпали. Годятся все девять ненулевых цифр.':'Запрещены 0 и '+last+'. Осталось восемь первых цифр.')+(both?' Только при нуле в конце число вариантов больше на один.':' Теперь сравни с концом '+(last===0?2:0)+'.'),true);
}
