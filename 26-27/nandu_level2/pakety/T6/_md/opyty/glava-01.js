const names = ['Красный', 'Синий', 'Зелёный', 'Жёлтый', 'Фиолетовый'];
const paint = ['#f2686c', '#5ba8f5', '#5fd38d', '#f0bd48', '#b48cf2'];
const guesses = [3, 4, 6, 9, 12, 16, 25];
let third, seen;
function draw(pairs) {
  let svg = '<path d="M44 42 H162 V160 H44 Z" fill="none" stroke="#93a1b1" stroke-width="3"/>';
  [[44,42,0], [162,42], [162,160,third], [44,160]].forEach(([x,y,c],i) => {
    svg += `<circle cx="${x}" cy="${y}" r="22" fill="${paint[c] || '#142133'}" stroke="#cfdae6" stroke-width="2"/>
      <text x="${x}" y="${y+7}" text-anchor="middle" font-size="21" font-weight="700" style="fill:${paint[c] ? '#0d1117' : '#e8eef6'}">${i+1}</text>`;
  });
  svg += '<text x="346" y="22" font-size="16" text-anchor="middle">Пары для 2 и 4</text>';
  const step = 50;
  if (pairs) {
    pairs.forEach((a,i) => pairs.forEach((b,j) => {
      const x = 346 + (j-(pairs.length-1)/2)*step, y = 105 + (i-(pairs.length-1)/2)*40;
      svg += `<rect x="${x-22}" y="${y-16}" width="44" height="32" rx="6" fill="#1a2738"/>`;
      [a,b].forEach((c,k) => {
        svg += `<text x="${x+(k?10:-10)}" y="${y+6}" text-anchor="middle" font-size="17" font-weight="700" style="fill:${paint[c]}">${names[c][0]}</text>`;
      });
    }));
  } else {
    svg += '<text x="346" y="116" text-anchor="middle" font-size="38">?</text>';
  }
  get('svg').innerHTML = svg;
  all('.palette button').forEach((b,i) => {
    mark(b, i===third);
    b.style.color = paint[i];
  });
  all('.counts button').forEach(b => { b.disabled = third===null; mark(b,false); });
}
function select(i) {
  third = i;
  draw();
  say('Сколько пар можно получить? Учитывай, какому магниту достанется каждый цвет.');
}
function check(i, button) {
  const allowed = [1,2,3,4].filter(c => c !== third);
  const n = allowed.length;
  if (guesses[i] !== n*n) {
    draw();
    mark(button,true);
    say(guesses[i] === n ? 'Это число цветов для одного магнита. Сколько вариантов для второго при каждом первом?' :
      'Вычеркни цвета магнитов 1 и 3. У 2 и 4 одни и те же соседи, а друг с другом они не соединены.');
    return;
  }
  seen.add(n);
  draw(allowed);
  mark(button,true);
  const summary = seen.size === 2 ? 'При одном запрете вышло 16 пар, при двух — 9.' :
    third===0 ? 'Теперь выбери для магнита 3 другой цвет.' : 'Теперь сделай магнит 3 красным.';
  say(`Верно! ${n} · ${n} = ${n*n}. В строке один цвет магнита 2, в столбце один цвет магнита 4. ${summary}`, true);
}
function reset() {
  third = null;
  seen = new Set();
  draw();
  say('Выбери цвет магнита 3.');
}
setup('<svg viewBox="0 0 466 200" role="img" aria-label="Рамка и пары цветов"></svg>' +
  '<div class="palette"></div><div class="notelet">Сколько пар цветов у магнитов 2 и 4?</div><div class="counts"></div>', reset);
get('.palette').append(buttons(names,'Цвет магнита 3',select));
get('.counts').append(buttons(guesses,'Число пар цветов',check));
reset();
