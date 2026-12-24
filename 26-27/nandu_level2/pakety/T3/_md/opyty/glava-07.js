let days;
setup('<div class="days"></div><div class="notelet">Синим отмечены дни центрифуги. Золотым — закрытые для неё дни.</div>' +
  '<div class="math"></div>', () => {
  if (!get('.days button')) get('.days').append(buttons([1,2,3,4,5,6,7], 'Дни центрифуги', i => toggle(i+1)));
  for (const b of all('.days button')) b.style.width = '68px';
  days = [];
  draw();
});
function toggle(n) {
  if (days.includes(n)) days = days.filter(d => d !== n);
  else if (days.length === 3) return say('Три дня уже выбраны. Сними отметку с одного из них.');
  else days.push(n);
  days.sort((a,b) => a-b);
  draw();
}
function draw() {
  const clash = days.find(n => days.includes(n+1));
  const free = [];
  all('.days button').forEach((b,i) => {
    const n = i+1, active = days.includes(n), near = days.filter(d => Math.abs(n-d)===1);
    if (!active && !near.length) free.push(n);
    mark(b,active);
    b.classList.toggle('gold', !active && !!near.length);
    b.textContent = n+(active ? ' Ц' : near.length ? ' ×' : '');
    b.setAttribute('aria-label','День '+n+(active ? ', центрифуга' : near.length ? ', закрыт днями '+near.join(' и ') : ', свободен'));
  });
  get('.math').textContent = days.length ? 'Дни '+days.join(', ') : 'Выбрано 0 из 3';
  if (clash) return say('Дни '+clash+' и '+(clash+1)+' соседние. Сними одну из этих отметок.');
  if (days.length === 3) return say('Тройка подходит. Порядок нажатий не влияет на расписание центрифуги.',true);
  if (!days.length) return say('Выбери первый день для центрифуги.');
  const later = free.filter(d => d>days[days.length-1]);
  if (days.length === 2 && !free.length) return say('Эти два дня закрыли все остальные. Попробуй сдвинуть одну тренировку.');
  if (days.length === 2) return say(later.length ?
    'Если это первые две тренировки, вот варианты для третьей — ' + later.join(', ') + '.' :
    'Позже свободного дня для центрифуги нет. Сдвинь тренировку или попробуй вставить ещё одну раньше.');
  if (days[0]>3) return say('Если это первая тренировка, две следующие не поместятся. Проверь, где придётся поставить третью.');
  say('Для следующей тренировки выбери день из списка ' + later.join(', ') + '. Оставь место и для третьей.');
}
