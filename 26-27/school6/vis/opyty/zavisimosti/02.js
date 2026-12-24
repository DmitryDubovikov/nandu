// Идём вдоль одной верёвки от конца до конца, после каждого разреза меняем цвет.
let layers = 2;
const folds = buttons(['1 слой', '2 слоя', '3 слоя'], 'Как сложена верёвка', i => {
  layers = i + 1;
  draw(get('input').valueAsNumber);
});
function draw(n) {
  Array.from(folds.children).forEach((b,i) => mark(b, i === layers - 1));
  const colors = ['#f0a83c', '#5ba8f5', '#5fd38d', '#b48cf2', '#4fd1d9'];
  const step = 396 / (n + 1), top = 91 - 24 * (layers - 1);
  let s = '', k = 0;
  function rope(d) {
    s += `<path d="${d}" fill="none" stroke="${colors[k % colors.length]}" stroke-width="8"/>`;
  }
  for (let i = 0; i < layers; i++) {
    const dir = i % 2 ? 1 : -1, y = top + i * 48;
    const start = dir > 0 ? 52 : 448;
    for (let j = 0; j <= n; j++) {
      const left = start + dir * (j * step + (j ? 7 : 0));
      const right = start + dir * ((j + 1) * step - (j === n ? 0 : 7));
      rope(`M${left} ${y} H${right}`);
      s += `<text x="${(left + right) / 2}" y="${y - 12}" text-anchor="middle">${k + 1}</text>`;
      if (j < n) k++;
    }
    if (i + 1 < layers) rope(`M${start + 396 * dir} ${y} a24 24 0 0 ${dir > 0 ? 1 : 0} 0 48`);
  }
  for (let i = 1; i <= n; i++)
    s += `<path d="M${52 + i * step} ${top - 29} V${182 - top + 21}" stroke="#f2686c" stroke-width="2" stroke-dasharray="5 4"/>`;
  get('svg').innerHTML = s;
  get('svg').setAttribute('aria-label', `Слоёв ${layers}, разрезов ${n}, кусков ${k+1}`);
  get('.math').textContent = `Кусков  ${layers} · ${n} + 1 = ${k + 1}`;
  say(n ? `Каждый взмах добавляет по ${layers} ${layers === 1 ? 'куску' : 'куска'}. ` +
    (layers > 1 ? 'Одинаковые номера у сгиба принадлежат одному куску.' : 'Попробуй сложить верёвку.') :
    'Ножницы ещё не брались за дело. Как ни складывай, верёвка одна.');
}
let setCuts;
setup(`<div class="folds"></div><svg viewBox="0 0 500 170" role="img"></svg>
  <div class="math"></div>`, () => {
  get('.folds').replaceChildren(folds);
  layers = 2;
  if (!setCuts) setCuts = slider('Взмахов ножниц', 0, 5, draw);
  setCuts(2);
});
