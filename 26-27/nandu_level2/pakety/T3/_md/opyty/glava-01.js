let cuts, order;
const colors = ['#ee8487', '#5ba8f5', '#5fd38d', '#f2d04b'];
setup('<svg viewBox="0 0 480 83" role="img" aria-label="Восемь монет и места перегородок"></svg>' +
  '<div class="gaps"></div><div class="math"></div><div class="notelet">Копилки слева направо — красная, синяя, зелёная, жёлтая.</div>', () => {
  if (!get('.gaps button')) get('.gaps').append(buttons([1,2,3,4,5,6,7], 'Номера промежутков', i => select(i+1)));
  Object.assign(get('.gaps .row').style, {display:'grid',gridTemplateColumns:'repeat(7, 1fr)',gap:0,maxWidth:'498.75px',margin:'4px auto',justifyItems:'center'});
  cuts = [];
  order = '';
  draw();
});
function select(n) {
  if (cuts.includes(n)) cuts = cuts.filter(x => x !== n);
  else if (cuts.length === 3) return say('Все три перегородки уже стоят. Сними одну, чтобы переставить её.');
  else cuts.push(n);
  draw();
}
function draw() {
  const sorted = [...cuts].sort((x,y) => x-y), ends = [0,...sorted,8];
  const counts = ends.slice(1).map((v,i) => v - ends[i]);
  let svg = '';
  for (let i=0; i<8; i++) {
    const c = colors[sorted.filter(n => n<=i).length];
    svg += '<circle cx="'+(30+i*60)+'" cy="29" r="17" stroke-width="2" stroke="'+c+'" fill="'+c+'" fill-opacity=".24"/>';
  }
  all('.gaps button').forEach((b,i) => {
    const n = i+1, active = cuts.includes(n);
    mark(b, active);
    svg += '<path d="M'+(60*n)+' 4v48" stroke="'+(active ? '#f0a83c' : '#415771')+'" stroke-width="'+(active ? 5 : 1)+'"/>' +
      '<text x="'+(60*n)+'" y="74" text-anchor="middle" font-size="17">'+n+'</text>';
  });
  get('svg').innerHTML = svg;
  get('svg').setAttribute('aria-label','Число монет по частям ряда ' + counts.join(', '));
  get('.math').textContent = 'Монет в частях ряда  ' + counts.join(' + ');
  if (cuts.length < 3) return say('Перегородок поставлено ' + cuts.length + ' из 3. ' +
    (order ? 'Попробуй другой порядок, сохрани те же промежутки.' : 'Собери раскладку (2, 2, 3, 1).'));
  const sequence = cuts.join(' → '), prefix = 'Порядок ходов ' + sequence + '. ';
  const miss = counts.findIndex((n,i) => n !== [2,2,3,1][i]);
  if (miss >= 0) return say(prefix + 'Получилась другая раскладка. Проверь число монет в части № ' + (miss+1) + '.');
  if (order && order !== sequence) return say('И ' + order + ', и ' + sequence + ' дали ту же раскладку! Важен набор промежутков.', true);
  order = sequence;
  say(prefix + 'Получилось! Сними две перегородки и поставь их в обратном порядке.', true);
}
