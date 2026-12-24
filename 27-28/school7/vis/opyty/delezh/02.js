const names = ['Заяц','Крот','Ёж'];
const owners = ['Зайцу','Кроту','Ежу'];
const points = [[3,3,3,3,1,1,1,1,2],[1,4,4,4,1,1,1,1,1],[2,2,2,2,3,1,2,2,2]];
const color = ['#5fd38d','#ffc367','#87c2ff'];
let setCut;
function draw(cut) {
  const part = i => i < 2 ? 0 : i < cut ? 1 : 2;
  get('svg').innerHTML = points[0].map((_,i) => {
    const k = part(i), x = 28 + 60 * i;
    return '<rect x="' + (x-27) + '" y="3" width="54" height="37" rx="4" fill="' + color[k] +
      '" fill-opacity=".18" stroke="' + color[k] + '"/><text x="' + x + '" y="28">' + (i+1) + '</text>';
  }).join('') + [[0,2],[2,cut],[cut,9]].map(([a,b],i) =>
    '<text x="' + ((a+b)*30-2) + '" y="63" fill="' + color[i] + '">' + names[i] + '</text>').join('');
  const rows = points.map(v => v.reduce((row,n,i) => {row[part(i)]+=n; return row;}, [0,0,0]));
  get('tbody').innerHTML = rows.map((row,i) => {
    const better = owners.filter((_,j) => row[j] > row[i]);
    return '<tr><th scope="row">' + names[i] + '</th>' + row.map((n,j) =>
      i === j ? '<td class="blue"><b>' + n + '</b></td>' : '<td>' + n + '</td>').join('') +
      '<td>' + (row[i] >= 6 ? 'Да' : 'Нет') + '</td><td>' + (better.length ? better.join(' и ') : 'Никому') + '</td></tr>';
  }).join('');
  const enough = rows.every((r, i) => r[i] >= 6);
  const happy = rows.every((r, i) => r[i] === Math.max(...r));
  say(happy ? 'Никто не завидует. Заяц оценивает все три куска поровну, а у Крота и Ежа свои куски самые дорогие.' :
    enough ? 'У всех есть треть. А у кого в строке нашлось число больше своего?' :
    'До трети хватило не всем. Проверь выделенные числа. Каждое должно быть хотя бы 6.', happy);
}
setup('<style>[data-lab="delezh-02"] th {color:#c2d2e8;font-size:15px}</style>' +
  '<svg viewBox="0 0 536 72" role="img" aria-label="Номера ломтиков и их хозяева" text-anchor="middle" font-size="18"></svg>' +
  '<div class="tw"><table style="margin:auto"><thead><tr><th>Чьи очки</th><th>У Зайца</th><th>У Крота</th><th>У Ежа</th>' +
  '<th>Есть треть?</th><th>Кому завидует?</th></tr></thead><tbody></tbody></table></div>' +
  '<div class="notelet">Голубым выделена оценка своего куска. Сравнивай числа в одной строке.</div>', () => {
    if (!setCut) setCut = slider('Второй разрез после ломтика', 3, 8, draw);
    setCut(5);
  });
