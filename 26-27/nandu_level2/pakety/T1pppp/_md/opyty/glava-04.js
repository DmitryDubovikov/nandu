function strip(n, k, value, first, rest, label) {
  const cells = Array.from({length:n}, (_, i) =>
    '<span class="tile" style="min-width:0;padding:8px 0;color:' +
    (i < k ? first : rest) + ';border-color:currentColor">' + value + '</span>').join('');
  return '<div style="display:grid;grid-template-columns:repeat(' + n +
    ',1fr);gap:3px;max-width:550px;margin:12px auto">' + cells +
    '<span style="grid-column:1 / span ' + k + ';color:' + first +
    ';text-align:center;border-top:2px solid currentColor">' + label + '</span></div>';
}
let eighth, tenth;
function draw() {
  const both = 3 * eighth, chess = 8 * eighth;
  get('.eighths').innerHTML = strip(8, 3, eighth, '#ffc367', '#a6d6ff', 'Обе игры · 3/8') +
    '<div class="math">Обе игры: 3 · ' + eighth + ' = ' + both +
    '<br>Шахматы: 8 · ' + eighth + ' = ' + chess + '</div>';
  const ready = both === 18;
  get('.second').hidden = !ready;
  if (!ready) {
    say('Сейчас в трёх кирпичиках ' + both + ' чел. Нужно 18. Попробуй ' +
      (both < 18 ? 'увеличить' : 'уменьшить') + ' кирпичик.');
    return;
  }
  const part = 4 * tenth;
  get('.tenths').innerHTML = strip(10, 4, tenth, '#a6d6ff', '#b6c6d6', 'Шахматы · 40 %') +
    '<div class="math">Шахматы: 4 · ' + tenth + ' = ' + part +
    '<br>Весь клуб: 10 · ' + tenth + ' = ' + (10 * tenth) + '</div>';
  if (part === chess) {
    say('Полосы согласуются! Восемь верхних кирпичиков и четыре нижних дают одних и тех же 48 шахматистов. Во всём клубе 120 человек.', true);
  } else {
    say('На верхней полосе нашли ' + chess + ' шахматистов. На нижней их ' + part +
      '. Как изменить нижний кирпичик, чтобы числа совпали?');
  }
}
let setEighth, setTenth;
function reset() {
  if (!setEighth) return;
  setTenth(5);
  setEighth(4);
}
setup('<div class="eighths"></div><div class="second" hidden>' +
  '<div class="notelet">Теперь один кирпичик вмещает 10 % всего клуба.</div>' +
  '<div class="tenths"></div></div>', reset);
setTenth = slider('Членов клуба в кирпичике', 1, 18, value => {
  tenth = value;
  if (eighth) draw();
});
get('.second').insertBefore(get('.row'), get('.tenths'));
setEighth = slider('Шахматистов в кирпичике', 1, 12, value => {
  eighth = value;
  draw();
});
reset();
