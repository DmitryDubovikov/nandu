let change;
setup(`<svg viewBox="0 0 550 186" role="img" aria-label="Сколько рыбок было в каждом аквариуме сначала"></svg>
  <div class="notelet">Светлые кружки показывают рыбок, которых Томас потом пересадил из большого аквариума.</div>
  <div class="math"></div>`, () => {
  if (!change) change = slider('Вернуть из красного',1,9,draw);
  change(5);
});

function draw(red) {
  const blue = 10-red;
  const counts = [37,27-red,27-blue];
  const names = ['Большой','Красный','Синий'];
  const ink = ['#67d3ac','#ff928d','#67b8f8'];
  get('svg').innerHTML = counts.map((n,i) => {
    const y = 35+i*59;
    const dots = Array.from({length: i===0 ? 37 : 27},(_,k) => {
      const fill = k>=n ? 'none' : k>=27 ? '#fff2b0' : ink[i];
      return '<circle cx="'+(101+11*k)+'" cy="'+y+'" r="4.15" stroke="'+ink[i]+'" fill="'+fill+'"/>';
    }).join('');
    return '<text x="4" y="'+(y+5)+'" font-size="16">'+names[i]+'</text>'+
      '<rect x="93" y="'+(y-13)+'" width="'+(i?302:412)+'" height="26" rx="7" stroke="'+ink[i]+'" fill="none"/>'+
      dots+'<text x="525" text-anchor="middle" y="'+(y+6)+'" font-size="18">'+n+'</text>';
  }).join('');
  get('.math').textContent = 'Вернули '+red+' + '+blue+' = 10. Было '+counts.join(' + ')+' = 81';
  if (red===blue) say('В красном и синем поровну, по '+counts[1]+'. Верни из одного меньше, из другого больше.');
  else if (red>blue) say('В красном осталось меньше рыбок, чем в синем. Из какого аквариума ты вернул больше?');
  else if (counts[2]%2===0) say('В красном больше, но в синем рыбок чётное число. Все разбиваются на пары. Измени число на один.');
  else say('В красном больше, а в синем нечётное число рыбок. Попробуй сдвинуть ползунок на два деления.',true);
}
