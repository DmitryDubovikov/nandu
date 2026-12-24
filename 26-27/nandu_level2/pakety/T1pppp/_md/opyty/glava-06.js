const colors = ['#5ba8f5', '#f0a83c', '#5fd38d', '#93a1b1'];
const labels = ['Только кофе', 'Оба', 'Только чай', 'Ни одного'];
function draw(x) {
  const counts = [x - 7, 7, 3 * x - 7, 3];
  const total = counts.reduce((s, n) => s + n, 0);
  const start = 118, unit = 6;
  let left = start;
  const parts = counts.map((n, i) => {
    const rect = '<rect x="' + left + '" width="' + n * unit +
      '" height="23" fill="' + colors[i] + '"/>';
    left += unit * n;
    return rect;
  });
  const rows = [
    ['Кофе · ' + x, parts[0] + parts[1]],
    ['Чай · ' + (3 * x), parts[1] + parts[2]],
    ['Людей · ' + total, parts.join('')]
  ];
  const svg = get('svg');
  svg.setAttribute('aria-label', 'Кофе заказали ' + x + ', чай заказали ' + 3*x +
    ', с учётом пересечения и тех, кто ничего не заказал, на пароме ' + total + ' чел.');
  svg.innerHTML = rows.map(([label, bars], i) =>
    '<g transform="translate(0 ' + (10 + i * 36) + ')"><text y="18">' +
    label + '</text>' + bars + '</g>').join('') +
    '<path d="M478 4V113" stroke="white" stroke-width="2" stroke-dasharray="4 4"/>' +
    '<text x="478" y="131" text-anchor="middle">нужно 60</text>';
  get('.parts').innerHTML = labels.map((name, i) =>
    '<span style="color:' + colors[i] + '">' + name + ' · ' + counts[i] + '</span>').join('');
  get('.math').textContent = counts.join(' + ') + ' = ' + total;
  say(total === 60 ? 'Сошлось! Семеро пассажиров с двумя напитками вошли в оба списка. На нижней полосе они учтены один раз.' :
    (total < 60 ? 'До 60 не хватает ещё ' + (60 - total) : 'Лишних пассажиров: ' + (total - 60)) +
    '. Что изменится на нижней полосе, если изменить число заказавших кофе на 1?', total === 60);
}
let setCoffee;
function reset() {
  if (setCoffee) setCoffee(10);
}
setup('<svg viewBox="0 0 590 137" role="img" font-size="17"></svg>' +
  '<div class="row parts" style="column-gap:18px"></div><div class="math"></div>', reset);
setCoffee = slider('Заказали кофе', 7, 20, draw);
reset();
