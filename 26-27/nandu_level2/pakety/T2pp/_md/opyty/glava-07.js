let change;
setup(`<svg viewBox="0 0 530 218" role="img" aria-label="Одинаковые полоски с делениями и метками на трети и четверти длины"></svg>`, () => {
  if (!change) change = slider('Кирпичей в полоске', 1, 24, draw);
  change(5);
});
function draw(n) {
  function strip(y, d, color) {
    const end = 25 + 480 / d;
    const marks = Array.from({length:n+1}, (_, i) => `M${25+480*i/n} ${y}v38`).join('');
    const hit = n % d === 0, ink = hit ? '#5fd38d' : '#f0a83c';
    return `<g>
      <rect x="25" y="${y}" width="480" height="38" fill="${color}" fill-opacity=".12" stroke="#a2b5cb"/>
      <rect x="25" y="${y}" width="${480/d}" height="38" fill="${color}" fill-opacity=".4"/>
      <path d="${marks}" stroke="#cbd4de" stroke-width="1.8"/>
      <path d="M${end} ${y-9}v57" stroke="${ink}" stroke-width="3" stroke-dasharray="${hit?'none':'5 4'}"/>
      <text x="${end}" y="${y-16}" text-anchor="middle" font-size="18">1/${d}</text>
      <text x="25" y="${y+63}" font-size="16" style="fill:${ink}">${hit ?
         'На делении. До метки ' + (n/d) + 'x.' : 'Метка внутри кирпича'}</text>
    </g>`;
  }
  get('svg').innerHTML = strip(39,3,'#5ba8f5') + strip(146,4,'#c58af9');
  if (n === 12) {
    say('Обе метки на делениях! 12 — первое положительное число, которое делится и на 3, и на 4. Что получится при удвоении числа кирпичей?', true);
  } else if (n === 24) {
    say('Обе метки совпали с делениями. Но можно взять кирпич вдвое длиннее и всё ещё попасть на обе метки.');
  } else if (n % 3 === 0 || n % 4 === 0) {
    say(n % 3 === 0 ? 'Треть уложилась в целое число кирпичей. Осталось попасть в четверть.' :
      'Четверть уложилась в целое число кирпичей. Осталось попасть в треть.');
  } else {
    say('Обе метки внутри кирпичей. Попробуй сначала попасть в одну из них.');
  }
}
