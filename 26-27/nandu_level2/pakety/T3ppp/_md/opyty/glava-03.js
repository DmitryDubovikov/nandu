let change;
const cubes = Array.from({length:4},() =>
  '<g><rect stroke-width="1.5" fill-opacity=".22"/><text text-anchor="middle" y="5" font-size="15"></text></g>').join('');
setup(`<svg viewBox="0 0 495 280" role="img" aria-label="Две самые низкие башни">
  <g class="left" fill="#5ba8f5">${cubes}</g><g class="right" fill="#5fd38d">${cubes}</g>
  <path d="M35 87H420" stroke="#f0a83c" stroke-dasharray="5 4"/>
  <text x="427" y="92" font-size="15">22 см</text>
  <g text-anchor="middle" font-size="16"><text x="136" y="268">4 + 5 + 6 + 7 = 22</text><text class="sum" x="350" y="268"></text></g>
  </svg>`, () => {
  if (!change) change = slider('Верхнее ребро, см',1,7,draw);
  change(4);
});
function tower(selector, x, first, color) {
  let bottom = 241;
  all(selector + ' > g').reverse().forEach((g,i) => {
    const edge = first+3-i, w = edge*7;
    g.style.transform = 'translate('+x+'px,'+(bottom-w/2)+'px)';
    const rect = g.firstChild;
    for (const [key,val] of Object.entries({x:-w/2,y:-w/2,width:w,height:w,stroke:color,fill:color}))
      rect.setAttribute(key,val);
    const t = g.lastChild;
    t.textContent = edge;
    t.setAttribute('x',edge < 3 ? 24 : 0);
    if (edge < 3) t.setAttribute('y', edge === 1 ? -1 : 9);
    else t.setAttribute('y',5);
    bottom -= w;
  });
}
function draw(n) {
  const total = 4*n + 6;
  tower('.left',136,4,'#5ba8f5');
  tower('.right',350,n,total>22 ? '#f0a83c' : '#5fd38d');
  get('.sum').textContent = [n,n+1,n+2,n+3].join(' + ')+' = '+total;
  say(n===4 ? 'Слева образец. Измени верхний куб справа на 1 см.' :
    'Изменились все четыре ребра. Высота меняется на 4 см за шаг. '+
    (total>22 ? 'Даже самая низкая башня выше 22 см.' : 'До 22 см не хватает '+(22-total)+' см.'));
}
