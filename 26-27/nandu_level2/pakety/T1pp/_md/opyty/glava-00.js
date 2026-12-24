// Шесть крышек несём в киоск, крышку от сока возвращаем в запас.
let stock, made, start;
function draw() {
  const caps = Array.from({length: 18}, (_, i) => {
    const next = i < 6;
    const x = 35 + i % 6 * 52, y = 26 + Math.floor(i / 6) * 48;
    if (i >= stock) return '<circle cx="' + x + '" cy="' + y +
      '" r="18" fill="none" stroke="#344355" stroke-dasharray="3 4"/>';
    const c = next ? '#f0a83c' : '#5ba8f5';
    return '<g transform="translate(' + x + ' ' + y + ')">' +
      '<circle r="18" fill="' + c + '" fill-opacity=".22" stroke="' + c + '" stroke-width="2"/>' +
      '<circle r="12" fill="none" stroke="' + c + '"/></g>';
  }).join('');
  get('.notelet').textContent = stock >= 6 ? 'Золотые крышки пойдут на ближайший обмен.' : 'Первый ряд пока не заполнен.';
  get('svg').innerHTML = caps;
  get('.math').textContent = 'Крышек ' + stock + ' · Бутылок ' + made;
}
function exchange() {
  if (stock < 6) {
    say('Сейчас есть ' + stock + ' из 6. До следующего обмена не хватает ' + (6 - stock) +
      '. Попробуй изменить начальный запас.');
    return;
  }
  const before = stock;
  stock -= 5;
  made++;
  draw();
  const result = before + ' − 6 + 1 = ' + stock + '. ';
  if (made === 1) say(result + 'Одну крышку вернули. Попробуешь ещё раз?');
  else say(result + 'За две бутылки ушло 10 крышек. Почему для начала понадобилось хотя бы 11?', true);
}
setup('<svg role="img" aria-label="Крышки рядами по шесть" viewBox="0 0 330 149" style="max-width:350px"></svg>' +
  '<div class="math"></div><div class="notelet"></div>' +
  '<div class="row"><button type="button" class="trade">Обменять 6 крышек</button></div>', () => {
  if (!start) start = slider('Крышек вначале', 5, 15, n => {
    stock = n;
    made = 0;
    draw();
    say('На сколько обменов хватит этих крышек? Проверь своё предположение.');
  });
  start(10);
  get('.trade').onclick = exchange;
});
