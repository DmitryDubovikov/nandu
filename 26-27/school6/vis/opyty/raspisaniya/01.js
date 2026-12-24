const x = t => 103 + t * 10;
function draw(rest) {
  const pancakes = 5 + rest + 12, apples = 8 + 14, both = Math.max(pancakes, apples);
  let chart = '';
  for (let t = 0; t <= 40; t += 5) {
    chart += `<path d="M${x(t)} 5v115" stroke="#34465a"/>
      <text x="${x(t)}" y="141" text-anchor="middle" fill="#afc0d4">${t}</text>`;
  }
  [['блины', 0, pancakes, '#ffc367'], ['яблоки', 0, apples, '#bd9cf7'],
    ['завернуть', both, both + 4, '#5fd38d']].forEach(([label, a, b, color], i) => {
    const y = 10 + 38 * i;
    chart += `<text x="91" y="${y+19}" text-anchor="end">${label}</text>
      <rect x="${x(a)}" y="${y}" width="${x(b)-x(a)}" height="27" rx="4" fill="${color}" fill-opacity=".26" stroke="${color}"/>
      <text x="${x(b)-8}" y="${y+19}" text-anchor="end" fill="${color}">${b}</text>`;
  });
  chart += `<path d="M${x(both)} 5v110" stroke="#5fd38d" stroke-dasharray="4 3" stroke-width="2"/>`;
  get('svg').innerHTML = chart;
  get('.math').textContent = `Блины: 5 + ${rest} + 12 = ${pancakes} мин. Яблоки: 8 + 14 = 22 мин.`;
  const gap = Math.abs(apples - pancakes);
  const wait = gap === 0 ? 'Два критических пути! Сокращать отдых дальше бесполезно.' :
    (pancakes < apples ? 'Блины ждут яблок' : 'Яблоки ждут блинов') + ' ещё ' + gap + ' мин.';
  say(`${wait} Завтрак через ${both} + 4 = ${both+4} мин.`, !gap);
}
let setRest;
setup('<div class="math"></div><svg viewBox="0 0 555 150" font-size="16" role="img" aria-label="Когда готовы блины, яблоки и завтрак"></svg>' +
  '<div class="notelet">Минуты от начала готовки. Пунктир показывает, когда можно заворачивать начинку.</div>', () => {
  if (!setRest) setRest = slider('Отдых, мин', 0, 20, draw);
  setRest(15);
});
