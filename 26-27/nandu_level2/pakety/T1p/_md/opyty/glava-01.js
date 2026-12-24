let g, n;
const cells = Array.from({length:15}, (_,i) =>
  `<g transform="translate(${i*36+5},4)"><rect width="33" height="42" rx="3" fill-opacity=".23"/><text x="16.5" y="27" text-anchor="middle"></text></g>`).join('');
const controls = ['Гуппи','Неоны'].map(s =>
  `<div class="row"><button type="button" aria-label="${s} — убрать кирпичик">−</button>
  <b style="min-width:144px;text-align:center"></b>
  <button type="button" aria-label="${s} — добавить кирпичик">+</button></div>`).join('');
setup(`<svg viewBox="0 0 547 52" role="img" aria-label="Рыбки аквариума">${cells}</svg>${controls}
  <div class="math"></div>`, () => {
  g = n = 0;
  all('.row button').forEach((b,i) => {
    b.onclick = () => {
      if (i < 2) g += i ? 1 : -1;
      else n += i === 3 ? 1 : -1;
      draw();
    };
  });
  draw();
});
function draw() {
  const free = 15-g-n, done = g===5 && n===6;
  all('svg g').forEach((group,i) => {
    const k = i<g ? 0 : i<g+n ? 1 : done ? 2 : 3;
    const color = ['#5ba8f5','#5fd38d','#f0a83c','#59728a'][k];
    group.firstChild.setAttribute('stroke',color);
    group.firstChild.setAttribute('fill',color);
    group.lastChild.textContent = ['Г','Н','С',''][k];
  });
  all('b')[0].textContent = 'Гуппи  ' + g + '/15';
  all('b')[1].textContent = 'Неоны  ' + n + '/15';
  all('.row button').forEach((b,i) => b.disabled = [!g,!free,!n,!free][i]);
  get('.math').textContent = `15 − ${g} − ${n} = ${free}`;
  say(done ? 'Верно! 5/15 и 6/15 вместе занимают 11/15 полосы. На 16 сомиков осталось четыре кирпичика. Сколько рыбок в одном?' :
    g===0 && n===0 ? 'Кнопками «+» и «−» выдели кирпичики для каждого вида.' :
    g!==5 ? `Гуппи занимают ${g<5?'меньше':'больше'} трети. Для трёх таких групп нужно ${3*g} кирпичиков. Сравни с длиной полосы.` :
    `Гуппи занимают ровно треть. У неонов пока ${n<6?'меньше':'больше'} двух пятых. Раздели 15 на пять и возьми две такие части.`, done);
}
