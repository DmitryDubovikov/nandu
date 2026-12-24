function choose(n) {
  all('.row button').forEach((b,k)=>mark(b,n===k+1));
  const seats = 3*n, chairs = 77-seats;
  function groups(y,count,label,tint) {
    const full = count-count%4;
    const dots = Array.from({length:count},(_,i) => {
      const x = 18+27*Math.floor(i/4)+9*(i%2);
      const cy = y+(Math.floor(i/2)%2)*10;
      return '<circle cx="'+x+'" cy="'+cy+'" r="3.8" fill="'+(i<full?tint:'#ffbd62')+'"/>';
    }).join('');
    return '<text font-size="16" x="13" y="'+(y-18)+'">'+label+' · '+count+' = 4 · '+(full/4)+' + '+count%4+'</text>'+dots;
  }
  get('svg').setAttribute('viewBox',n?'0 0 550 201':'0 0 550 67');
  get('svg').innerHTML = groups(39,77,'Все места','#98b6d4')+
    (n ? groups(107,seats,'На диванах','#7cbaff')+groups(175,chairs,'В рядах','#63d19f') : '');
  get('.math').textContent = n ? '77 − 3 · '+n+' = '+chairs : 'Жёлтым отмечены места вне полных четвёрок';
  if (!n) say('Выбери число диванов. Сравни остатки для всего зала и для диванов.');
  else if (chairs%4) say('Кресла не разбились на четвёрки. Сравни остатки у чисел '+seats+' и 77.');
  else say('У '+seats+' и 77 одинаковый остаток! В рядах ровно '+chairs/4+' полных четвёрок. Теперь надо проверить, как собрать их в ряды по две и по три четвёрки.',true);
}
setup(`<svg viewBox="0 0 550 201" role="img" aria-label="Все места, места на диванах и в рядах, собранные в четвёрки"></svg>
  <div class="math"></div>`,() => choose(0));
lab.prepend(buttons([1,2,3,4,5,6,7,8],'Число диванов',i=>choose(i+1)));
choose(0);
