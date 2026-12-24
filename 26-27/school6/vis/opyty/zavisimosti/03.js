const days = ['ср', 'чт', 'пт', 'сб', 'вс', 'пн', 'вт'];
const full = ['среда', 'четверг', 'пятница', 'суббота', 'воскресенье', 'понедельник', 'вторник'];
let setNumber;
const weeks = buttons(['− 7 дней', '+ 7 дней'], 'Шаг в неделю', i => {
  setNumber(get('input').valueAsNumber + (i ? 7 : -7));
});
function draw(n) {
  weeks.firstChild.disabled = n <= 7;
  weeks.lastChild.disabled = n > 105;
  const dayWord = n % 100 >= 11 && n % 100 <= 14 ? 'дней' :
    n % 10 === 1 ? 'день' : [2, 3, 4].includes(n % 10) ? 'дня' : 'дней';
  const row = (steps, title, c) => {
    const r = steps % 7, q = Math.floor(steps / 7);
    return `<div style="text-align:center;margin-top:20px"><b>${title}</b> · ${full[r]}</div>
      <div class="row">${days.map((day,i) => `<span class="tile ${i === r ? c : ''}">${day}</span>`).join('')}</div>
      <div class="math">${steps === n ? '' : n + ' − 1 = '}${steps} = 7 · ${q} + ${r}</div>`;
  };
  get('.cal').innerHTML = row(n, 'Через ' + n + ' ' + dayWord, 'blue') + row(n - 1, n + '-й день, если сегодня первый', 'gold');
  say(n === 1 ? 'До первого дня идти не надо. А через один день будет завтра.' :
    'Верхний календарь считает прошедшие дни. В нижнем среда уже заняла первое место, так что шагов на один меньше.');
}
setup('<div class="weeks"></div><div class="cal"></div>', () => {
  get('.weeks').replaceChildren(weeks);
  if (!setNumber) setNumber = slider('Число', 1, 112, draw);
  setNumber(7);
});
