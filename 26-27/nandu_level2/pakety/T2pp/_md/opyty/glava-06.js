let across, up, distance = 4, h = 2;
setup(`<svg viewBox="0 -8 510 313" role="img" aria-label="Треугольники ABX и ABY с общим основанием и высотами из X и Y"></svg>
  <div class="math"></div>`, () => {
  if (!up) {
    across = slider('Шагов вправо от A', 3, 10, n => { distance = n; draw(); });
    up = slider('Высота из Y', 1, 6, n => { h = n; draw(); });
  }
  up(2);
  across(4);
});
function draw() {
  const x = 40 + 41*distance, y = 270 - 41*h;
  const blue = '#5ba8f5', gold = '#f0a83c';
  const extent = distance > 6 ? `<path d="M286 270H${x}" stroke-dasharray="3 4"/>` : '';
  get('svg').innerHTML = `
    <path d="M15 106H490" stroke="#8999aa" stroke-width="1.6" stroke-dasharray="6 5"/>
    <g fill-opacity=".23" stroke-width="2.5" stroke-linejoin="round">
      <polygon points="40,270 286,270 81,106" fill="${blue}" stroke="${blue}"/>
      <polygon points="40,270 286,270 ${x},${y}" fill="${gold}" stroke="${gold}"/>
    </g>
    <g fill="none" stroke="#e8eef6" stroke-width="1.8">
      <path d="M40 270H286"/>${extent}
      <path d="M81 106V270 M${x} ${y}V270" stroke-dasharray="6 4"/>
      <path d="M81 259h11v11 M${x} 259h-11v11"/>
    </g>
    <g font-size="17" text-anchor="middle">
      <text x="40" y="294">A</text><text x="286" y="294">B</text>
      <text x="81" y="98" style="fill:${blue}">X</text>
      <text x="${x}" y="${y-7}" style="fill:${gold}">Y</text>
      <text x="163" y="294">6</text>
    </g>`;
  get('.math').innerHTML = `<span style="color:${blue}">S(ABX) = 6 · 4 : 2 = 12</span><br>
    <span style="color:${gold}">S(ABY) = 6 · ${h} : 2 = ${3*h}</span>`;
  if (h !== 4) {
    say(`Y ${h < 4 ? 'ближе к прямой AB, чем X. Площадь ABY меньше.' :
        'дальше от прямой AB, чем X. Площадь ABY больше.'} Попробуй изменить высоту.`);
  } else if (distance <= 6) {
    say('Площади равны. Теперь сдвинь Y вправо, чтобы высота попала на продолжение AB.');
  } else {
    say('Получилось! Высота вышла за край основания, её длина осталась равна 4. Пока Y движется по параллельной прямой, площадь не меняется.', true);
  }
}
