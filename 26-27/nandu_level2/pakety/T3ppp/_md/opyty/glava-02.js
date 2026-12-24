const rows = [['0895','0985','8095','8905','9085','9805'],['1795','1975','7195','7915','9175','9715']];
function check() {
  const picked = all('.row button').filter(b => b.ariaPressed === 'true');
  if (picked.some(b => b.textContent[0] !== '0')) {
    say('Среди зачёркнутых есть четырёхзначное число. Нажми на него, чтобы вернуть.');
  } else if (picked.length === 2) {
    say('Верно! В первой строке осталось 4 номера, во второй 6. Для кодов годились бы все 12 записей.', true);
  } else {
    say('Вычеркни нажатием записи, которые не дают четырёхзначного числа.');
  }
}
function reset() {
  all('.row button').forEach(b => {mark(b, false); b.style.textDecoration = '';});
  check();
}
setup('<div class="choices"></div>', reset);
rows.forEach((values,i) => get('.choices').append(buttons(values, i ? 'Без нуля' : 'С нулём', (_, b) => {
  const drop = b.ariaPressed !== 'true';
  mark(b, drop);
  b.style.textDecoration = drop ? 'line-through 2px #f2686c' : '';
  check();
})));
reset();
