setup('<div class="flour"></div><div class="math"></div>',reset);
get('.flour').append(buttons(['Хлеб','Хлеб','·','·','·','·','·'],'Семь равных частей всей муки',(i,b)=>{
  mark(b,b.ariaPressed!=='true');
  draw();
}));
reset();
function reset(){
  all('.flour button').forEach((b,i)=>{
    b.style.cssText='width:76px;height:58px;padding:2px';
    b.setAttribute('aria-label',i<2?'Хлеб, часть '+(i+1):'Мука на булочки, часть '+(i+1));
    if(i<2) { b.className='gold'; b.disabled=true; b.style.opacity='1'; }
    else mark(b,false);
  });
  draw();
}
function draw(){
  const chosen=all('.flour button').slice(2);
  chosen.forEach(b=>b.textContent=b.ariaPressed==='true'?'Булочки':'·');
  const n=chosen.filter(b=>b.ariaPressed==='true').length;
  get('.math').textContent=`Булочки · ${n}/5 остатка · ${n}/7 всей муки`;
  say(n===4?'Верно! Один кирпичик одновременно составляет пятую часть остатка и седьмую часть всей муки. Сколько кирпичиков ушло на всю выпечку?':
    n===5?'Так на булочки уйдёт весь остаток. Нажми ещё раз на один из кирпичиков, чтобы вернуть его.':
    n===0?'Нажимай на свободные кирпичики. Один и тот же кирпичик входит и в остаток, и во весь запас.':
    'Пока отмечено меньше 4/5 остатка. Сравни знаменатели двух дробей. Что они считают?',n===4);
}
