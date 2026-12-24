// Контур обозначает пробный набор, точки — его настоящий состав.
let change;
setup(`<svg role="img" aria-label="Фигурки в каждом виде наборов" viewBox="0 0 545 180">
  <g class="parts"></g>
  </svg><div class="notelet">В рамке — пробное число фигурок. Точки — настоящие фигурки.</div>
  <div class="math"></div>`,()=>{
  if(!change) change=slider('Фигурок в рамке',1,9,draw);
  change(1);
});
function draw(k){
  const labels=['Маленький','Средний','Большой'];
  get('.parts').innerHTML=[4,4,9].map((n,i)=>{
    const color=n===k?'#61cd9f':'#ffc367';
    return `<g transform="translate(0 ${31+i*59})">
      <text x="2" y="6" font-size="17">${labels[i]}</text>
      <rect x="125" y="-21" width="${k*37}" height="42" fill="#183856" stroke="#8fc5ff" rx="8"/>
      ${Array.from({length:Math.max(n,k)},(_,j)=>`<circle cx="${143.5+j*37}" cy="0" r="10" stroke="${j>=n?'#ffc367':'none'}" stroke-dasharray="4 3" fill="${j>=n?'none':j>=k?'#ffc367':'#a6d6ff'}"/>`).join('')}
      <text x="535" y="6" font-size="20" text-anchor="end" style="fill:${color}">${n>k?'+':n<k?'−':''}${Math.abs(n-k)}</text>
      </g>`;
  }).join('');
  const delta=96-19*k;
  get('.math').textContent=`96 − 19 · ${k} = ${delta<0?'−'+(-delta):delta}`;
  say(k===4?'Только большие наборы дают по 5 лишних фигурок. Сколько пятёрок в числе 20?':
    k===9?'Большие совпали, но теперь фигурок не хватает в двух видах. Попробуй совместить сразу два ряда.':
    k<4?'Во всех трёх видах есть лишние фигурки. Увеличь пробное число.':
    'В первых двух рядах рамка захватила пустые места, в третьем остались лишние фигурки. Сузь рамку.', k===4);
}
