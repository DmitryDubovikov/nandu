const rates = [0, 10, 20, 30];
const fmt = n => n.toLocaleString('ru-RU');
let rate, year;
const options = buttons(rates.map(v => v + '%'), 'Годовая ставка для обоих вкладов', i => {
  rate = rates[i]; draw();
});
function draw() {
  Array.from(options.children).forEach((b,i) => mark(b, rates[i] === rate));
  let simple = 10000, compound = 10000;
  const fixed = 10000 * rate / 100;
  let add = 0;
  for (let i = 0; i < year; i++) {
    add = compound * rate / 100;
    simple += fixed; compound += add;
  }
  get('.year').textContent = `Прошло лет — ${year}`;
  get('.prev').disabled = !year;
  get('.next').disabled = year === 4;
  get('svg').innerHTML = [simple, compound].map((v,i) => {
    const y = 28 + i*79;
    const gain = year ? (i ? add : fixed) : 0;
    const w = n => n / 60;
    return `<text x="12" y="${y-8}">${i ? 'Сложный' : 'Простой'} рост · ${fmt(v)} руб.</text>
      <rect x="12" y="${y}" width="${w(v-gain)}" height="25" fill="${i ? '#9561bf' : '#26828e'}"/>
      <rect x="${12+w(v-gain)}" y="${y}" width="${w(gain)}" height="25" fill="#f0a83c"/>
      <text x="12" y="${y+44}" font-size="15">${year ? `${rate}% от ${fmt(i ? v-gain : 10000)} руб. = ${fmt(gain)} руб.` : 'Начальная сумма'}</text>`;
  }).join('');
  say(!year ? 'Нажми «Ещё год». Какой будет первая прибавка на каждом счёте?' :
    !rate ? 'При нулевой ставке оба вклада остаются прежними.' :
    year === 1 ? 'Обе прибавки одинаковы. Какую сумму возьмут за 100% в следующий раз?' :
    `На втором счёте больше на ${fmt(compound - simple)} руб. За последний год к нему прибавилось на ${fmt(add-fixed)} руб. больше.`, year > 1 && rate > 0);
}
setup(`<div class="notelet">Одинаковая годовая ставка</div><div class="rates"></div>
  <div class="row"><button class="prev" type="button">Год назад</button><b class="year"></b><button class="next" type="button">Ещё год</button></div>
  <svg viewBox="0 0 500 156" role="img" aria-label="Суммы на счетах. Золотым выделена прибавка за последний год"></svg>
  <div class="notelet">Золотой отрезок — прибавка за последний год</div>`, () => {
  rate = 10; year = 0; draw();
});
get('.rates').append(options);
get('.next').onclick = () => { year++; draw(); };
get('.prev').onclick = () => { year--; draw(); };
