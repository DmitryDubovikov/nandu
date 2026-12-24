let route;
const X=x=>x*44, Y=y=>302-y*44;
const site=(x,y)=>x===3&&(y===2||y===3);
const crossing=([x,y],[u,v])=>v>y&&(x<=2&&y===3||x>=4&&y===1);
function drawRoute() {
  let grid='', word='', gate='';
  const label=(x,y,s)=>'<text x="'+X(x)+'" y="'+(Y(y)+5)+'" font-size="15" text-anchor="middle">'+s+'</text>';
  for(let x=1;x<=5;x++){
    grid+=label(x,.17,x);
    for(let y=1;y<=6;y++){
      if(x===1) grid+=label(.18,y,y);
      grid+='<rect x="'+(X(x)-22)+'" y="'+(Y(y)-22)+'" width="44" height="44" stroke="#a6b9ce" fill="'+
        (site(x,y)?'#475869':'#152438')+'"/>';
      if(site(x,y)) grid+=label(x,y,'×');
    }
  }
  const [u,v]=route[route.length-1];
  route.slice(1).forEach(([x,y],i)=>{
    const from=route[i], hit=crossing(from,[x,y]);
    if(hit) gate='('+from.join(', ')+')';
    word+=y>from[1]?'В':'П';
    grid+='<line x1="'+X(from[0])+'" y1="'+Y(from[1])+'" x2="'+X(x)+'" y2="'+Y(y)+
      '" stroke="'+(hit?'#ffc367':'#57c5a2')+'" stroke-width="5" stroke-linecap="round"/>';
  });
  get('svg').innerHTML=grid+'<circle cx="'+X(u)+'" cy="'+Y(v)+'" r="8" fill="#9fd1ff"/>'+
    label(0.71,1.26,'S')+label(5.29,6.26,'D');
  get('.math').textContent='Ходов ' + word.length + (word ? ' · '+word : '');
  const done=u===5&&v===6;
  say((done?'Курьер в D. ':'')+(gate?'Золотой шаг — подъём из '+gate+'. До него и после него путь можно считать отдельно.':
    'Курьер в ('+u+', '+v+'). Попробуй обойти стройку слева или снизу.'),done);
}
function step(i) {
  const [u,v]=route[route.length-1];
  const x=u+(i===0), y=v+(i===1);
  if(i===2) {
    if(route.length===1) return say('Курьер ещё на старте.');
    route.pop();
  } else if (x>5||y>6) return say('Здесь край плана. Отмени шаг или выбери другое направление.');
  else if(site(x,y)) return say('В клетке ('+x+', '+y+') стройка. Ход не сделан. Попробуй другое направление.');
  else route.push([x,y]);
  drawRoute();
}
setup('<svg style="max-width:260px" viewBox="-5 5 260 303" role="img" aria-label="Путь курьера. Стройка в клетках (3, 2) и (3, 3)"></svg><div class="math"></div><div class="moves"></div>',()=>{
  route=[[1,1]];
  get('.moves').replaceChildren(buttons(['П →','В ↑','Отменить ход'],'Шаг курьера',step));
  drawRoute();
});
