// В пробной шкатулке видны и старые бусины, и все десять новых.
let choose;
function split(count) {
  const bead = (x, y, i) => '<circle cx="' + x + '" cy="' + y +
    '" r="8" stroke="' + (i < 14 ? '#5ba8f5' : '#f0a83c') +
    '" stroke-width="2" fill="' + (i < 14 ? '#183856' : '#372a15') + '"/>';
  let scene = '';
  const perRow = count === 8 ? 8 : 6;
  for (let i = 0; i < 24; i++) {
    const moves = i < count, id = moves ? i : i - count;
    scene += bead((moves ? 292 : 24) + (id % perRow) * 26, 48 + Math.floor(id / perRow) * 24, i);
  }
  get('svg').innerHTML = '<text x="116" y="20" text-anchor="middle">Осталось ' + (24 - count) +
    '</text><text x="382" y="20" text-anchor="middle">Переложили ' + count + '</text>' +
    '<rect x="4" y="31" width="222" height="105" rx="8" fill="none" stroke="#b48cf2"/>' +
    '<rect x="272" y="31" width="222" height="105" rx="8" fill="none" stroke="#5fd38d"/>' + scene;
  const rest = 24 - count;
  get('.math').textContent = '14 + 10 = ' + rest + ' + ' + count;
  if (!count) say('Было 14 бусин, добавили 10. Сколько нужно переложить?');
  else if (rest === count * 2) say('Получилось! Ушло 8, в деревянной осталось 8 + 8. Все три части равны.', true);
  else if (rest > count * 2) say('Две такие же части займут ' + (2 * count) +
    ' бусин. В деревянной пока больше. Попробуй переложить ещё.');
  else say('Для двух таких частей нужно ' + (2 * count) +
    ' бусин. В деревянной осталось меньше. Верни часть бусин.');
}
setup('<svg role="img" aria-label="Бусины в деревянной шкатулке и переложенные из неё" viewBox="0 0 500 146"></svg>' +
  '<div class="notelet">Синие бусины были в шкатулке сначала, золотые добавили перед делением.</div>' +
  '<div class="math"></div>', () => {
    if (!choose) choose = slider('Переложили', 0, 24, split);
    choose(0);
  });
