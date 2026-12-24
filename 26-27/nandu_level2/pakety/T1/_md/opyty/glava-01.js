// Один ход уменьшает стоимость каждого букета на одну и ту же цену.
let removed;
const flowers = [
  '<circle r="10" fill="#ff8b92"/><path d="M-5 3C-8 -6 6 -9 5 0S-5 0 1 -2" fill="none" stroke="#933d56" stroke-width="2"/>',
  '<path d="M-10 -9L-4 -4L0 -11L4 -4L10 -9V0Q9 10 0 10Q-9 10 -10 0Z" fill="#ffbf67"/>',
  Array.from({length:8},(_,i)=>`<ellipse cy="-7" rx="3" ry="5" fill="#ecf4fd" transform="rotate(${i*45})"/>`).join('') +
  '<circle r="5" fill="#f5b536"/>'
];
const controls = buttons(['Снять по розе','Снять по тюльпану','Снять по ромашке'],'Убрать из обоих букетов',i=>{
  ++removed[i];
  draw();
});
setup(`<svg viewBox="0 0 500 145" role="img" aria-label="Цветы в двух букетах">
  <text x="6" y="38">Букет 1</text><text x="6" y="110">Букет 2</text>
  <g class="buds"></g></svg><div class="math"></div>`,()=>{
  get('.math').before(controls);
  removed=[0,0,0];
  draw();
});
function draw(){
  const initial=[2,3,1];
  let markup='';
  initial.forEach((n,i)=>{
    controls.children[i].disabled=removed[i]===n;
    for(let row=0;row<2;row++){
      const count=n+(i===2 && row ? 3 : 0);
      for(let j=0;j<count;j++){
        const active=j>=removed[i];
        markup+=`<g transform="translate(${[104,199,335][i]+j*40},${row*72+26})" opacity="${active?1:.15}">
          <path d="M0 7V29M0 23Q-10 22 -10 15Q0 15 0 23" stroke="#60c696" fill="#60c696" stroke-width="2"/>
          ${flowers[i]}</g>`;
      }
    }
  });
  get('.buds').innerHTML=markup;
  const first=initial.map((n,i)=>n-removed[i]);
  const count=first.reduce((a,b)=>a+b);
  const formula=extra=>first.map((n,i)=>{
    const k=n+(i===2?extra:0);
    return k ? (k===1?'':k)+['r','t','d'][i] : '';
  }).filter(Boolean).join(' + ')||'0';
  get('.math').textContent=`(${formula(3)}) − (${formula(0)}) = 210 − 165`;
  say(count===6?'Букет 2 дороже. Выбери цветок, который есть в обоих букетах.':
    count?'Обе цены уменьшились поровну. Разница по-прежнему равна 45 песо.':
    'В первом букете ничего не осталось. Во втором три ромашки. Значит, 3d = 45.', !count);
}
