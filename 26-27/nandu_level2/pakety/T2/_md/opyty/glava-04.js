let lift;
setup(`<svg role="img" aria-label="Сравнение пути по ступенькам с обходом через M" viewBox="0 0 504 300">
  <path d="M52 30V270H452" fill="none" stroke="#7a8da4" stroke-width="2"/>
  <path d="M52 30H452V270" fill="none" stroke="#9eb1c8" stroke-dasharray="6 5" stroke-width="2"/>
  <g class="steps"></g>
  <g text-anchor="middle" font-size="16">
    <text x="34" y="33">H</text><text x="472" y="33">M</text>
    <text x="472" y="276">B</text><text x="252" y="22">10</text><text x="474" y="156">6</text>
  </g></svg>
  <div class="notelet">Влево — синим, вверх — зелёным, вниз — оранжевым. Длины в сантиметрах.</div>
  <div class="math"></div>`, () => {
    if (!lift) lift = slider('Высота средней ступеньки, см',1,5,n => draw(n,true));
    lift(4);
    draw(4,false);
});
function draw(n,changed) {
  const y = 270 - 40*n, down = n < 2, rise = Math.abs(n-2), distance = 2 + rise + 6-n;
  get('.steps').innerHTML = `<g stroke-width="5" fill="none" stroke-linecap="round">
    <path d="M452 190H332 M332 ${y}H172 M172 30H52" stroke="#5ba8f5"/>
    <path d="M452 270V190 M172 ${y}V30" stroke="#5fd38d"/>
    <path d="M332 190V${y}" stroke="${down ? '#f0a83c' : '#5fd38d'}"/>
    </g><g text-anchor="middle" font-size="16">
      <text x="435" y="236">2</text><text x="156" y="${(30+y)/2+5}">${6-n}</text>
      <text x="349" y="${(190+y)/2+5}">${rise || ''}</text>
    </g>`;
  get('.math').textContent = changed ? 'По ступенькам 10 + 2 + ' + rise + ' + ' + (6-n) + ' = ' + (10+distance) + ' см' :
    'Через M 6 + 10 = 16 см';
  if (!changed) say('Передвинь среднюю ступеньку. Следи за вертикальными отрезками.');
  else if (down) say('Спустились на 1 см и прошли лишний сантиметр вверх. Путь стал на 2 см длиннее, чем через M.',true);
  else say((n===2 ? 'Две ступеньки слились. ' : '') + 'По горизонтали 10 см, вверх 6 см. Это те же 16 см, что через M. Попробуй опустить ступеньку ниже.');
}
