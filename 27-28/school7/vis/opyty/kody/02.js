// Изменяем набор вручную или прибавляем грамм одним действием.
const weights = [32, 16, 8, 4, 2, 1];
const bits = n => weights.map(w => Number(Boolean(n & w)));
let value;
function show(n, previous) {
  value = n;
  const digits = bits(n);
  const before = previous == null ? null : bits(previous);
  const selected = weights.filter((w, i) => digits[i]);
  const changed = digits.filter((b, i) => before && b !== before[i]).length;
  all('.weights button').forEach((button, i) => {
    mark(button, Boolean(digits[i]));
    button.querySelector('span').textContent = digits[i];
    button.querySelector('span').style.color = before && digits[i] !== before[i] ? 'var(--gold)' : '';
    button.setAttribute('aria-label', 'Гиря ' + weights[i] + ' г, бит ' + digits[i]);
  });
  get('.sum').textContent = (selected.length > 1 ? selected.join(' + ') + ' = ' : '') + n + ' г';
  get('.add').disabled = n === 63;
  if (before) {
    get('.binary-comparison').textContent = before.join('') + ' → ' + digits.join('');
    say('Было ' + previous + ' г, стало ' + n + ' г. Изменилось знаков — ' + changed + '. Они выделены золотым.', true);
  } else {
    get('.binary-comparison').textContent = digits.join('') + '₂ = ' + n;
    say(n === 63 ? 'Все гири уже на чаше. Для 64 г понадобится новый разряд.' :
        'Меняй набор гирь. Перед прибавлением грамма попробуй угадать, какие знаки изменятся.');
  }
}
setup(`
  <div class="notelet">Нажми на гирю, чтобы взять её или снять с чаши.</div>
  <div class="row weights">${weights.map(w => '<button type="button">' + w +
    ' г<span style="display:block;font:22px var(--mono)"></span></button>').join('')}</div>
  <div class="math sum"></div><div class="math binary-comparison"></div>
  <div class="row"><button type="button" class="add">Прибавить 1 г</button></div>`, () => show(0));
all('.weights button').forEach((b, i) => b.onclick = () => show(value ^ weights[i]));
get('.add').onclick = () => show(value + 1, value);
