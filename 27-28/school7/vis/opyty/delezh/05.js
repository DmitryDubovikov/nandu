const variants = ['каток','кино','зоопарк'];
const original = [[0,2,1],[1,2,0],[2,1,0]];
const counts = [4,3,2];
let swapped;
function draw() {
  const ballot = original.map(([a,b,c],i) => swapped[i] ? [a,c,b] : [a,b,c]);
  all('.edit tr').forEach((tr,i) => {
    mark(tr.querySelector('button'),swapped[i]);
    const td=tr.querySelectorAll('td');
    ballot[i].forEach((x,j) => {td[j].textContent = variants[x];});
  });
  const second = [0,0,null], points = [0,0,0];
  ballot.forEach((row,i) => {
    second[row.find(x => x !== 2)] += counts[i];
    row.forEach((x,j) => {points[x] += (2-j)*counts[i];});
  });
  const best = Math.max(...points);
  const names = variants.filter((_,i) => points[i] === best);
  const results = [counts,second,points];
  get('.scores').innerHTML = results.map((row,i) =>
      '<tr><th scope="row">' + ['Первые места','Второй тур','Баллы Борда'][i] + '</th>' +
      row.map(n => '<td' + (n === Math.max(...row) ? ' class="gold"' : '') + '>' + (n===null ? '—' : n) + '</td>').join('') +
      '</tr>').join('');
  const win = second[0] > second[1] && names.length === 1 && names[0] === 'каток';
  const where = second[0] > second[1] ? 'каток' : 'кино';
  say(win ? 'Трижды каток! Двое сторонников зоопарка во втором туре выбрали каток, а по баллам каток обогнал обоих соперников.' :
    'Первые места те же. Во втором туре двое сторонников зоопарка выбирают ' + where +
    '. По баллам ' + (names.length > 1 ? 'ничья за первое место. Лидеры — ' + names.join(' и ') : 'побеждает ' + names[0]) + '.', win);
}
setup('<style>[data-lab="delezh-05"] th {color:#c2d2e8;font-size:15px}</style>' +
  '<div class="tw"><table style="margin:auto"><thead><tr><th>Друзей</th><th>1-е место</th><th>2-е место</th><th>3-е место</th><th>Изменить порядок</th></tr></thead><tbody class="edit"></tbody></table></div>' +
  '<div class="tw"><table style="margin:auto"><thead><tr><th>Подсчёт</th><th>Каток</th><th>Кино</th><th>Зоопарк</th></tr></thead><tbody class="scores"></tbody></table></div>' +
  '<div class="notelet">Золотым выделен лучший результат в каждой строке.</div>', () => {
    if (!swapped) {
      get('.edit').innerHTML=counts.map(n=>'<tr><th scope="row">' + n + '</th><td></td><td></td><td></td>' +
        '<td><button type="button" aria-label="Поменять второе и третье места у группы из ' + n + ' друзей">2-е ↔ 3-е</button></td></tr>').join('');
      all('.edit button').forEach((b,i) => { b.onclick=()=>{swapped[i]=!swapped[i];draw();}; });
    }
    swapped = [false,false,false];
    draw();
  });
