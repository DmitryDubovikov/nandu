const values=[8,24,98,198,200,210,288,300];
let chosen, segment, longest;
setup('<div class="pick"></div><div class="row strip"></div><div class="notelet">Под лентой подписаны числа. Золотым отмечены выбранные цифры.</div><div class="math length"></div>',()=>{
  if(!get('.pick button')) get('.pick').append(buttons(values,'Чётное число',i=>show(i)));
  show(null);
});
function show(i) {
  all('.pick button').forEach((b,j)=>mark(b,i===j));
  chosen=new Set();
  const n=values[i];
  get('.strip').replaceChildren();
  get('.length').textContent='';
  if(!n) return say('Начни с 198. Какие чётные цифры идут без перерыва?');
  const nums=n===300?[299,300]:[n-1,n,n+1];
  segment=nums.join('');
  longest=Math.max(...segment.split(/[13579]/).map(run=>run.length));
  let offset=0;
  for (const num of nums) {
    const start=offset;
    const block=document.createElement('div');
    const row=buttons([...String(num)],'Цифры числа '+num,j=>{
      const pos=start+j;
      if (Number(segment[pos])%2) return say('Цифра '+segment[pos]+' нечётная. На ней полоска обрывается.');
      if(chosen.has(pos)) chosen.delete(pos);else chosen.add(pos);
      draw(n);
    });
    row.style.gap='3px';
    block.append(row);
    block.insertAdjacentHTML('beforeend','<div class="notelet">'+num+'</div>');
    get('.strip').append(block);
    offset+=String(num).length;
  }
  draw(n);
}
function draw(n){
  all('.strip button').forEach((b,i)=>{mark(b,chosen.has(i));b.classList.toggle('gold',chosen.has(i));});
  get('.length').textContent='Отмечено цифр — '+chosen.size;
  if (!chosen.size) return say('Нажимай на цифры одной полоски. Повторное нажатие снимает метку.');
  if (Math.max(...chosen)-Math.min(...chosen)+1!==chosen.size) return say('Внутри полоски пропуск. Оставь только цифры, которые идут подряд.');
  if (chosen.size<longest) return say('Эти цифры идут подряд. Поищи полоску подлиннее в том же куске.');
  const tail=n===300?'Лента кончается, дописывать 301 нельзя.':n===98||n===198||n===210?'Нечётная цифра внутри числа тоже обрывает полоску.':'Последняя цифра следующего нечётного числа остановила полоску.';
  say('Нашлась самая длинная полоска в этом куске. '+tail,true);
}
