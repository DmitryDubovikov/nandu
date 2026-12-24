const games = [[4, 5, 6], [2, 3, 4], [1, 4, 5]];
const pieces = [4, 2, 1];
let game, choice, taken;
function begin(i) {
  game = i;
  choice = 2;
  taken = 0;
  draw();
}
function draw() {
  const heaps = games[game].slice();
  const original = heaps[choice];
  heaps[choice] -= taken;
  const counts = pieces.map(p => heaps.filter(h => h & p).length);
  const odd = pieces.filter((_, i) => counts[i] % 2);
  const presets = buttons(games.map(a => a.join(', ')), 'Начальные кучки', begin);
  mark(presets.children[game], true);
  get('.games').replaceChildren(presets);
  const select = buttons(games[game].map(n => 'Кучка ' + n), 'Откуда взять', i => {
    choice = i;
    taken = 0;
    draw();
  });
  mark(select.children[choice], true);
  get('.heaps').replaceChildren(select);
  const take = buttons(Array.from({length:original}, (_, i) => i + 1), 'Сколько камешков взять', i => {
    taken = i + 1;
    draw();
  });
  if (taken) mark(take.children[taken - 1], true);
  get('.take').replaceChildren(take);
  const colors = ['#c5a1ff','#ffc263','#60d8e8'];
  const centers = [177,295,367];
  const label = (x,y,s,c='#e8eef8') => '<text x="' + x + '" y="' + y +
    '" text-anchor="middle" font-size="16" fill="' + c + '">' + s + '</text>';
  let svg = label(51,20,'Кучка');
  heaps.forEach((h, i) => {
    const y = 46 + 38 * i;
    if (i === choice) svg += '<rect x="5" y="' + (y - 18) + '" width="397" height="36" rx="7" fill="#194066"/>';
    svg += label(51,y+5, i === choice && taken ? original + ' → ' + h : h);
    pieces.forEach((q, j) => {
      const x = centers[j], w = 30 * q;
      const part = !!(h & q);
      const c = part ? colors[j] : '#54657e';
      svg += '<rect x="' + (x - w/2) + '" y="' + (y - 13) + '" rx="4" width="' + w +
        '" height="26" stroke="' + c + '" fill="' + c + '" fill-opacity="' + (part ? '.36' : '.04') + '"/>';
      if (part) svg += label(x,y+5,q);
    });
  });
  svg += label(51,169,'Частей');
  pieces.forEach((q,j) => {
    svg += label(centers[j],20,'По ' + q,colors[j]);
    svg += label(centers[j],169,counts[j],counts[j] % 2 ? '#ff9999' : '#72dda5');
  });
  get('svg').innerHTML = svg;
  get('svg').setAttribute('aria-label', 'Осталось ' + heaps.join(', ') + '. Четвёрок, двоек и единиц по столбцам ' + counts.join(', '));
  if (!taken) say('Выбери, сколько взять. Удастся ли оставить сопернику минус?');
  else say(original + ' − ' + taken + ' = ' + heaps[choice] + '. ' +
    (odd.length ? 'Без пары остались части размером ' + odd.join(' и ') + '. У соперника плюс.' :
    'Все части разбились на пары. У соперника минус!'), !odd.length);
}
setup('<div class="games"></div><svg viewBox="0 0 408 180" role="img" style="max-width:445px"></svg>' +
      '<div class="heaps"></div><div class="notelet">Сколько камешков взять из выбранной кучки?</div><div class="take"></div>', () => begin(0));
