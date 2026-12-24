let setCurrent;
function render(flow) {
  const own = 8, displacement = own - flow;
  // Вверх по реке — вправо. И лодка, и плот стартовали от одной пристани.
  const x = km => 292 + 26 * km;
  const boat = x(displacement), raft = x(-flow);
  const water = flow === 0 ? 'Вода стоит' : '← Течение';
  const marker = displacement > 0 ? 'вверх' : 'вниз';
  const ticks = Array.from({length:19}, (_, i) =>
    `<path d="M${x(i-10)},179 v9" stroke="#b7c5d6"/>
     <text x="${x(i-10)}" y="208">${Math.abs(i-10)}</text>`).join('');
  get('svg').innerHTML = `<g font-size="16" text-anchor="middle">
    <rect x="8" y="40" width="516" height="130" fill="#15323f" rx="5"/>
    <text x="103" y="27" fill="#69dcec">${water}</text>
    <text x="292" y="27">Пристань</text>
    <text x="442" y="27">Вверх по реке →</text>
    <path d="M292,36 V179" stroke="#eda853" stroke-dasharray="4 5" stroke-width="2"/>
    <g transform="translate(${raft},60)"><text y="0" stroke="#15323f" stroke-width="5" paint-order="stroke" fill="#97e8ef">Плот</text>
      <rect x="-18" y="6" width="36" height="7" fill="#79cada"/></g>
    <g transform="translate(${boat},135)"><text fill="#87bfff" stroke="#15323f" stroke-width="5" paint-order="stroke">Лодка</text>
      <path d="M-20,6 H20 L10,17 H-16 Z" fill="#5ba8f5"/></g>
    <path d="M${raft},82 V110 M${raft},96 H${boat} M${boat},82 V110" stroke="#beddf6" stroke-width="1.8"/>
    <rect x="${raft+77}" y="84" width="54" height="24" fill="#15323f"/>
    <text x="${raft+104}" y="102">8 км</text>
    <path d="M32,179 H500" stroke="#b7c5d6"/>${ticks}
    <text x="266" y="236">Расстояние от пристани, км</text>
    </g>`;
  get('svg').setAttribute('aria-label', `За час плот снесло на ${flow} км. ` +
    (displacement ? `Лодка в ${Math.abs(displacement)} км от пристани ${marker} по реке.` : 'Лодка у пристани.'));
  const a = Math.max(own, flow), b = Math.min(own, flow);
  get('.math').textContent = `${a} − ${b} = ${a-b} км` + (displacement ? ` ${marker} по реке` : '');
  if (displacement === 0) say('Лодка на месте! За час вода снесла её ровно на столько, сколько лодка прошла своим ходом.');
  else if (displacement < 0) say('Течение сильнее. Теперь из пути плота вычитаем 8 км. Лодку несёт вниз по реке, хотя нос смотрит вверх.');
  else if (displacement === 3) say('Получилось! За час плот снесло на 5 км, а лодка оказалась на 8 км выше плота. Попробуй усилить течение.', true);
  else say('Через час между лодкой и плотом всегда 8 км. Подбери течение так, чтобы лодка оказалась на 3 км выше пристани.');
}
function reset() {
  if (!setCurrent) setCurrent = slider('Течение, км/ч', 0, 10, render);
  setCurrent(2);
}
setup(`<div class="notelet">Через час после старта от пристани</div>
  <svg viewBox="0 0 532 245" role="img"></svg><div class="math"></div>`, reset);
