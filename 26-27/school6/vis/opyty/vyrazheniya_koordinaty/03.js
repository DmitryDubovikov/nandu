const steps = [[0, 1], [0, -1], [1, 0], [-1, 0]];
const num = n => String(n).replace('-', '−');
const pair = ([a,b]) => '(' + num(a) + '; ' + num(b) + ')';
const X = n => 190 + 30*n, Y = n => 170 - 30*n;
const coords = ([a,b]) => X(a)+','+Y(b);
const dot = ([a,b], r, c) => `<circle cx="${X(a)}" cy="${Y(b)}" r="${r}" fill="${c}" stroke="#101722" stroke-width="1.5"/>`;
const label = (a,b,t) => `<text x="${a}" y="${b}" font-size="14" text-anchor="middle" fill="#bccde2" stroke="#101722" stroke-width="3" paint-order="stroke">${t}</text>`;
let x, y, step, reverse, setX, setY, compared;
function render() {
  const [dx,dy] = steps[step];
  const p = [x,y];
  const mirrorFirst = [[x,-y], [x+dx,-y+dy]];
  const moveFirst = [[x+dx,y+dy], [x+dx,-y-dy]];
  const [via, end] = reverse ? moveFirst : mirrorFirst;
  const other = (reverse ? mirrorFirst : moveFirst)[1];
  let ink = '';
  for (let i = -5; i <= 5; i++) {
    ink += `<path d="M${X(i)} 20V320 M40 ${Y(i)}H340" fill="none" stroke="${i ? '#2c3c4e' : '#9db1c7'}" stroke-width="${i ? 1 : 2}"/>`;
    ink += label(X(i), 341, num(i)) + label(21,Y(i)+5,num(i));
  }
  ink += label(355,176,'x') + label(205,16,'y');
  ink += `<polyline points="${coords(p)} ${coords(via)} ${coords(end)}" fill="none" stroke="#66b2ff" stroke-width="3" stroke-dasharray="6 4"/>`;
  ink += dot(p,9,'#ffbe56')+dot(via,7,'#5ba8f5')+dot(end,5,'#7edda0');
  if (compared) ink += `<circle cx="${X(other[0])}" cy="${Y(other[1])}" r="12" fill="none" stroke="#cf9dff" stroke-width="2.5"/>`;
  get('svg').innerHTML = ink;
  get('.act').textContent = reverse ? 'Шаг → отражение в Ox' : 'Отражение в Ox → шаг';
  get('.path').innerHTML = `<span style="color:#ffbe56">${pair(p)}</span> → <span style="color:#88c4ff">${pair(via)}</span> → <span style="color:#7edda0">${pair(end)}</span>`;
  all('.steps button').forEach((el,i) => mark(el,i===step));
  if (!compared) return say('Поменяй действия местами. Предыдущий ответ отметим фиолетовым кольцом.');
  say('Было ' + pair(other) + ', стало ' + pair(end) + '. ' + (dy ?
    'Отражение меняет направление вертикального шага. Концы разошлись на две клетки.' :
    'Ответы совпали! Отражение в Ox не меняет направления горизонтального шага.'), !dy);
}
function reset() {
  step = 0; reverse = compared = false; x = 2; y = 3;
  if (!setX) {
    get('.steps').append(buttons(['Вверх', 'Вниз', 'Вправо', 'Влево'], 'Шаг на одну клетку',
      i => { step = i; compared = false; render(); }));
    get('.change').onclick = () => { reverse = !reverse; compared = true; render(); };
    setY = slider('y', -4, 4, n => { y = n; compared = false; render(); });
    setX = slider('x', -4, 4, n => { x = n; compared = false; render(); });
  }
  setX(x); setY(y);
}
setup('<div class="steps"></div><div class="row"><b class="act"></b><button type="button" class="change">Поменять порядок</button></div>' +
  '<div class="math path"></div><svg viewBox="0 0 380 350" style="max-width:350px" role="img" aria-label="Исходная точка, промежуточная и конечная"></svg>', reset);
