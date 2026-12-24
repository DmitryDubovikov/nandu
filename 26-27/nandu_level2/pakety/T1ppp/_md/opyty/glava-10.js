const weights = [2,3,6,8,10,12,14];
const picked = new Set();
setup(`<svg viewBox="0 0 560 253" role="img" aria-label="Сравнение веса тыквы и выбранных гирь"></svg>
  <div class="math"></div>`, () => {
  picked.clear();
  draw();
});
lab.prepend(buttons(weights.map(n=>n+' кг'),'Гири на правой чаше',i=>{
  const n=weights[i];
  if (picked.has(n)) picked.delete(n);
  else picked.add(n);
  draw();
}));
draw();

function draw(){
  const nums = weights.filter(n=>picked.has(n));
  const total = nums.reduce((s,n)=>s+n,0);
  const delta = total-40;
  const tilt = Math.sign(delta)*Math.min(21,Math.abs(delta)*2+5);
  all('.row button').forEach((b,i)=>mark(b,picked.has(weights[i])));
  const shade = delta===0 ? '#67d99d' : '#9ab3cb';
  function pan(x,y,content) {
    return '<g transform="translate('+x+' '+y+')">'+
      '<path d="M-110 118L0 0L110 118" stroke="#6888a3" fill="none" stroke-width="1.5"/>'+
      '<path d="M-110 118H110L96 128H-96Z" fill="'+shade+'"/>'+content+'</g>';
  }
  const pumpkin = '<path d="M2 58Q-4 42 6 36" stroke="#9fbc7d" fill="none" stroke-width="7"/>'+
    [42,29,15].map((r,i)=>'<ellipse cx="0" cy="84" rx="'+r+'" ry="33" fill="#e89447" stroke="#bd6628" stroke-width="2"/>').join('')+
    '<text x="0" y="90" text-anchor="middle" style="fill:#422205;font-size:18px">40 кг</text>';
  const drawnWeights = nums.map((n,i)=>{
    const x = (i-(nums.length-1)/2)*29;
    const h = 20+2*n;
    return '<g transform="translate('+x+' 117)">'+
      '<circle cy="'+(-h-3)+'" r="5" fill="none" stroke="#abc9e7" stroke-width="3"/>'+
      '<rect x="-13" y="'+(-h)+'" width="26" height="'+h+'" rx="4" fill="#294968" stroke="#abc9e7"/>'+
      '<text y="-7" text-anchor="middle" font-size="15">'+n+'</text></g>';
  }).join('');
  get('svg').innerHTML = '<path d="M245 223L280 45L315 223Z" fill="#38516c"/>'+
    '<path d="M130 '+(45-tilt)+'L430 '+(45+tilt)+'" stroke="'+shade+'" stroke-width="7" stroke-linecap="round"/>'+
    '<circle cx="280" cy="45" r="8" fill="#e3b85c"/>'+
    pan(130,45-tilt,pumpkin)+pan(430,45+tilt,drawnWeights)+
    '<g text-anchor="middle" font-size="17"><text x="130" y="231">Тыква · 40 кг</text>'+
    '<text x="430" y="231">Гирь на чаше · '+nums.length+'</text></g>';
  get('.math').textContent = nums.length ? nums.join(' + ')+' = '+total+' кг' : 'Правая чаша пуста';
  if (!nums.length) say('Набери 40 кг как можно меньшим числом гирь.');
  else if (delta===0 && nums.length===4) say('Равновесие! Теперь возьми три самые тяжёлые гири. Почему других троек уже не надо проверять?',true);
  else if (delta===0) say('Равновесие есть. Сможешь ли обойтись меньшим числом гирь?',true);
  else if (delta>0 && nums.length>4) say('Перевес на '+delta+' кг. Сними одну гирю и посмотри, какая чаша окажется тяжелее.');
  else if (delta>0) say('Перевес на '+delta+' кг. Попробуй заменить одну гирю более лёгкой.');
  else if (total===36 && nums.length===3) say('Даже три самые тяжёлые гири легче тыквы на 4 кг. Что это доказывает?');
  else if (delta===-1) say('Не хватает 1 кг, а такой гири нет. Попробуй снять одну или две и заменить другими.');
  else say('Не хватает '+(-delta)+' кг. Добавь ещё одну гирю или сделай замену.');
}
