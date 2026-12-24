const odd = [1,3,5], found = new Set();
let digits, last;
function draw() {
  all('.wheels button').forEach((b, i) => {
    b.textContent = digits[i] + ' ↻';
    b.setAttribute('aria-label', 'Колёсико ' + (i+1) + ', цифра ' + digits[i] + '. Сменить цифру');
  });
  all('.ends button').forEach((b,i) => {
    mark(b, last === i+1);
    b.classList.toggle('gold', found.has(i+1));
  });
  const sum = digits.reduce((a,b) => a+b);
  const total = sum + last;
  get('.math').textContent = digits.join(' + ') + ' + ' + (last || '?') + ' = ' +
    (last ? total : sum + ' + ?');
  if (!last) return say('Сумма первых трёх цифр ' + sum + ', остаток при делении на 3 равен ' + sum%3 + '. Выбери последнюю цифру.');
  if (total%3) return say(total + ' = 3 · ' + Math.floor(total/3) + ' + ' + total%3 + '. Остаток не ноль. Попробуй другую цифру.');
  if (found.size === 1) return say('Код ' + digits.join('') + last + ' подходит. Теперь найди ' +
    (last%2 ? 'чётное' : 'нечётное') + ' окончание.',true);
  const pair = [...found].sort();
  say('Подходят ' + pair.join(' и ') + '. Обе цифры дают остаток ' + pair[0]%3 +
    ' при делении на 3. Измени начало кода.', true);
}
setup('<div class="wheels"></div><div class="math"></div><div class="ends"></div>' +
      '<div class="notelet">Сверху меняй первые три цифры. Снизу выбирай последнюю.</div>', () => {
  digits=[1,1,5]; last=0; found.clear();
  get('.wheels').replaceChildren(buttons(digits, 'Первые три колёсика', i => {
    digits[i] = odd[(odd.indexOf(digits[i])+1)%3]; last=0; found.clear(); draw();
  }));
  get('.ends').replaceChildren(buttons([1,2,3,4,5,6],'Последнее колёсико',i => {
    last=i+1;
    if ((digits.reduce((a,b)=>a+b)+last)%3===0) found.add(last);
    draw();
  }));
  draw();
});
