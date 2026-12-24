const crews = [13,9,2];
const people = crews.reduce((s,n) => s+n);
let tubes, winner, setTubes;
function draw() {
  const base = crews.map(n => Math.floor(n*tubes/people));
  const rem = crews.map(n => (n*tubes)%people);
  const used = base.reduce((s,n) => s+n);
  const left = tubes - used;
  const order = [0,1,2].sort((a,b) => rem[b]-rem[a] || Number(b===winner)-Number(a===winner) || a-b);
  const tie = left > 0 && rem[order[left-1]] === rem[order[left]];
  get('.lot').hidden = !tie;
  all('.lot button').forEach((b,i) => mark(b,winner===i));
  const extra = crews.map((_,i) => Number(order.indexOf(i)<left));
  const got = base.map((n,i) => n + extra[i]);
  get('.math').textContent = 'Осталось раздать ' + tubes + ' − ' + used + ' = ' + left;
  get('tbody').innerHTML = crews.map((n,i) =>
      '<tr><th scope="row">' + n + '</th><td>' + n + ' · ' + tubes + ' = ' + people + ' · ' + base[i] + ' + ' + rem[i] +
      '</td><td style="min-width:155px"><div style="background:linear-gradient(to right,' +
      (extra[i] ? '#704c20' : '#254164') + ' ' + rem[i]*100/people + '%,transparent 0);padding:0 5px">' +
      rem[i] + ' из ' + people + '</div></td><td>' + base[i] + '</td><td' +
      (extra[i] ? ' class="gold"' : '') + '>+' + extra[i] + '</td><td class="blue"><b>' + got[i] + '</b></td></tr>'
  ).join('');
  const notes = {
    6:'У маленького экипажа самый большой остаток. Вся добавка его!',
    7:'Теперь два остатка обогнали 14. Маленькому экипажу не досталось ни одной трубы.',
    8:'Первый экипаж набрал целую четвёртую трубу. У маленького экипажа снова самый большой остаток.',
    12:'Два остатка по 12, а раздать надо одну трубу. Проверь оба исхода жребия.',
    18:'Два остатка по 18. Труб для добавки хватило обоим экипажам, жребий не нужен.',
    24:'Все квоты целые. Каждому пирату досталась одна труба.'
  };
  say(notes[tubes] || 'Проверка. ' + got.join(' + ') + ' = ' + tubes +
    '. Сравни остатки в третьем столбце.', tubes === 8);
}
setup('<style>[data-lab="delezh-04"] th {color:#c2d2e8;font-size:15px}</style>' +
  '<div class="math"></div><div class="lot" hidden><div class="notelet">Кому выпала добавка?</div></div>' +
  '<div class="tw"><table style="margin:auto"><thead><tr><th>Пиратов</th><th>Деление с остатком</th><th>Остаток</th>' +
  '<th>Сразу</th><th>Добавка</th><th>Всего</th></tr></thead><tbody></tbody></table></div>' +
  '<div class="notelet">Длина полоски показывает дробную часть квоты. Золотым выделены добавки и те остатки, за которые их дали.</div>', () => {
    if (!setTubes) {
      get('.lot').append(buttons(['13 пиратам','9 пиратам'],'Исход жребия',i => {winner=i; draw();}));
      setTubes = slider('Число труб',1,24,n => {tubes=n; draw();});
    }
    winner=0;
    setTubes(6);
  });
