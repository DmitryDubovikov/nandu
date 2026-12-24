let change;
setup(`<svg viewBox="0 0 550 233" role="img" aria-label="Площадь грядки в квадратах по одному квадратному метру"></svg>
  <div class="math"></div>`,() => {
  if (!change) change = slider('Ширина, м',1,10,draw);
  change(3);
});

function draw(w) {
  const length = Math.floor(80/w);
  const rest = 80-length*w;
  const step = Math.min(495/Math.ceil(80/w),155/w,25);
  const x = (550-step*Math.ceil(80/w))/2, y = 112-step*w/2;
  const tiles = Array.from({length:80},(_,k) => {
    const col = Math.floor(k/w), row = k%w;
    return '<rect x="'+(x+step*col)+'" y="'+(y+step*row)+'" width="'+step+'" height="'+step+
      '" stroke="#101d29" stroke-width=".85" fill="'+(col===length?'#f5b451':'#5db99b')+'"/>';
  });
  get('svg').innerHTML = tiles.join('')+
    '<rect x="'+x+'" y="'+y+'" width="'+step*length+'" height="'+step*w+'" fill="none" stroke="#aaf8d5"/>'+
    '<g font-size="17" text-anchor="middle">'+
    '<text x="275" y="22">Полных столбцов по '+w+' кв. м — '+length+'</text>'+
    '<text x="275" y="218">'+(rest?'За прямоугольником осталось '+rest+' кв. м':'Все 80 кв. м внутри прямоугольника')+'</text></g>';
  const fence = 2*(length+w), left = 52-fence;
  get('.math').textContent = rest || length<=w
    ? w+' · '+length+(rest?' + '+rest:'')+' = 80'
    : 'На грядку 2 · ('+length+' + '+w+') = '+fence+' м';
  if (rest) say('Высота столбца в клетках равна '+w+', а осталось '+rest+'. Попробуй другую ширину.');
  else if (length<=w) say('Длина получилась меньше ширины. Поверни грядку, выбрав ширину '+length+' м.');
  else if (left<=0) say('Одной грядке нужно больше 52 м забора. Сделай её шире.');
  else if (left%4) say('Осталось '+left+' м забора. Если разделить на четыре стороны, получится '+String(left/4).replace('.',',')+' м. Нужны целые метры.');
  else say('Осталось '+left+' м забора. Квадрат со стороной '+left/4+' м подходит. Сравни с другими значениями ширины.',true);
}
