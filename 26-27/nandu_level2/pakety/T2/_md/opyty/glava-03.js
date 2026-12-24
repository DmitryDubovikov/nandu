const points = {A:[39,100],B:[143,160],C:[263,160],D:[263,40],E:[143,40],H:[503,160],G:[503,40]};
const edges = ['AB','BC','BE','CD','CH','DE','EA','GD','HG'];
const target = [['AB','BC','CD','DE','EA'],['AB','BC','CH','HG','GD','DE','EA']];
let whole, picked;
setup(`<div class="shape"></div>
  <svg role="img" aria-label="Край выбранной фигуры" viewBox="0 0 544 200">
    <path d="M39 100L143 160H263V40H143Z" fill="#284563"/>
    <path d="M263 40H503V160H263Z" class="extra" fill="#284563"/>
    <g class="lines"></g>
    <g font-size="17" text-anchor="middle">
      <text x="20" y="106">A</text><text x="143" y="186">B</text><text x="263" y="186">C</text>
      <text x="263" y="25">D</text><text x="143" y="25">E</text>
      <text x="503" y="25">G</text><text x="503" y="186">H</text>
    </g>
  </svg><div class="segs"></div>`, reset);
get('.shape').append(buttons(['ABCDE', 'ABHGE'], 'Какую фигуру обходим?', i => {whole = i; draw();}));
get('.segs').append(buttons(edges, 'Отметь отрезки края', i => {
  const edge = edges[i];
  if (picked.has(edge)) picked.delete(edge); else picked.add(edge);
  draw();
}));
function reset() {
  whole = 0;
  picked = new Set();
  draw();
}
function draw() {
  all('.shape button').forEach((b,i) => mark(b,i === whole));
  all('.segs button').forEach((b,i) => mark(b,picked.has(edges[i])));
  get('.extra').setAttribute('opacity',whole);
  const wrong = [...picked].filter(e => !target[whole].includes(e));
  get('.lines').innerHTML = edges.map(e => {
    const on = picked.has(e);
    const color = !on ? '#91a5b9' : wrong.includes(e) ? '#f0a83c' : '#5fd38d';
    return `<path d="M${points[e[0]]}L${points[e[1]]}" stroke="${color}" stroke-width="${on ? 6 : 2}" stroke-linecap="round"/>`;
  }).join('');
  if (wrong.length) {
    const e = wrong[0];
    say(e + (e === 'BE' || e === 'CD' ?
      ' оказался внутри. С обеих сторон есть закраска. Убери его нажатием.' :
      ' лежит за пределами закрашенной фигуры. Убери его нажатием.'));
  } else if (picked.size === target[whole].length) {
    say(whole ? 'Весь край на месте! CH, HG и GD заменили CD. Теперь CD внутри.' :
      'Край собран! Включи ABHGE. Что стало с CD?', true);
  } else say(picked.size ? 'Выделены отрезки края, но обход пока не замкнулся. Где разрыв?' :
    'Выбирай отрезки кнопками под рисунком. Фигура закрашена синим.');
}
reset();
