let size, middle, pair, user, mirror, ended;
function begin(n, center) {
  size = n;
  middle = center ? n === 9 ? [5] : [5, 6] : [];
  user = [];
  mirror = [];
  pair = false;
  ended = false;
  draw();
  say(center ? 'Середина уже горит. Выбери свой ход и предскажи ответ.' :
    'Ты начинаешь. Найди ход, на который зеркало не сможет ответить.');
}
function legal(i, two) {
  return i <= size && !middle.includes(i) && !user.includes(i) && !mirror.includes(i) &&
    (!two || legal(i + 1, false));
}
function play(i) {
  const move = pair ? [i, i + 1] : [i];
  const reply = move.map(k => size + 1 - k).reverse();
  user.push(...move);
  const blocked = reply.some(k => !legal(k, false));
  if (!blocked) mirror.push(...reply);
  ended = blocked || user.length + mirror.length + middle.length === size;
  draw();
  const text = 'Твой ход — ' + move.join(' и ') + '. ';
  if (blocked) say(text + 'Отражение совпало с ходом. Лампочки уже горят, зеркало сломано!', true);
  else say(text + 'Ответ — ' + reply.join(' и ') + '. ' +
    (ended ? 'Все лампочки горят. Последний ход у зеркала.' : 'Снова симметрия. Твой ход.'));
}
function draw() {
  mark(get('.nine'), size === 9);
  mark(get('.ten'), size === 10 && middle.length > 0);
  mark(get('.empty'), !middle.length);
  const nums = Array.from({length:size}, (_, i) => i + 1);
  get('.two').disabled = ended || !nums.some(i => legal(i, true));
  get('.one').disabled = ended;
  if (!ended && get('.two').disabled) pair = false;
  mark(get('.one'), !pair);
  mark(get('.two'), pair);
  const bulbs = buttons(nums, 'Лампочки', i => play(i + 1));
  Array.from(bulbs.children).forEach((b, j) => {
    const k = j + 1;
    const col = middle.includes(k) ? ['#6a4b1e', '#fcbd5e', 'середина'] :
                user.includes(k) ? ['#184a71', '#77b9fc', 'твой ход'] :
                mirror.includes(k) ? ['#5b4282', '#c8a1ff', 'зеркало'] : null;
    b.style.cssText = 'width:44px;height:44px;border-radius:50%;padding:0;border-width:2px';
    b.disabled = ended || !legal(k, pair);
    b.setAttribute('aria-label', col ? k + ', горит, ' + col[2] : pair && k < size ?
      'Включить ' + k + ' и ' + (k + 1) : 'Включить ' + k);
    if (col) Object.assign(b.style,{background:col[0], borderColor:col[1], opacity:1});
  });
  get('.bulbs').replaceChildren(bulbs);
  get('.legend').textContent = (middle.length ? 'Золотым выделена занятая середина. ' : '') +
    'Синие лампочки включаешь ты, фиолетовые — зеркало.';
  get('.action').textContent = ended ? 'Выбери начало новой партии.' :
    pair ? 'Нажми на левую лампочку из двух соседних.' : 'Нажми на одну выключенную лампочку.';
}
setup('<div class="row"><button class="nine">9, горит 5</button><button class="ten">10, горят 5 и 6</button>' +
      '<button class="empty">10, все выключены</button></div><div class="bulbs"></div>' +
      '<div class="notelet legend"></div>' +
      '<div class="row"><button class="one">Включить одну</button><button class="two">Включить две</button></div>' +
      '<div class="notelet action"></div>', () => begin(9, true));
get('.nine').onclick = () => begin(9, true);
get('.ten').onclick = () => begin(10, true);
get('.empty').onclick = () => begin(10, false);
get('.one').onclick = () => { pair = false; draw(); };
get('.two').onclick = () => { pair = true; draw(); };
