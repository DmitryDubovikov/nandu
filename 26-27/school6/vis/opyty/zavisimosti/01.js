// Слева три разрешённых входа, справа два возможных выхода.
const inputs = [1, 2, 3], outputs = [4, 5];
const links = inputs.map(() => new Set());
const controls = inputs.map((x, i) => {
  const row = buttons(outputs.map(y => x + ' → ' + y), 'Стрелки из ' + x, j => {
    if (links[i].has(j)) links[i].delete(j);
    else links[i].add(j);
    draw();
  });
  return row;
});

function draw() {
  const node = (x, y, n, c) =>
    `<circle cx="${x}" cy="${y}" r="19" fill="#152030" stroke="${c}" stroke-width="2"/>
     <text x="${x}" y="${y + 6}" text-anchor="middle" font-size="19">${n}</text>`;
  let s = '<g text-anchor="middle"><text x="58" y="20">Входы</text><text x="290" y="20">Выходы</text></g>';
  inputs.forEach((n, i) => {
    const y = 55 + i * 53;
    const color = links[i].size > 1 ? '#f2686c' : '#5ba8f5';
    s += node(58, y, n, color);
    outputs.forEach((v, j) => {
      mark(controls[i].children[j], links[i].has(j));
      if (!links[i].has(j)) return;
      // Разводим наконечники у одного выхода, чтобы было видно все три стрелки.
      const dy = 80 + j * 56 - y + 12 * (i - 1);
      const dx = i === 1 ? 208 : 211;
      const angle = Math.atan2(dy, dx) * 180 / Math.PI;
      const len = Math.hypot(dx, dy);
      s += `<g transform="translate(58 ${y}) rotate(${angle})">
        <path d="M23 0 H${len - 10}" stroke="${color}" stroke-width="2.5"/>
        <path d="M${len} 0 l-12 -4.5 v9Z" fill="${color}"/></g>`;
    });
  });
  outputs.forEach((v, j) => {s += node(290, 80 + j * 56, v, '#f0a83c');});
  get('svg').innerHTML = s;
  const twice = links.findIndex(set => set.size > 1);
  const missing = links.findIndex(set => !set.size);
  if (twice >= 0) say('У входа ' + inputs[twice] + ' два разных выхода. Убери одну из этих стрелок.');
  else if (missing >= 0) say('У входа ' + inputs[missing] + ' пока нет выхода. Дострой функцию.');
  else if (links.every(set => set.has([...links[0]][0])))
    say('Да, это функция. Все три стрелки пришли к одному выходу. Второй можно оставить свободным.', true);
  else say('Получилась функция. Из каждого входа выходит ровно одна стрелка. Попробуй направить все к одному выходу.', true);
}

setup(`<div class="row" style="gap:24px">
  <svg style="max-width:360px;margin:0" viewBox="0 0 350 190" role="img" aria-label="Стрелки от входов к выходам"></svg>
  <div class="links"></div></div>
  <div class="notelet">Нажми на кнопку, чтобы провести стрелку. Нажми ещё раз, чтобы её убрать.</div>`, () => {
  get('.links').replaceChildren(...controls);
  links.forEach(set => set.clear());
  draw();
});
