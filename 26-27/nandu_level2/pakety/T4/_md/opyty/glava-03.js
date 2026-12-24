const places = ['Развилка','Озеро','Мост','Ферма'];
const numbers = Array.from({length:20}, (_,i) => i + 2);
const coords = [[216,120],[44,45],[388,45],[216,274],[130,82.5],[302,82.5],[216,197],[388,197]];
let values, active;
function draw() {
  const [m,...ends] = values;
  const signs = ends.map(n => n && m ? n + m : null);
  const total = signs.every(Boolean) ? signs.reduce((a,b) => a+b,0) : null;
  const nums = [...values,...signs,total];
  const repeats = nums.filter((n,i) => n && nums.indexOf(n) < i);
  const chart = get('svg');
  chart.innerHTML = '<path d="M44,45L216,120L388,45M216,120V274" fill="none" stroke="#71849b" stroke-width="3"/>'+
    coords.map(([x,y],i) => {
      const n = nums[i];
      const bad = n > 21 || repeats.includes(n);
      const col = bad ? '#ff8985' : i===active ? '#ffc364' : i<4 ? '#8fc5ff' : '#c9dbef';
      const shape = i<4 ? '<circle r="21"' : '<rect x="-21" y="-21" width="42" height="42" rx="3"';
      const label = places[i] || (i===7 ? 'Щит' : '');
      const line = i===0 ? -34 : i===3 ? 41 : -28;
      return '<g transform="translate('+x+' '+y+')">'+shape+' stroke="'+col+'" stroke-width="'+(i===active ? 4 : 2)+
        '" fill="'+(bad ? '#582d38' : i===active ? '#41321c' : '#182536')+'"/>'+
        '<text text-anchor="middle" font-size="21" y="7">'+(n || '·')+'</text>'+
        '<text text-anchor="middle" font-size="16" y="'+line+'">'+label+'</text></g>';
    }).join('');
  chart.setAttribute('aria-label', [...places,'К озеру','К мосту','К ферме','Щит'].map((s,i) => s+' '+(nums[i] || 'пусто')).join(', '));
  all('.places button').forEach((b,i) => {
    b.textContent = places[i]+' · '+(values[i] || '?');
    mark(b,i===active);
    b.classList.toggle('gold',i===active);
  });
  all('.numbers button').forEach((b,i) => mark(b,values[active]===numbers[i]));
  get('.least').disabled = !m;
  get('.math').textContent = total ? signs.join(' + ')+' = '+total+'    ·    '+(total>21 ? 'больше 21' : 'не больше 21') :
    'Щит = сумма трёх квадратов';
  if (!m) say('Начни с развилки. Чтобы заменить число, нажми название места, затем новое число.');
  else if (!total) say('Заполни остальные кружки или возьми для концов троп три наименьших свободных числа.');
  else if (new Set(values).size !== 4) say('В кружках есть одинаковые числа. Замени одно из них, затем проверь квадраты.');
  else if (total>21) {
    const least = 3*m + numbers.filter(n => n!==m).slice(0,3).reduce((a,b) => a+b,0);
    if (total===least) say('Даже с самыми маленькими свободными числами вышло '+least+'. На развилке нужно меньшее число.');
    else say('На щите перебор на '+(total-21)+'. Уменьши числа на концах или проверь, сколько даст самая маленькая тройка.');
  }
  else if (repeats.length) say('На щите не больше 21, но число '+repeats[0]+' есть и в кружке, и в квадрате. Найди два конца троп с разностью '+m+'.');
  else say('Все восемь чисел разные и не больше 21. Поменяй местами два числа на концах. Что станет с суммой на щите?', true);
}
function reset() {
  values = [null,null,null,null];
  active = 0;
  draw();
}
setup('<svg viewBox="0 0 432 324" role="img" style="max-width:405px"></svg><div class="math"></div>'+
  '<div class="places"></div><div class="numbers" style="max-width:610px;margin:auto"></div>'+
  '<div class="row"><button class="least" type="button">Три наименьших числа для концов троп</button></div>', reset);
get('.places').append(buttons(places,'Где менять число',i => { active=i; draw(); }));
get('.numbers').append(buttons(numbers,'Число в выбранном кружке',i => {
  values[active] = numbers[i];
  const next = values.indexOf(null);
  if (next!==-1) active=next;
  draw();
}));
get('.least').onclick = () => {
  const m=values[0];
  values = [m, ...numbers.filter(n=>n!==m).slice(0,3)];
  active=3;
  draw();
};
reset();
