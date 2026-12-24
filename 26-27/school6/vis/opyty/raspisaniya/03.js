const films = [['Сага о картошке',10,18],['Кот-сыщик',11,14],['Муха',13,15],['Пираты',14,17],
  ['Робот Вася',16,19],['Последний пельмень',17,20]];
const chosen = new Set();
const conflict = i => [...chosen].find(j => i !== j && films[i][1] < films[j][2] && films[j][1] < films[i][2]);
const choose = buttons(films.map(f=>f[0]),'Добавить или убрать фильм', i => {
  if (chosen.has(i)) chosen.delete(i);
  else {
    const j = conflict(i);
    if (j !== undefined) {
      const [a,s,t] = films[i], [b,u,v] = films[j];
      say(`«${a}» и «${b}» идут одновременно с ${Math.max(s,u)} до ${Math.min(t,v)}. Освободи это время или выбери другой сеанс.`);
      return;
    }
    chosen.add(i);
  }
  draw();
});
function draw() {
  const x = h=>27+(h-10)*50;
  let chart = '', hours = 0;
  for (let h=10; h<=20; h++) chart += `<path d="M${x(h)} 3v200" stroke="#34465a"/>
    <text x="${x(h)}" y="222" fill="#b6c6d6" text-anchor="middle">${h}</text>`;
  films.forEach(([title,s,t],i)=>{
    const inside = chosen.has(i), clash = conflict(i)!==undefined, b=choose.children[i];
    mark(b,inside);
    if (inside) hours += t-s;
    b.setAttribute('aria-label', `${title}, с ${s} до ${t}${clash?', пересечение':''}`);
    const color = inside?'#5fd38d':clash?'#71829a':'#78bdff';
    const y = 7+i*33;
    chart += `<rect x="${x(s)}" y="${y}" width="${50*(t-s)}" height="27" rx="4"
      fill="${color}" fill-opacity="${inside ? .32 : clash ? .06 : .16}" stroke="${color}" ${clash?'stroke-dasharray="4 3"':''}/>
      <text x="${x((s+t)/2)}" y="${y+19}" text-anchor="middle" fill="${clash?'#a5b3c3':'#e8eef6'}">${inside?'✓ ':''}${i===5?'Пельмень':title}</text>`;
  });
  get('svg').innerHTML=chart;
  get('.math').textContent=`Фильмов в программе: ${chosen.size}. В кино: ${hours} ч.`;
  const more = films.some((f,i)=> !chosen.has(i) && conflict(i)===undefined);
  say(chosen.size===3 ? 'Три сеанса подряд! Когда один кончается, следующий уже начинается.' :
    chosen.has(2) ? 'После «Мухи» останутся «Робот Вася» и «Пельмень». Проверь, можно ли взять оба.' :
    more?'Выбери сеанс. Пунктиром отмечены фильмы, которые пересекаются с выбранными.' :
    'В этой программе места больше нет. Убери один фильм и проверь, удастся ли поставить вместо него два.',chosen.size===3);
}
setup('<div class="controls"></div><svg viewBox="0 0 555 230" role="img" font-size="16" aria-label="Сеансы с 10 до 20 часов"></svg><div class="math"></div>',()=>{
  chosen.clear();
  draw();
});
get('.controls').append(choose);
