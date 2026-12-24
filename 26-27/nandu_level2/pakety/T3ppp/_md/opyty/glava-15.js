const factors=[2,2,3,3,5];
let picked, found;
function draw(){
  all('.row button').forEach((b,i)=>{mark(b,picked.includes(i));b.classList.toggle('gold',picked.includes(i));});
  const area=get('.math');
  area.textContent='Два множителя дадут одну цифру';
  if(picked.length<2) say(picked.length?'Добавь второй множитель.':'Выбери пару. Две одинаковые двойки можно выбрать вместе.');
  else {
    const [a,b]=picked.map(i=>factors[i]).sort();
    const p=a*b;
    area.textContent=a+' · '+b+' = '+p;
    if(p>9) say('Получилось двузначное число. Выбери новую пару.');
    else {
      const digits=factors.filter((_,i)=>!picked.includes(i)).concat(p).sort().join(' ');
      const repeat=found.has(digits);
      found.add(digits);
      area.textContent+='   →   '+digits;
      say(repeat?'Этот состав уже есть. Перестановка одинаковых множителей его не меняет.':
        found.size===3?'Найдены все три состава! С пятёркой даже самая маленькая пара даёт 10.':
        'Есть новый состав! Выбери следующую пару.',true);
    }
  }
  get('.notelet').textContent=found.size?'Найденные составы: '+Array.from(found).join('   ·   '):'Составов пока нет';
}
function reset(){picked=[];found=new Set();draw();}
setup('<div class="math"></div><div class="notelet"></div>',reset);
const picks=buttons(factors,'Простые множители числа 180',i=>{
  if(picked.length===2)picked=[];
  if(picked.includes(i))picked=[];else picked.push(i);
  draw();
});
Array.from(picks.children).forEach((b,i)=>{
  b.style.cssText='height:54px;width:54px;border-radius:50%;font:22px var(--mono)';
  b.setAttribute('aria-label','Множитель '+factors[i]+', место '+(i+1));
});
lab.prepend(picks);
draw();
