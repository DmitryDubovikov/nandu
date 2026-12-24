const days = ['Понедельник', 'Вторник', 'Среда'];
const questions = ['Комната убрана', 'Мороженое куплено'];
let week, broken;
function draw() {
  const mistakes = [];
  week.forEach(([clean, ice], i) => {
    const row = get('.day' + i);
    const result = row.querySelector('strong');
    [clean, ice].forEach((v, j) => {
      const b = row.querySelectorAll('button')[j];
      mark(b, v);
      b.textContent = questions[j] + (v ? ' — да' : ' — нет');
    });
    const fail = clean && !ice;
    if (fail) mistakes.push(i);
    result.textContent = fail ? 'Нарушено' : 'Не нарушено';
    result.style.color = fail ? 'var(--red)' : 'var(--green)';
  });
  const count = new Set(week.map(day => day.join())).size;
  if (broken !== null && !mistakes.length) {
    const fixed = !week[broken][0] && !week[broken][1];
    say(fixed ? 'Получилось! Комнату не убрали. На этот случай обещание ничего не требовало.' :
      'Обещание теперь сдержано, но мороженое пришлось купить. Попробуй исправить нарушение другим способом.', fixed);
    broken = null;
  } else if (mistakes.length === 1 && count === 3) {
    broken = mistakes[0];
    say('Три разных дня и одно нарушение! Как изменить этот день, чтобы обещание осталось в силе, даже если мороженое не купили?', true);
  } else {
    broken = null;
    const note = mistakes.length ? 'Нарушение есть только там, где комнату убрали, а мороженое не купили.' :
      'Пока обещание ни разу не нарушено.';
    say(note + (count < 3 ? ' Сделай так, чтобы ни одна пара ответов не повторялась.' :
      ' Добейся ровно одного нарушения.'));
  }
}
setup('<div class="notelet">«Если ты уберёшь комнату, я куплю мороженое». Нажимай на кнопки, чтобы менять ответы.</div>' +
  days.map((day, i) => '<div class="day' + i + '" role="group" aria-label="' + day + '">' +
    '<div class="row"><b>' + day + '</b><strong></strong></div>' +
    '<div class="row"><button type="button"></button><button type="button"></button></div></div>').join(''), () => {
    week = days.map(() => [false, false]);
    broken = null;
    draw();
  });
all('button:not(.reset)').forEach((b, i) => {
  b.onclick = () => {
    const day = week[Math.floor(i / 2)];
    day[i % 2] = !day[i % 2];
    draw();
  };
});
