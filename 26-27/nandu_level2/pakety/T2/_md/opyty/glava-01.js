let divide;
setup(`<svg viewBox="0 0 540 192" role="img" aria-label="Один кирпич для отрезков AB, AM и BC">
  <g font-size="17" text-anchor="middle">
    <text x="30" y="32">A</text><text x="510" y="32">B</text>
    <text x="390" y="32">M</text>
    <text x="30" y="177">B</text><text x="190" y="177">Q</text>
    <text x="350" y="177">C</text>
    <rect x="30" y="47" width="360" height="24" fill="#335c87"/>
    <rect x="390" y="47" width="120" height="24" fill="#725330"/>
    <rect x="30" y="117" width="320" height="24" fill="#335c87"/>
    <text x="211" y="65">AM</text><text x="450" y="65">MB</text>
    <text x="110" y="135">BQ</text><text x="270" y="135">QC</text>
    <g class="ticks"></g><g class="ends"></g>
  </g></svg>
  <div class="notelet">Для сравнения отрезок BC повернули и положили под AB. Шаг делений везде одинаковый.</div>`, () => {
    if (!divide) divide = slider('Кирпичей в AB', 1, 24, draw);
    divide(1);
});
function draw(n) {
  let ticks = '';
  for (let i = 0; i <= n; i++) {
    const x = 30 + 480 * i / n;
    ticks += `<path d="M${x} 73v12 M${x} 103v12" stroke="#e8eef6" stroke-width="2"/>`;
  }
  get('.ticks').innerHTML = ticks;
  const m = n % 4 === 0, c = n % 3 === 0;
  get('.ends').innerHTML = [[390,39,73,m],[190,117,157,c],[350,117,157,c]].map(([x,y,end,hit]) =>
    `<path d="M${x} ${y}V${end}" stroke="${hit ? '#5fd38d' : '#f0a83c'}" stroke-width="4"/>`).join('');
  if (m && c) {
    say('Совпало! В MB ' + n/4 + ', в BQ ' + n/3 + ', в BC ' + 2*n/3 + ' кирпичей. ' +
      (n === 12 ? 'А если взять кирпич вдвое короче?' : 'А если взять кирпич вдвое длиннее?'), true);
  } else if (m) say('Точка M на делении, а C между делениями. Проверь делимость на 3.');
  else if (c) say('Q и C на делениях. Для M нужно разделить AB ещё и на четыре равные части.');
  else say(n === 1 ? 'Попробуй сперва попасть делением в M. Сколько раз MB помещается в AB?' :
    'Ни M, ни C пока не на делении. Увеличь или уменьши число кирпичей.');
}
