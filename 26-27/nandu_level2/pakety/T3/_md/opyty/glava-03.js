const cases = [['КСЖ','ЖСК'], ['ККС','КСК'], ['ККК','ККК']];
let sample, turns;
setup('<div class="cases"></div><svg viewBox="0 0 480 200" role="img" aria-label="Два значка, запись по часовой стрелке"></svg>' +
  '<div class="turn"></div><div class="math"></div>', () => {
  if (!get('.cases button')) {
    get('.cases').append(buttons(['Три цвета','Два цвета','Один цвет'], 'Пара значков', i => start(i)));
    get('.turn').append(buttons(['Повернуть левый на 120° ↻'], 'Поворот', () => { turns++; draw(); }));
  }
  start(0);
});
function start(i) {
  sample = i;
  turns = 0;
  all('.cases button').forEach((b,j) => mark(b,i===j));
  draw();
}
function triangle(word, x) {
  const color = {'К':'#ee8487','С':'#64b5ff','Ж':'#f2d04b'};
  return '<g transform="translate('+x+' 0)"><path d="M0 7L86 156H-86Z" fill="#192b40" stroke="#bbcad9" stroke-width="2"/>' +
    [[0,46],[52,136],[-52,136]].map(([cx,cy],j) =>
      '<circle cx="'+cx+'" cy="'+cy+'" r="18" fill="'+color[word[j]]+'"/>' +
      '<text x="'+cx+'" y="'+(cy+6)+'" text-anchor="middle" style="fill:#132032;font-size:18px;font-weight:bold">'+word[j]+'</text>').join('') +
    '<text y="188" text-anchor="middle" font-size="18">'+word.split('').join(' · ')+'</text></g>';
}
function draw() {
  const [word,target] = cases[sample], k = turns%3;
  const rotate = n => word.slice(3-n)+word.slice(0,3-n);
  const left = rotate(k);
  const seen = Array.from({length:Math.min(3,turns)+1}, (_,n) => rotate(n%3));
  get('svg').innerHTML = triangle(left,116)+triangle(target,364);
  get('.math').textContent = 'Слева   ' + seen.join(' → ') + (turns > 3 ? ' → … → '+left : '');
  if (!turns) return say('Сверь цвета углов. Какой цвет окажется наверху после поворота?');
  if (sample === 2) return say('Положение углов сменилось, а запись всё та же. У этого значка одна запись.', true);
  if (left === target) return say('Совпали! Чтобы получить второй значок, хватило поворота.',true);
  if (turns >= 2 && sample === 0) return say('Проверены все три начала. Совпадения нет. Поворот сохраняет порядок цветов по кругу.',true);
  say('Сейчас значки не совпадают. ' + (seen.includes(target) ? 'Совпадение уже было. Попробуй вернуть его.' : 'Попробуй ещё один поворот.'));
}
