// Печатаем одну и ту же программу в двух кодах, по одной команде за раз.
const codes = [['В', '00', '0'], ['Л', '01', '10'], ['П', '10', '110'], ['С', '11', '111']];
const limit = 13;
let program;
function render() {
  const n = program.length;
  const stopped = program[n - 1] === 3;
  const cost = k => program.map(i => codes[i][k]).join('').length;
  const diff = cost(1) - cost(2);
  const summary = [
    ['Команды', 0, n], ['Ровный код', 1, cost(1)], ['Новый код', 2, cost(2)]
  ];
  get('.tapes').innerHTML = summary.map(([name, k, count]) =>
    '<div style="display:flex;align-items:center;gap:10px;margin:8px 0">' +
    '<span style="width:100px;text-align:right">' + name + '</span>' +
    '<div style="display:flex;flex:1;gap:3px">' +
    program.map(i => '<span class="tile ' + (i === 0 ? 'gold' : i > 1 ? 'blue' : '') +
      '" style="flex:1;min-width:0;padding:6px 0;font-size:17px">' + codes[i][k] + '</span>').join('') +
    '</div><b style="width:30px">' + count + '</b></div>'
  ).join('');
  get('.back').disabled = !n;
  all('.commands button').forEach(b => b.disabled = stopped || n === limit);
  const suffix = stopped ? ' После «Стоп» можно отменить последнюю команду.' :
    n === limit ? ' Все ' + limit + ' мест заняты.' : '';
  let result = 'Оба кода заняли поровну знаков.';
  if (!n) result = 'Нажимай на команды. В каждом столбце появятся оба слова одной команды.';
  if (diff) result = 'На сколько знаков ' + (diff > 0 ? 'выиграл' : 'проиграл') + ' новый код? ' +
    Math.max(cost(1), cost(2)) + ' − ' + Math.min(cost(1), cost(2)) + ' = ' + Math.abs(diff) + '.';
  say(result + suffix, n > 0 && !diff && program.includes(2));
}
setup(`
  <div class="row commands">${['Вперёд','Налево','Направо','Стоп'].map((name,i) =>
    '<button type="button">' + name + ' · ' + codes[i][0] + '</button>').join('')}</div>
  <div class="notelet">Справа указаны число команд и длина каждой записи в битах. Можно ввести до ${limit} команд.</div>
  <div class="tapes" style="margin:16px auto"></div>
  <div class="row"><button class="back" type="button">Отменить команду</button></div>`,
  () => { program = []; render(); });
all('.commands button').forEach((b, i) => b.onclick = () => { program.push(i); render(); });
get('.back').onclick = () => { program.pop(); render(); };
