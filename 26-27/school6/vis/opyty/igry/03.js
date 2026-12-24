const size = 6;
const name = p => '(' + (p % size) + '; ' + Math.floor(p / size) + ')';
const positions = Array.from({length:size * size}, (_, i) => i);
let queen, start, placing, misses, found;
function destinations(p) {
  return positions.filter(q => {
    const dx = p % size - q % size;
    const dy = Math.floor(p / size) - Math.floor(q / size);
    return dx >= 0 && dy >= 0 && dx + dy > 0 && (!dx || !dy || dx === dy) &&
      (queen || Math.max(dx, dy) === 1);
  });
}
function begin(p) {
  start = p;
  placing = false;
  misses = new Set();
  found = new Set();
  draw();
}
function draw() {
  const win = [];
  for (const p of positions) win[p] = destinations(p).some(q => !win[q]);
  const moves = destinations(start);
  const count = moves.filter(q => !win[q]).length;
  const done = count > 0 && found.size === count;
  const table = get('.board');
  mark(get('.king'), !queen);
  mark(get('.queen'), queen);
  mark(get('.choose'), placing);
  get('.choose').textContent = placing ? 'Отменить выбор' : 'Другая клетка';
  get('.math').textContent = (queen ? 'Ферзь ' : 'Король ') + name(start);
  table.replaceChildren();
  for (let y = size - 1; y >= 0; y--) {
    const label = document.createElement('span');
    label.textContent = y;
    table.append(label);
    for (let x = 0; x < size; x++) {
      const p = size * y + x;
      const b = document.createElement('button');
      b.type = 'button';
      b.style.cssText = 'width:42px;height:42px;padding:0;font-size:20px';
      let title = name(p);
      if (p === start) {
        b.textContent = queen ? '♛' : '♚';
        b.className = 'gold';
        b.style.opacity = '1';
        b.style.fontSize = '27px';
        title += ', старт';
      } else if (!placing && (found.has(p) || misses.has(p))) {
        b.textContent = win[p] ? '+' : '−';
        b.style.background = win[p] ? '#235640' : '#813e4b';
        title += win[p] ? ', плюс' : ', минус';
      } else if (!placing && moves.includes(p)) {
        b.textContent = '•';
        b.className = 'blue';
      }
      b.setAttribute('aria-label', title);
      b.disabled = !placing && !moves.includes(p);
      b.onclick = () => {
        if (placing) { begin(p); return; }
        if (win[p]) misses.add(p); else found.add(p);
        draw();
        const result = name(p) + (win[p] ? ' — плюс для соперника. Он может пойти на ' +
                      name(destinations(p).find(v => !win[v])) + '.' : ' — минус для соперника.');
        say(result + (found.size === count && count ? ' Найдены все ходы в минус!' :
          found.size && found.size < count ? ' Есть ещё ход в минус.' : ''), !win[p]);
        get('[data-cell="' + p + '"]').focus({preventScroll:true});
      };
      b.dataset.cell = p;
      table.append(b);
    }
  }
  table.append(document.createElement('span'));
  for (let x = 0; x < size; x++) {
    const label = document.createElement('span');
    label.textContent = x;
    table.append(label);
  }
  get('.none').disabled = placing || done;
  get('.notelet').textContent = placing ? 'Выбери клетку для старта.' : 'Точки показывают, куда можно пойти за один ход.';
  say(placing ? 'Укажи любую клетку на доске.' : done ? 'Все ходы в минус найдены.' :
    'Нажми на клетку, где сопернику достанется минус. Проверь все варианты.');
  get('.none').onclick = () => {
    if (count) { say('Ход в минус есть. Проверь клетки с точками.'); return; }
    moves.forEach(p => misses.add(p));
    draw();
    say(moves.length ? 'Верно. Все ходы ведут в плюс, поэтому у старта минус.' :
        'Верно. Из угла ходов нет, здесь минус.', true);
  };
}
setup('<div class="row"><button class="king">Король</button><button class="queen">Ферзь</button>' +
      '<button class="choose">Другая клетка</button></div><div class="math"></div>' +
      '<div class="board" style="margin:12px auto;width:max-content;display:grid;grid-template-columns:22px repeat(6,42px);gap:4px;text-align:center;align-items:center"></div>' +
      '<div class="notelet"></div><div class="row"><button class="none">Хода в минус нет</button></div>', () => {
  queen = false;
  begin(2 * size + 2);
});
get('.king').onclick = () => { queen = false; begin(start); };
get('.queen').onclick = () => { queen = true; begin(start); };
get('.choose').onclick = () => { placing = !placing; draw(); };
