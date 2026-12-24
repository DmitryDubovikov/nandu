const start = 17;
// Если оба хода равноценны, сначала отвечаем как на рисунке с пятью тройками.
const replies = {15:1, 12:2, 9:2, 6:1, 3:2};
let n, past;
const ending = k => k === 1 ? 'камешек' : k >= 2 && k <= 4 ? 'камешка' : 'камешков';
function draw() {
  const last = past.at(-1);
  const circles = Array.from({length:start}, (_, i) => {
    const c = i < n ? '#f4be61' : !last || i >= last.before ? '#2d3846' :
      i >= n + last.them ? '#69b7ff' : '#c8a1ff';
    return '<circle cx="' + (16 + (start - 1 - i) * 24) + '" cy="18" r="9" fill="' + c + '"/>';
  });
  get('svg').innerHTML = circles.join('');
  get('.math').textContent = 'На столе ' + n + ' ' + ending(n);
  get('.record').textContent = past.length ? 'После твоих ходов осталось ' +
    past.map(p => p.before - p.you).join(' → ') : 'Золотые камешки ещё на столе.';
  get('.turn').textContent = !last ? 'Ты ходишь первым.' :
    'Твой ход (синий) — ' + last.you +
    (last.them ? '. Ответ соперника (фиолетовый) — ' + last.them + '.' : '. Ты забрал последние камешки.');
  for (const b of all('[data-take]')) b.disabled = n < Number(b.dataset.take);
  get('.other').disabled = !last || !replies[last.before - last.you];
  get('.back').disabled = !past.length;
  if (n) say('Сколько камешков возьмёшь? Предугадай ответ соперника.');
  else if (last.them) say('Последний ход у соперника. Вернись на ход назад или начни другую партию.');
  else say('Победа! Сравни числа, которые ты оставлял сопернику.', true);
}
setup('<div class="math"></div><svg viewBox="0 0 416 36" aria-hidden="true"></svg>' +
      '<div class="notelet turn"></div><div class="notelet record"></div>' +
      '<div class="row"><button data-take="1">Взять 1</button><button data-take="2">Взять 2</button>' +
      '<button class="other">Другой ответ</button><button class="back">Ход назад</button></div>', () => {
  n = start;
  past = [];
  draw();
});
for (const b of all('[data-take]')) b.onclick = () => {
  const before = n;
  const you = Number(b.dataset.take);
  n -= you;
  const them = n ? n % 3 || replies[n] : 0;
  n -= them;
  past.push({before, you, them});
  draw();
};
get('.other').onclick = () => {
  const last = past.at(-1);
  last.them = 3 - last.them;
  n = last.before - last.you - last.them;
  draw();
};
get('.back').onclick = () => { n = past.pop().before; draw(); };
