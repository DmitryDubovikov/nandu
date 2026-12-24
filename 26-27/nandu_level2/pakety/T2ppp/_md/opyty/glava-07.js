// Точки E и F неподвижны. Меняется лишь шаг линейки под отрезком RS.
let setCount;
function draw(n) {
  const fits = n%6===0;
  let svg = '<path d="M48 70H528" stroke="#aebed1" stroke-width="4"/>'+
    '<path d="M128 70H448" stroke="#5ba8f5" stroke-width="5"/>';
  for(let i=0;i<=n;i++) {
    const x=48+480*i/n;
    svg+='<path d="M'+x+' 91V112" stroke="#e0e8f0" stroke-width="2"/>';
    if(i<n) svg+='<path d="M'+x+' 101h'+480/n+'" stroke="'+(i%2?'#c58af9':'#5ba8f5')+'" stroke-width="6"/>';
  }
  [48,128,448,528].forEach((x,i)=>{
    const color = i===0||i===3?'#e0e8f0':fits?'#5fd38d':'#f0a83c';
    svg+='<path d="M'+x+' 57V124" stroke="'+color+'" stroke-width="2" stroke-dasharray="4 3"/>'+
      '<circle cx="'+x+'" cy="70" r="6" fill="'+color+'"/>'+
      '<text x="'+x+'" y="43" text-anchor="middle" font-size="20">'+'REFS'[i]+'</text>';
  });
  get('svg').innerHTML=svg;
  get('.math').textContent=fits?'В делениях линейки   RE = '+n/6+', EF = '+(2*n/3)+', FS = '+n/6:'Число равных частей RS равно '+n;
  if (n===6) say('Получилось! Крайние отрезки занимают по одному кирпичу. Попробуй разделить каждый пополам.',true);
  else if (n===12) say('Совпало! Крайние отрезки занимают по два кирпича. Можно ли взять кирпич покрупнее?',true);
  else if(n%3===0) say('Длина EF равна целому числу делений, а концы E и F оказались между штрихами. Подбери шаг, чтобы на деления попали и концы.');
  else say('Пунктиры от E и F проходят мимо штрихов. Что будет, если число частей делится на 3?');
}
function reset() {
  if(setCount) setCount(3);
}
setup('<svg viewBox="0 0 576 140" role="img" aria-label="Отрезок RS с точками E и F над линейкой"></svg><div class="math"></div>',reset);
setCount=slider('Число частей',1,12,draw);
reset();
