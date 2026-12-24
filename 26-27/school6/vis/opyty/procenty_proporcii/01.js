// Делители выбраны так, чтобы все проценты записывались точно.
const prices = [160, 200, 250, 400];
let a, b;
const groups = ['Было, руб.', 'Стало, руб.'].map((name, j) =>
  buttons(prices, name, i => {
    if (j === 0) a = prices[i]; else b = prices[i];
    draw();
  }));
function draw() {
  [a,b].forEach((value, j) =>
    Array.from(groups[j].querySelectorAll('button')).forEach((btn, i) => mark(btn, prices[i] === value)));
  const delta = Math.abs(a - b);
  const p = (100 * delta / a).toString().replace('.', ',');
  get('svg').innerHTML = [a,b].map((v, j) => {
    const y = 15 + j * 55, w = Math.min(a,b);
    return `<text x="80" y="${y+21}" text-anchor="end">${j ? 'Стало' : 'Было'}</text>
      <rect x="94" y="${y}" width="${w}" height="30" fill="#244a75"/>
      <rect x="${94+w}" y="${y}" width="${v-w}" height="30" fill="#da9933"/>
      <rect x="94" y="${y}" width="${v}" height="30" stroke="${j ? '#9eb0c5' : '#68dcb4'}" stroke-width="2" fill="none"/>
      <text x="104" y="${y+21}">${v} руб.${j ? '' : '  (100%)'}</text>`;
  }).join('');
  get('.math').textContent = `${delta} : ${a} = ${p}%`;
  say(a === b ? 'Обе цены одинаковы. Только тогда в обе стороны получается 0%.' :
    `Цена ${b > a ? 'выросла' : 'снизилась'} на ${p}%. Разница ${delta} руб. выделена золотым. При обмене ценами изменится делитель.`, a === b);
}
setup(`<div class="controls"></div><svg viewBox="0 0 520 115" role="img" aria-label="Сравнение цен. Первая цена принята за сто процентов"></svg>
  <div class="math"></div><div class="row"><button type="button" class="swap">Поменять цены местами</button></div>`, () => {
  a = 200; b = 250; draw();
});
groups.forEach((row,i) => {
  const name = document.createElement('b');
  name.textContent = row.getAttribute('aria-label');
  row.prepend(name);
  get('.controls').append(row);
});
get('.swap').onclick = () => { [a,b] = [b,a]; draw(); };
