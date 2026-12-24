function draw() {
  let sum = 0;
  const yours = [], other = [];
  all('.row button').forEach((b,i) => {
    const on = b.ariaPressed === 'true';
    if (on) sum += i+1;
    (on ? yours : other).push(i+1);
    b.classList.toggle('gold', on);
    b.setAttribute('aria-label','Карточка '+(i+1)+', у '+(on?'Тимура':'Сони'));
  });
  get('.math').textContent = yours.length ? 'Тимур · '+yours.join(' + ')+' = '+sum : 'У Тимура пока нет карточек';
  get('.notelet').textContent = other.length ? 'У Сони карточки '+other.join(', ')+'. Сумма '+(78-sum)+'.' : 'У Сони нет карточек. Сумма 0.';
  say(sum===13 ? 'Получилось! Теперь верни карточки Тимура и набери 13 иначе. Изменится ли набор Сони?' :
    'Нажми на карточку, чтобы передать её другому игроку. Золотые у Тимура, остальные у Сони.', sum===13);
}
function reset() {
  all('.row button').forEach(b=>mark(b,false));
  draw();
}
setup('<div class="math"></div><div class="notelet"></div>',reset);
lab.prepend(buttons(Array.from({length:12},(_,i)=>i+1),'Карточки',(_,b)=>{
  mark(b,b.ariaPressed!=='true'); draw();
}));
reset();
