let mode, first, lists;
setup('<div class="awards"></div><div class="players"></div><div class="math"></div><div class="row list"></div>', () => {
  if (!get('.awards button')) {
    get('.awards').append(buttons(['Кубок и медаль', 'Две грамоты'], 'Награды', i => choose(i)));
    get('.players').append(buttons([1, 2, 3, 4], 'Номера финалистов', i => pick(i + 1)));
  }
  lists = [[], []];
  choose(0);
});
function choose(i) {
  mode = i;
  first = null;
  all('.awards button').forEach((b,j) => mark(b, j === i));
  render();
  say(mode ? 'Кому вручишь первую грамоту?' : 'Кому вручишь кубок?');
}
function render() {
  all('.players button').forEach((b,i) => mark(b, first === i+1));
  get('.math').textContent = (mode ? 'Грамота' : 'Кубок') + ' → ' + (first || '?') +
    '   ·   ' + (mode ? 'Грамота' : 'Медаль') + ' → ?';
  get('.list').innerHTML = lists[mode].map(pair => '<span class="tile">' + pair + '</span>').join('');
}
function pick(n) {
  if (first === n) return say('Один финалист не может получить обе награды. Выбери другого.');
  if (!first) {
    first = n;
    render();
    return say(mode ? 'Теперь выбери второго получателя грамоты.' : 'Кому вручишь медаль?');
  }
  const a = first, label = (mode ? [a,n].sort() : [a,n]).join(mode ? ' и ' : ' → ');
  const same = lists[mode].includes(label);
  const reversed = lists[mode].includes([n,a].join(' → '));
  if (!same) lists[mode].push(label);
  first = null;
  render();
  get('.math').textContent = (mode ? 'Грамота' : 'Кубок') + ' → ' + a +
    '   ·   ' + (mode ? 'Грамота' : 'Медаль') + ' → ' + n;
  say(same ? (mode ? 'Такая пара уже была. Кто первым получил грамоту, по результату не узнать.' :
      'И кубок, и медаль уже доставались именно так. Попробуй поменять получателей.') :
    reversed ? 'Новый способ! Те же финалисты поменялись наградами. Теперь попробуй вручить две грамоты.' :
    'Записали. Теперь выбери сначала ' + n + ', затем ' + a + '.', reversed || (same && mode === 1));
}
