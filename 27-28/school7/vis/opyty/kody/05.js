// Биты сообщения стоят на местах 1–4. Храним исходное слово, чтобы проверить работу получателя.
const sent = '1011001';
const sets = ['ABC', 'AB', 'AC', 'BC', 'A', 'B', 'C'];
const groups = ['A', 'B', 'C'];
const positions = [[150,126],[150,74],[102,154],[198,154],[63,82],[237,82],[150,222]];
const centers = [[105,100],[195,100],[150,178]];
const colors = ['var(--gold)', 'var(--blue)', '#b48cf2'];
const invert = s => s === '0' ? '1' : '0';
let word;
function render(reveal) {
  const errors = word.filter((v, i) => v !== sent[i]).length;
  all('.places button').forEach((b, i) => {
    const changed = word[i] !== sent[i];
    b.disabled = !changed && errors === 2;
    mark(b, changed);
    b.classList.toggle('gold', changed);
    b.querySelector('span').textContent = word[i];
    b.setAttribute('aria-label', 'Место ' + (i + 1) + ', знак ' + word[i]);
  });
  const bad = groups.filter(c => {
    const count = word.filter((v, i) => sets[i].includes(c) && v === '1').length;
    const broken = count % 2;
    const color = reveal && broken ? 'var(--red)' : colors[groups.indexOf(c)];
    const shape = get('[data-circle="' + c + '"]');
    shape.setAttribute('stroke', color);
    shape.setAttribute('stroke-width', reveal && broken ? '4' : '2');
    const label = get('[data-label="' + c + '"]');
    label.textContent = c + '   ·   ' + (reveal ? 'единиц ' + count + (broken ? '  ×' : '  ✓') : 'единиц ?');
    label.setAttribute('fill', color);
    return broken;
  }).join('');
  const place = sets.indexOf(bad);
  all('.sign').forEach((t, i) => {
    t.textContent = word[i];
    t.setAttribute('fill', word[i] === sent[i] ? 'var(--ink)' : 'var(--gold)');
  });
  get('.check').disabled = reveal || !errors;
  const marker = get('.where');
  marker.setAttribute('visibility', reveal && place >= 0 ? 'visible' : 'hidden');
  get('.read').textContent = '';
  if (!errors) {
    say('Послали 1011001. Места пронумерованы слева направо. Нажми на знак, чтобы перевернуть его.');
    return;
  }
  if (!reveal) {
    say(errors === 1 ? 'Какой набор кругов отметит эту ошибку?' :
      'Теперь ошибок две. На какое место укажут проверки? Чтобы вернуть знак, нажми на него ещё раз.');
    return;
  }
  marker.setAttribute('cx', positions[place][0]);
  marker.setAttribute('cy', positions[place][1]);
  const fixed = word.slice();
  fixed[place] = invert(fixed[place]);
  get('.read').textContent = word.join('') + ' → ' + fixed.join('');
  const result = 'Проверки указывают на место ' + (place + 1) + '. ';
  say(result + (errors === 1 ?
    'Восстановили сообщение 1011. А если перевернуть ещё один знак?' :
    'Получатель перевернёт верный знак и прочтёт ' + fixed.slice(0, 4).join('') + ' вместо 1011.'), errors === 1);
}
setup(`
  <div class="notelet">Послали 1011001. Измени один или два знака.</div>
  <div class="row places">${sets.map((s, i) => '<button type="button"><small>№ ' + (i+1) +
      '</small><span style="display:block;font:21px var(--mono)"></span></button>').join('')}</div>
  <svg viewBox="0 0 490 266" style="max-width:490px" aria-hidden="true">
    ${centers.map(([x, y], i) =>
      `<circle data-circle="${groups[i]}" cx="${x}" cy="${y}" r="78" fill="${colors[i]}" fill-opacity=".09"/>` +
      `<text data-label="${groups[i]}" x="304" y="${87 + i*46}" font-size="18" font-weight="600"></text>`
    ).join('')}
    <text x="28" y="36" fill="${colors[0]}" font-size="20">A</text>
    <text x="264" y="36" fill="${colors[1]}" font-size="20">B</text>
    <text x="235" y="236" fill="${colors[2]}" font-size="20">C</text>
    <circle class="where" r="16" stroke="var(--green)" stroke-width="2.5" fill="none"/>
    ${positions.map(([x,y]) => `<text class="sign" x="${x}" y="${y+6}" text-anchor="middle"
      font-size="20" font-weight="700"></text>`).join('')}
  </svg>
  <div class="row"><button type="button" class="check">Проверить круги и прочитать</button></div>
  <div class="math read"></div>`, () => { word = sent.split(''); render(false); });
all('.places button').forEach((b, i) => b.onclick = () => { word[i] = invert(word[i]); render(false); });
get('.check').onclick = () => render(true);
