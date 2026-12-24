let change;
setup(`<svg viewBox="0 0 570 150" role="img" aria-label="Синий отрезок для двузначного удвоенного числа, зелёный для трёхзначного утроенного">
  <rect x="167.53" y="15" width="85.95" height="95" fill="#f0a83c" opacity=".14"/>
  <rect x="30" y="24" width="223.48" height="30" rx="5" fill="#204265" stroke="#5ba8f5"/>
  <rect x="167.53" y="65" width="372.47" height="30" rx="5" fill="#1a4735" stroke="#5fd38d"/>
  <text x="65" y="45">2A двузначное</text><text x="270" y="86">3A трёхзначное</text>
  <path d="M30 113H540" stroke="#b6c6d6"/>
  <g text-anchor="middle"><text x="30" y="137">10</text><text x="167.53" y="137">34</text>
    <text x="253.48" y="137">49</text><text x="540" y="137">99</text></g>
  <g class="pointer"><path d="M0 6V22M0 56V63M0 97V115" stroke="#ffc367" stroke-width="2"/><circle cy="113" r="5" fill="#ffc367"/></g>
</svg><div class="math"></div><div class="jumps"></div>`,()=>{
  if(!change){
    change=slider('Число A',10,99,draw);
    const values=[33,34,49,50];
    get('.jumps').append(buttons(values,'Пограничные значения',i=>change(values[i])));
  }
  change(33);
});
function draw(n){
  get('.pointer').style.transform='translateX('+(30+510*(n-10)/89)+'px)';
  const sum=Math.floor(n/10)+n%10;
  get('.math').textContent='2A = '+(2*n)+'    ·    3A = '+(3*n)+'    ·    сумма цифр A = '+sum;
  const ok=3*n>=100&&2*n<100;
  say(!ok ? (3*n<100?'У 3A пока две цифры.':'У 2A уже три цифры.') :
    sum===9?'Подходят и длины, и сумма цифр. Приз!':'Обе длины подходят. Для приза нужна ещё сумма цифр 9.',ok&&sum===9);
}
