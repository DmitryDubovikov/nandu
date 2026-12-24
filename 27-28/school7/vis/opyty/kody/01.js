// Один вопрос разбивает весь список. Дальше выбираем худшую из двух ветвей.
let cut, setCut;
function draw(n) {
  cut = n;
  const yes = 100 - n;
  get('.question').textContent = 'Число больше ' + n + '?';
  get('.left').setAttribute('width', 5 * n);
  get('.right').setAttribute('width', 5 * yes);
  get('.right').setAttribute('x', 10 + 5 * n);
  get('.no').textContent = '«Нет»  ·  ' + (n === 1 ? 'только 1' : 'от 1 до ' + n);
  get('.yes').textContent = '«Да»  ·  ' + (n === 99 ? 'только 100' : 'от ' + (n + 1) + ' до 100');
  get('.counts').textContent = n + ' + ' + yes + ' = 100';
  get('.chain').textContent = '';
  say('Удастся уложиться в семь вопросов при любом ответе?');
}
function check() {
  const path = [Math.max(cut, 100 - cut)];
  while (path[path.length - 1] > 1) path.push(Math.ceil(path[path.length - 1] / 2));
  get('.chain').textContent = path.join(' → ');
  const branch = cut === 50 ? 'Обе части равны.' : 'Больше чисел останется после «' + (cut > 50 ? 'нет' : 'да') + '».';
  const total = path.length;
  say(branch + ' Вместе с первым вопросом выйдет 1 + ' + (total - 1) + ' = ' + total +
      '. ' + (total <= 7 ? 'Семи вопросов хватит.' : 'После первого вопроса осталось больше 64 чисел.'), total <= 7);
}
setup(`
  <div class="math question"></div>
  <svg viewBox="0 0 520 78" aria-hidden="true" font-size="17">
    <rect class="left" x="10" y="10" width="250" height="20" fill="#b48cf2"/>
    <rect class="right" x="260" y="10" width="250" height="20" fill="#5ba8f5"/>
    <text class="no" x="10" y="60" fill="#c9acfb"/>
    <text class="yes" x="510" y="60" text-anchor="end" fill="#9accff"/>
  </svg>
  <div class="math counts"></div>
  <div class="row"><button type="button" class="test">Проверить худший случай</button></div>
  <div class="math chain"></div>`, () => {
    if (!setCut) setCut = slider('Граница', 1, 99, draw);
    setCut(50);
  });
get('.test').onclick = check;
