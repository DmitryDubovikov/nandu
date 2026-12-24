const fox = [1, 1, 1, 3, 3, 3];
const badger = fox.map(() => 2);
const total = a => a.reduce((s, x) => s + x, 0);
let cut, side, setCut;
function draw() {
  const piece = v => [total(v.slice(0, cut)), total(v.slice(cut))];
  const f = piece(fox), b = piece(badger);
  const x = 100 + 72 * cut;
  get('svg').innerHTML = [fox, badger].map((v, k) => {
    const y = 34 + 56 * k;
    return '<text x="90" y="' + (y+5) + '" text-anchor="end">' + ['Лиса','Барсук'][k] + '</text>' +
      v.map((points, i) => {
        const center = 136 + 72 * i;
        const mine = (i < cut ? 0 : 1) === (k ? side : 1 - side);
        const color = mine ? '#5fd38d' : '#71819b';
        return '<rect x="' + (center-33) + '" y="' + (y-20) + '" width="66" height="40" fill="' +
          color + '" fill-opacity="' + (mine ? .28 : .09) + '" stroke="' + color + '" rx="3"/>' +
          '<text x="' + center + '" y="' + (y+6) + '">' + points + '</text>';
      }).join('');
  }).join('') + '<path d="M' + x + ' 5 V119" stroke="#ffba55" stroke-width="3" stroke-dasharray="6 4"/>';
  all('.choose button').forEach((el, i) => mark(el, side === i));
  get('.math').textContent = 'У Лисы ' + f[1-side] + ' из 12. У Барсука ' + b[side] + ' из 12.';
  const lower = Math.min(...f);
  const choice = b[0] === b[1] ? 'Барсуку годится любая часть.' :
    b[side] < 6 ? 'Барсук мог взять больше. Но Лиса проверяет любой его выбор.' :
      'Барсук выбрал часть подороже для себя.';
  say(choice + (lower === 6 ? ' Лисе в любом случае остаётся половина.' :
    ' В худшем случае у Лисы останется ' + lower + ' из 12.'), lower === 6);
}
setup('<svg role="img" aria-label="Очки за ломтики по оценкам обоих участников" viewBox="0 0 554 126" text-anchor="middle" font-size="18"></svg>' +
  '<div class="notelet">Зелёным отмечены ломтики, которые достались каждому.</div>' +
  '<div class="choose"></div><div class="math"></div>', () => {
    if (!setCut) {
      get('.choose').append(buttons(['Барсук берёт левую', 'Барсук берёт правую'], 'Выбор Барсука',
        i => { side = i; draw(); }));
      setCut = slider('Разрез после ломтика', 1, 5, n => { cut = n; draw(); });
    }
    side = 0;
    setCut(3);
  });
