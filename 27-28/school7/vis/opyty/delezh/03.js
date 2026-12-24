const fmt = n => String(n).replace('.', ',');
let bid, byLot, setBid;
function draw() {
  const bWins = bid > 60 || (bid === 60 && byLot === 1);
  const put = Math.max(60,bid)/2, take = Math.min(60,bid)/2;
  const extra = (put - take)/2, payment = put - extra;
  const value = bWins ? 100 - payment : payment;
  get('.lot').hidden = bid !== 60;
  all('.lot button').forEach((b,i) => mark(b, i === byLot));
  const lines = [
    ['Доли по бумажкам', 'У Ани 30, у Бори ' + fmt(bid / 2)],
    ['В кассе', fmt(put) + ' − ' + fmt(take) + ' = ' + fmt(put - take) + (extra ? '. Каждому ещё по ' + fmt(extra) : '. Всё роздано.')],
    ['Телескоп получает ' + (bWins ? 'Боря' : 'Аня'), (bWins ? 'Боря платит Ане ' : 'Аня платит Боре ') +
      fmt(put) + ' − ' + fmt(extra) + ' = ' + fmt(payment)],
    ['Итог Бори по бумажке', (bWins ? bid + ' − ' + fmt(payment) + ' = ' : '') + fmt(bid/2 + extra)],
    ['Итог Бори по настоящей цене', (bWins ? '100 − ' + fmt(payment) + ' = ' : '') + fmt(value)]
  ];
  get('tbody').innerHTML = lines.map(([label, result], i) =>
    '<tr><th scope="row">' + label + '</th><td' + (i === 4 ? ' class="blue"' : '') + '>' + result + '</td></tr>').join('');
  say(bid === 100 ? 'Честная ставка. Боря получил на 10 больше своей доли в 50 монет.' :
    (bid === 60 ? 'Ставки совпали. Проверь и другой исход жребия. ' : '') +
    (value === 60 ? 'Получилось столько же, сколько при честной ставке.' :
      value > 60 ? 'Удача! Боря выиграл ещё ' + fmt(value - 60) + ' сверх честных 60.' :
        'Боря получил на ' + fmt(60-value) + ' меньше, чем при честной ставке.' +
        (value < 50 ? ' Не хватило даже до половины.' : '')), value > 60);
}
setup('<style>[data-lab="delezh-03"] th {color:#c2d2e8;font-size:15px}</style>' +
  '<div class="lot" hidden><div class="notelet">Проверим, кому выпал телескоп.</div></div>' +
  '<div class="tw"><table style="margin:auto"><tbody></tbody></table></div>' +
  '<div class="notelet">Аня пишет 60. Настоящая цена телескопа для Бори всегда 100.</div>', () => {
    if (!setBid) {
      get('.lot').append(buttons(['Жребий в пользу Ани','Жребий в пользу Бори'], 'Исход жребия', i => {byLot = i;draw();}));
      setBid = slider('Ставка Бори', 0, 140, n => {bid=n;draw();});
    }
    byLot = 0;
    setBid(100);
  });
