let path, repeat;
const point = (i,r) => {
  const a = (i-1)*Math.PI/27;
  return [220+r*Math.sin(a),220-r*Math.cos(a)];
};
function draw() {
  const step = path.length-1, current = path[step], lit = new Set(path);
  const prev = path[step-1];
  const tracks = path.map(n=>point(n,174).join(',')).join(' ');
  let svg = '<circle cx="220" cy="220" r="174" fill="#102337" stroke="#355b78"/>'+
    '<polyline points="'+tracks+'" fill="none" stroke="#6496c4" stroke-width="1.8"/>';
  for (let n=1;n<=54;n++) {
    const [x,y]=point(n,174), [tx,ty]=point(n,197);
    svg += '<circle cx="'+x+'" cy="'+y+'" r="'+(current===n?8:6)+'" stroke="'+(current===n?'#fff':'#516781')+'" fill="'+
      (current===n?'#69b9ff':lit.has(n)?'#ffbf53':'#182638')+'"/>'+
      '<text x="'+tx+'" y="'+(ty+4.5)+'" font-size="13" text-anchor="middle">'+n+'</text>';
  }
  get('svg').innerHTML = svg + '<rect x="146" y="175" width="148" height="90" rx="22" fill="#102337"/>'+
    '<g text-anchor="middle" font-size="16"><text x="220" y="201">Переходов '+step+'</text>'+
    '<text x="220" y="225">Горит '+lit.size+'</text><text x="220" y="249">Полных кругов '+Math.floor(24*step/54)+'</text></g>';
  get('svg').setAttribute('aria-label','Робот у фонаря '+current+'. Горит '+lit.size+'. Переходов '+step+'.');
  get('.math').textContent = step ? prev+' + 24'+(prev+24>54?' − 54':'')+' = '+current : 'Начало у фонаря 1';
  get('.back').disabled = step===0;
  get('.next').disabled = step===100;
  if (!step) return say('Горит только фонарь 1. Мысленно прибавь 24 и проверь себя.');
  if (repeat!==null) return say((step===repeat?'Первый повтор! ':'Этот фонарь уже горит. ')+
    'За '+repeat+' переходов робот вернулся к началу. '+(step===100?'Сколько фонарей осталось тёмными?':'Из того же места он снова пойдёт тем же путём.'),true);
  say('Зажёгся новый фонарь. '+(prev+24>54?'Прошли через начало круга, поэтому вычли 54. ':'')+'Где будет следующая остановка?');
}
function reset() {
  path = [1];
  repeat = null;
  draw();
}
setup('<svg style="max-width:460px" role="img" viewBox="0 0 440 440"></svg>'+
  '<div class="notelet">Голубой огонёк показывает, где робот сейчас. Золотые отмечают прежние остановки.</div>'+
  '<div class="math"></div><div class="row"><button type="button" class="back">Назад</button>'+
  '<button type="button" class="next">Вперёд на 24</button></div>',reset);
get('.next').onclick=()=>{
  const next = (path[path.length-1]-1+24)%54+1;
  if (repeat===null && path.includes(next)) repeat=path.length;
  path.push(next);
  draw();
};
get('.back').onclick=()=>{
  path.pop();
  if (repeat!==null && path.length<=repeat) repeat=null;
  draw();
};
