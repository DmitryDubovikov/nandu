let base, height, left = 4, h = 4;
setup(`<svg viewBox="0 -10 520 332" role="img" aria-label="Два треугольника с общей вершиной V и основаниями AM и MB"></svg>
  <div class="math"></div>`, () => {
  if (!base) {
    height = slider('Высота', 2, 6, n => { h = n; draw(); });
    base = slider('AM', 1, 9, n => { left = n; draw(); });
  }
  base(4);
  height(4);
});
function draw() {
  const m = 40 + 44 * left, y = 286 - 44 * h, right = 10 - left;
  const ticks = Array.from({length:11}, (_, i) => `M${40 + i*44} 281v10`).join('');
  const blue = '#5ba8f5', green = '#5fd38d';
  get('svg').innerHTML = `
    <g stroke-width="2.5" fill-opacity=".34" stroke-linejoin="round">
      <polygon points="40,286 ${m},286 282,${y}" fill="${blue}" stroke="${blue}"/>
      <polygon points="${m},286 480,286 282,${y}" fill="${green}" stroke="${green}"/>
    </g>
    <g stroke="#e8eef6" fill="none" stroke-width="1.7">
      <path d="${ticks}"/>
      <path d="M282 ${y}V286" stroke-dasharray="6 4"/>
      <path d="M282 275h11v11"/>
    </g>
    <circle cx="${m}" cy="286" r="5" fill="#f0a83c"/>
    <g font-size="17" text-anchor="middle">
      <text x="40" y="311">A</text><text x="${m}" y="311">M</text>
      <text x="480" y="311">B</text><text x="282" y="${y-7}">V</text>
      <text x="${left <= 5 ? 312 : 252}" y="${286-18*h}">h = ${h}</text>
    </g>`;
  const num = n => String(n).replace('.', ',');
  const a = num(left*h/2), b = num(right*h/2);
  get('.math').innerHTML = `<span style="color:${blue}">S(AMV) = ${left} · ${h} : 2 = ${a}</span><br>
    <span style="color:${green}">S(MBV) = ${right} · ${h} : 2 = ${b}</span>`;
  if (left === 8) {
    say(`${a} : ${b} = 4 : 1. ${h === 4 ? 'Подними V и сравни ещё раз.' :
        'Высота меняется сразу у обоих треугольников. Отношение площадей по-прежнему равно AM : MB.'}`, true);
  } else if (left === 5) {
    say('M посередине. Площади равны. Как удлинить синее основание?');
  } else {
    say(`AM : MB = ${left} : ${right}. ${left < 5 ? 'Пока зелёный треугольник больше синего.' :
        left < 8 ? 'Синий уже больше, но ещё не вчетверо.' :
        'Теперь синий больше зелёного в девять раз. Сдвинь M немного влево.'}`);
  }
}
