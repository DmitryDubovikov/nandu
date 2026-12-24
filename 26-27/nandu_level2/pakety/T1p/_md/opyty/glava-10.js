let change;
const rows=[['Антон',4,22,'#5ba8f5'],['Борис',5,3,'#5fd38d'],['Виктор',3,45,'#b48cf2']];
const strips=rows.map(([name,k,m,color],i)=>
  `<g transform="translate(82,${23+66*i})">
    <text x="-10" y="6" font-size="16" text-anchor="end">${name}</text>
    <rect width="0" y="-15" height="30" fill="${color}" fill-opacity=".3" stroke="${color}"/>
    <path stroke="${color}" fill="none"/>
    <rect width="${m*3.5}" y="-15" height="30" fill="#f0a83c" fill-opacity=".3" stroke="#f0a83c"/>
    <text y="37" font-size="16"></text>
   </g>`).join('');
setup(`<div class="notelet">В каждом кирпичике по одной восьмой рулона. Золотом отмечены добавки в метрах.</div>
  <svg viewBox="0 0 524 202" role="img" aria-label="Расход провода в метрах">
    ${strips}<path class="guide" d="M0 2V172" stroke="#5fd38d" stroke-width="1.5" stroke-dasharray="4 3"/>
  </svg><div class="math"></div>`,()=>{
    if (!change) change=slider('Одна восьмая рулона, м',17,23,draw);
    change(17);
  });
function draw(x) {
  const values=rows.map(([name,k,m],i)=>{
    const g=all('svg g')[i], w=3.5*x, total=k*x+m;
    const [part,extra]=g.querySelectorAll('rect');
    part.setAttribute('width',k*w);
    extra.setAttribute('x',k*w);
    g.querySelector('path').setAttribute('d',Array.from({length:k-1},(_,j)=>`M${(j+1)*w} -15v30`).join(''));
    g.lastElementChild.textContent=`${k} · ${x} + ${m} = ${total} м`;
    return total;
  });
  const [a,b,v]=values;
  get('.guide').setAttribute('transform','translate('+(82+b*3.5)+',0)');
  const sign=(p,q)=>p<q?'<':p===q?'=':'>';
  get('.math').textContent=`${a} ${sign(a,b)} ${b} ${sign(b,v)} ${v}`;
  say(a===b?'Антон и Борис сравнялись. Это граница. Что изменится при увеличении на один метр?':
      b===v?'Борис и Виктор сравнялись. Условие требует строгого неравенства. Проверь соседние значения.':
      a>b?'Антон потратил больше Бориса. Увеличь одну восьмую на метр и посмотри, как изменится разница.':
      b>v?'Борис обогнал Виктора. На сколько изменится разница при шаге назад?':
      'Оба сравнения верны! Проверь соседей. Почему при каждом шаге расход Бориса растёт быстрее обоих других расходов?',a<b&&b<v);
}
