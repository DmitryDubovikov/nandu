let school, adult;
setup(`<div class="control"></div>
  <svg viewBox="0 0 540 151" role="img" aria-label="Двадцать билетов с доплатами к цене детского билета"></svg>
  <div class="notelet">На каждом билете указана доплата сверх 3 песо.</div>
  <div class="math"></div>`, () => {
  school = adult = 0;
  if (!get('.control button')) {
    for (const [i,label] of ['Школьных','Взрослых'].entries()) {
      const row = buttons(['−','+'],label,j => {
        const d = j===1 ? 1 : -1;
        if (i===0) school += d;
        else adult += d;
        draw();
      });
      const count = document.createElement('b');
      count.style.minWidth = '140px';
      row.prepend(count);
      Array.from(row.querySelectorAll('button')).forEach((b,k) => {
        b.setAttribute('aria-label',label+' билетов, '+(k ? 'добавить' : 'убрать')+' один');
      });
      get('.control').append(row);
    }
  }
  draw();
});

function draw() {
  const child = 20-school-adult;
  const total = 60+school+3*adult;
  all('.control .row').forEach((row,i) => {
    const n = i ? adult : school;
    row.querySelector('b').textContent = (i ? 'Взрослых ' : 'Школьных ')+n;
    row.querySelector('button').disabled = n===0;
    row.lastChild.disabled = child===0;
  });
  get('svg').innerHTML = '<text x="270" y="20" font-size="17" text-anchor="middle">Детских '+child+' · школьных '+school+' · взрослых '+adult+'</text>'+
    Array.from({length:20},(_,k) => {
      const fill = k<child ? '#85a4c5' : k<child+school ? '#61c5ff' : '#ffc464';
      const extra = k<child ? '0' : k<child+school ? '+1' : '+3';
      const x = 3+54*(k%10), y = k<10 ? 31 : 92;
      return '<g transform="translate('+x+' '+y+')">'+
        '<rect width="48" height="52" rx="6" fill="'+fill+'" fill-opacity=".16" stroke="'+fill+'"/>'+
        '<path d="M0 38H48" stroke="'+fill+'" stroke-dasharray="4 3"/>'+
        '<text x="24" y="25" text-anchor="middle" font-size="18">'+extra+'</text></g>';
    }).join('');
  get('.math').textContent = '60 + '+school+' · 1 + '+adult+' · 3 = '+total+' песо';
  if (total===90 && child===0) say('Выручка верна, но нет детских билетов. Попробуй заменить три школьных одним взрослым и двумя детскими.');
  else if (total===90 && school===0) say('Выручка верна, но нет школьных билетов. Можно ли разменять одну доплату в 3 песо?');
  else if (total===90) say('Подходит! Попробуй заменить три доплаты по 1 песо одной по 3 или наоборот. Удалось сохранить все три вида билетов?',true);
  else if (total>90) say('Лишних песо '+(total-90)+'. Верни часть билетов в детские.');
  else if (child===0) say('Детских билетов не осталось. Уменьши число школьных, потом увеличь число взрослых.');
  else say('До 90 песо не хватает '+(90-total)+'. Сколько добавит замена детского билета взрослым?');
}
