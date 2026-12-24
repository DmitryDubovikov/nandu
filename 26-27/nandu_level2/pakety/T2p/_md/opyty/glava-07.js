const pts = {A:[80,305],B:[350,305],C:[350,230],D:[80,230],E:[140,230],F:[260,230],
             G:[260,110],H:[140,110],K:[260,35],L:[140,35]};
const edges = ['AB','BC','CG','CF','DE','EF','EH','FG','GH','GK','KL','LH','DA'];
const inner = {CF:'ABCD и CFG', EF:'ABCD и EFGH', FG:'EFGH и CFG', GH:'EFGH и HGKL'};
const picked = new Set();
function draw() {
  const lines = edges.map(e => {
    const [a,b] = e, [x,y] = pts[a], [u,v] = pts[b];
    const active = picked.has(e);
    const color = active ? (inner[e] ? '#f2686c' : '#5fd38d') : '#93a1b1';
    return `<path d="M${x} ${y}L${u} ${v}" stroke="${color}" stroke-width="${active ? 5 : 2}"/>`;
  }).join('');
  const labels = Object.entries(pts).map(([id,[x,y]]) => {
    const dx = 'ADHL'.includes(id) ? -17 : 'BCGK'.includes(id) ? 17 : 0;
    const dy = 'ABEF'.includes(id) ? 23 : 'LK'.includes(id) ? -10 : 6;
    return `<text x="${x+dx}" y="${y+dy}">${id}</text>`;
  }).join('');
  get('svg').innerHTML = `<g text-anchor="middle" font-size="19">
    <path d="M80 305H350V230L260 110V35H140V230H80Z" fill="#5ba8f5" fill-opacity=".14"/>
    ${lines}${labels}</g>`;
  all('.choices button').forEach(b => mark(b,picked.has(b.textContent)));
  const wrong = [...picked].filter(e=>inner[e]).at(-1);
  if (wrong) say(`${wrong} разделяет ${inner[wrong]}. По обе стороны лежат куски фигуры. Нажми ${wrong} ещё раз.`);
  else if (picked.size === edges.length - Object.keys(inner).length) say('Край замкнулся! EF, FC, FG и GH остались внутри. В сумме периметров кусков каждый из них встретился бы дважды.',true);
  else if (picked.size) say('Отмечено верно. Продолжай по краю до замкнутого контура.');
  else say('Начни с AB. В какую сторону идти из B, чтобы фигура всё время была слева?');
}
setup('<svg viewBox="0 0 430 341" style="max-width:430px" role="img" aria-label="Четыре куска с выделенными отрезками"></svg><div class="choices"></div>',()=>{picked.clear();draw();});
get('.choices').append(buttons(edges,'Отрезки',i=>{
  const e=edges[i];
  if(picked.has(e))picked.delete(e);else picked.add(e);
  draw();
}));
draw();
