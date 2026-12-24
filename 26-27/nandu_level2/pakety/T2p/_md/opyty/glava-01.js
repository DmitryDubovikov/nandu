let count;
function draw(n) {
  const hitE = n % 5 === 0, hitF = n % 3 === 0;
  const dots = Array.from({length:n + 1}, (_,i) => {
    const x = 48 + 450*i/n;
    return `<path d="M${x} 59V177" stroke="#536478" stroke-dasharray="4 5"/>
      <path d="M${x} 49v20 M${x} 167v20" stroke="#cfdae6" stroke-width="2"/>`;
  }).join('');
  function point(x,y,label,hit) {
    return `<circle cx="${x}" cy="${y}" r="6" fill="${hit ? '#5fd38d' : '#f0a83c'}"/>
      <text x="${x}" y="${y === 59 ? 33 : 213}">${label}</text>`;
  }
  get('svg').innerHTML = `<g text-anchor="middle" font-size="20">
    <path d="M48 59H498 M48 177H498" stroke="#cfdae6" stroke-width="3"/>${dots}
    <text x="23" y="66">D</text><text x="523" y="66">C</text>
    <text x="23" y="184">A</text><text x="523" y="184">B</text>
    ${point(348,59,'F',hitF)}${point(408,177,'E',hitE)}
    </g>`;
  if (n === 1) say('Начни с пяти кирпичей. Какая точка окажется на делении?');
  else if (hitE && hitF && n === 15) say('Нашёл! В EB три кирпича, в FC пять. Из чисел 5, 10, 15 только последнее делится на 3.', true);
  else if (hitE && hitF) say('Обе точки попали на деления. А если взять кирпич вдвое длиннее?');
  else if (hitE) say('E попала на деление, а F между делениями. В CD должно быть три равные части.');
  else if (hitF) say('F попала на деление, а E между делениями. В AB должно быть пять равных частей.');
  else say('Пока обе точки между делениями. Сравни, где кончается пятая часть AB и треть CD, если считать справа.');
}
setup('<svg viewBox="0 0 546 234" role="img" aria-label="Отрезки AB и CD с общими делениями"></svg>', () => { if (count) count(1); });
count = slider('Число кирпичей',1,30,draw);
count(1);
