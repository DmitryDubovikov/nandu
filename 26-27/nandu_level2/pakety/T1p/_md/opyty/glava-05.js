const groups = ['Большие','Маленькие','Чёрные','Рыжие'];
let selected, answers;
setup(`<div class="questions"></div>
  <svg viewBox="0 0 450 154" role="img" aria-label="Собаки по размеру и окрасу">
    <g text-anchor="middle" font-size="16"><text x="201" y="20">чёрные</text><text x="359" y="20">рыжие</text>
    <text x="58" y="64">большие</text><text x="58" y="122">маленькие</text></g>
    <path d="M122 30H438V146H122ZM280 30V146M122 88H438" stroke="#59728a" fill="none"/>
    <rect class="focus" rx="4" fill-opacity=".18" stroke-width="2"/>
    <text x="201" y="66" text-anchor="middle" font-size="21" font-weight="700">12</text>
    <text class="part" x="359" y="66" text-anchor="middle" font-size="18"></text>
  </svg>
  <div class="choices"></div>
  <div class="math"></div>`, reset);
get('.questions').append(buttons(['2/3 — рыжие','3/5 — большие'],'Выбери долю',i => { selected=i; draw(); }));
get('.choices').append(buttons(groups,'Кого приняли за целое?',i => { answers[selected]=i; draw(); }));
reset();
function reset() {
  selected = 0;
  answers = [-1,-1];
  draw();
}
function draw() {
  const a = answers[selected], right = selected===0 ? 0 : 2;
  const done = answers[0]===0 && answers[1]===2;
  all('.questions button').forEach((b,i) => mark(b,i===selected));
  all('.choices button').forEach((b,i) => mark(b,i===a));
  const box = get('.focus');
  const color = a===right ? (selected===0 ? '#5fd38d' : '#5ba8f5') : '#f0a83c';
  const attrs = {x:a===3?280:122,y:a===1?88:30,width:a<2?316:158,height:a<2?58:116,stroke:color,fill:color,opacity:a===-1?0:1};
  for (const [key,v] of Object.entries(attrs)) box.setAttribute(key,v);
  get('.part').textContent = a===0 && selected===0 ? '2/3 строки' : '';
  get('.math').textContent = a===right ? (selected===0 ? '12 = (1 − 2/3) · N(больших)' : '12 = 3/5 · N(чёрных)') : '';
  say(done ? 'Верно! Одни и те же 12 собак составляют треть всех больших и три пятых всех чёрных. Сравни оба равенства, переключая доли.' :
      a===-1 ? 'Кого приняли за целое в условии про ' + (selected===0?'2/3?':'3/5?') :
      a!==right ? (selected===0?'Среди каких собак считают долю рыжих? Прочитай слова сразу после 2/3.':'Нам нужна группа, в которой считают долю больших. Прочитай слова сразу после 3/5.') :
      (selected===0?'Да, рыжие занимают 2/3 всей строки больших. Теперь выбери долю 3/5 вверху.':'Да, большие занимают 3/5 столбца чёрных. Теперь выбери долю 2/3 вверху.'),done);
}
