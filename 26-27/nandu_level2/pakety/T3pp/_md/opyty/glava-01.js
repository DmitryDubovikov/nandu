const edge = '463';
let digits;
setup('<div class="row ref" aria-label="Граница"></div><div class="row trial" aria-label="Твой номер"></div><div class="pick"></div><div class="row"><button type="button" class="undo">Стереть цифру</button></div>', () => {
  digits = '';
  if (!get('.pick button')) {
    get('.pick').append(buttons([... '0123456789'], 'Добавь цифру справа', i => {
      if (!digits && i === 0) return say('С нуля трёхзначное число не начинается.');
      if (digits.includes(String(i))) return say('Цифра '+i+' уже занята. Выбери другую.');
      digits += i;
      draw();
    }));
    get('.undo').onclick = () => { digits = digits.slice(0,-1); draw(); };
  }
  draw();
});
function draw() {
  const pos = [...digits].findIndex((d,i) => d !== edge[i]);
  const row = value => [...value.padEnd(3,'·')].map((d,i) =>
    '<span class="tile '+(i === pos ? 'gold' : i < digits.length && (pos<0 || pos>i) ? 'blue' : '')+'">'+d+'</span>').join('');
  get('.ref').innerHTML = row(edge);
  get('.trial').innerHTML = row(digits);
  get('.undo').disabled = !digits;
  all('.pick button').forEach(b => b.disabled = digits.length === 3);
  if (!digits) return say('Сверху граница 463. Внизу собери свой номер слева направо.');
  if (pos === -1) return say(digits.length === 3 ? 'Получилось ровно 463. Нужно строго меньше.' : 'Пока цифры совпадают. Сравни следующую пару.');
  const less = digits[pos] < edge[pos];
  const reason = 'На месте '+(pos+1)+' имеем '+digits[pos]+(less?' < ':' > ')+edge[pos]+'. ';
  if (!less) return say(reason+'Номер уже больше 463. Попробуй стереть цифру.');
  if (digits.length < 3) return say(reason+'Номер точно меньше 463. Дополни его без повторов.');
  if (+digits[1] <= 6) return say(reason+'Граница соблюдена. А получится ли поставить в середину 7, 8 или 9?');
  say(reason+'Даже с '+digits[1]+' в середине '+digits+' меньше 463. Всё решила первая цифра.',true);
}
