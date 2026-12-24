const dishes = [3,3,2,2,2];
let owner;
function draw() {
  let chart = '', totals = [0,0];
  for (let cook=0; cook<2; cook++) {
    const row = get('.cook'+cook), y = 20+57*cook;
    row.replaceChildren();
    const label = document.createElement('b');
    label.textContent = cook===0?'Первый повар':'Второй повар';
    row.append(label);
    chart += `<text x="48" y="${y+22}" text-anchor="end">${cook+1}-й</text>`;
    dishes.forEach((d,i)=>{
      if (owner[i]!==cook) return;
      const b=document.createElement('button');
      b.type='button';
      b.textContent=d+' ч';
      b.className=d===3?'gold':'blue';
      b.dataset.dish=i;
      b.setAttribute('aria-label',`Блюдо № ${i+1}, ${d} ч. Передать повару № ${2-cook}`);
      b.onclick=()=>{
        owner[i]=1-cook;
        draw();
        get('[data-dish="'+i+'"]').focus({preventScroll:true});
      };
      row.append(b);
      const x = 61+36*totals[cook], color=d===3?'#ffc367':'#78bdff';
      chart+=`<rect x="${x}" y="${y}" width="${d*36-2}" height="32" rx="4" fill="${color}" fill-opacity=".26" stroke="${color}"/>
        <text x="${x+d*18}" y="${y+22}" text-anchor="middle">${d}</text>`;
      totals[cook] += d;
    });
    if (!totals[cook]) row.append('пока без работы');
    chart+=`<text x="509" y="${y+22}">${totals[cook]} ч</text>`;
  }
  chart+='<path d="M276 5V26M276 46V83M276 103V123" stroke="#5fd38d" stroke-width="2" stroke-dasharray="5 4"/>' +
    '<text x="276" y="142" fill="#5fd38d" text-anchor="middle">6 часов</text>';
  get('svg').innerHTML=chart;
  const time = Math.max(...totals);
  get('.math').textContent = 'Время до обеда: '+time+' ч.';
  say(time===6 ? 'Поровну! На двоих 12 часов работы. Быстрее чем за 6 часов не справиться.' :
    `Один занят дольше другого на ${Math.abs(totals[0]-totals[1])} ч. Как уравнять время работы?`,time===6);
}
setup('<div class="row cook0"></div><div class="row cook1"></div>' +
  '<svg viewBox="0 0 555 150" font-size="17" role="img" aria-label="Занятость каждого повара по часам"></svg><div class="math"></div>',()=>{
  owner=[0,1,0,1,0];
  draw();
});
