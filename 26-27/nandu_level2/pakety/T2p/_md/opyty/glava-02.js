let move, choice;
function draw(x) {
  const X = 142 + 30*x, y = 39, base = 159;
  const outside = x < 0 || x > 6;
  const h = x === 0 ? 'K' : x === 6 ? 'L' : 'H';
  get('svg').innerHTML = `<g text-anchor="middle" font-size="19">
    <path d="M15 39H449 M15 159H449" stroke="#718296" stroke-dasharray="5 4"/>
    <polygon points="142,159 322,159 ${X},39" stroke="#5ba8f5" stroke-width="2.5" fill="#5ba8f5" fill-opacity=".22"/>
    <path d="M142 159H322" stroke="#5ba8f5" stroke-width="5"/>
    <path d="M${X} ${y}V${base} M${X} 148h${x<3?11:-11}v11" stroke="#f0a83c" stroke-width="2.5" fill="none"/>
    <circle cx="${X}" cy="39" r="5" fill="#f0a83c"/>
    <text x="${X}" y="25">M</text>
    <text x="142" y="185">K</text><text x="322" y="185">L</text>
    ${h==='H' ? `<text x="${X}" y="185">H</text>` : ''}
    <text x="232" y="216">KL = 6 см</text></g>`;
  if (choice === null) {
    say('Как изменится площадь, если сдвинуть M вправо за L?');
    get('.math').textContent = '';
  } else {
    get('.math').textContent = `M${h} = 4 см\nS = 6 · 4 : 2 = 12 см²`;
    if (outside) say((choice === 1 ? 'Верно! ' : 'Проверь свой прогноз. ') + 'Высота снаружи, но расстояние между параллельными прямыми прежнее. Подвигай M ещё.', choice === 1);
    else if (h !== 'H') say('Высота совпала со стороной треугольника. Длина высоты по-прежнему 4 см.', true);
    else say('Высота внутри, основание и высота прежние. Попробуй поставить M прямо над концом основания.', true);
  }
}
function reset() {
  choice = null;
  all('.choices button').forEach(b => mark(b,false));
  if (move) {
    move(2);
    get('input').parentElement.style.display = 'none';
  }
}
setup('<svg viewBox="0 0 464 225" role="img" aria-label="Вершина M движется параллельно основанию KL"></svg><div class="choices"></div><div class="math" style="white-space:pre-line"></div>', reset);
get('.choices').append(buttons(['Уменьшится','Не изменится','Увеличится'],'Прогноз площади', i => {
  choice = i;
  all('.choices button').forEach((b,j) => mark(b,j===i));
  get('input').parentElement.style.display = '';
  move(9);
}));
move = slider('Сдвиг от K, см',-3,9,draw);
reset();
