let depth;
const found = new Set();
function draw(h) {
  const w=12/h, x=230-16*w, y=36+32*h;
  const fits = w<8 && h<4;
  const color=fits ? '#5fd38d' : '#f2686c';
  if(fits) found.add(h);
  get('svg').innerHTML=`<g text-anchor="middle" font-size="19">
    <rect x="102" y="36" width="256" height="128" fill="#5ba8f5" fill-opacity=".18" stroke="#5ba8f5" stroke-width="3"/>
    <path d="M${x} 36V${y}H${460-x}V36Z" stroke="${color}" stroke-width="3" fill="${color}" fill-opacity=".2"/>
    <text x="230" y="23">Ширина выреза ${w} см</text>
    <text x="230" y="${36+16*h+6}">12 см²</text>
    <text x="230" y="193">8 см</text><text x="69" y="124">4 см</text></g>`;
  get('.math').textContent=`12 : ${h} = ${w} см`;
  get('.found').textContent='Подходящие глубины, см — '+([...found].sort().join(', ')||'пока нет');
  if(w>=8) say('Вырез шире прямоугольника. Что станет с шириной, если увеличить глубину?');
  else if(h>=4) say('Ширины хватает, но вырез дошёл до нижнего края. Уменьши глубину.');
  else if(found.size===2) say('Оба варианта найдены! У вырезов 6 × 2 и 4 × 3 одна площадь, а к периметру они добавят по две глубины, то есть 4 и 6 см.',true);
  else say('Вырез поместился. Сохрани площадь и подбери ещё одну глубину.',true);
}
setup('<svg viewBox="0 0 460 210" role="img" aria-label="Вырез меняет ширину при изменении глубины"></svg><div class="math"></div><div class="notelet found"></div>',()=>{found.clear();if(depth)depth(1);});
depth=slider('Глубина, см',1,4,draw);
depth(1);
