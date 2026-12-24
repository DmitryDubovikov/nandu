const lines=[[],[]], V=x=>36+x*55, H=y=>244-y*55;
function drawWindow() {
  const [[a,b],[c,d]]=lines;
  let pic='';
  lines.forEach((pair,i)=>{
    const color=i?'#ffc367':'#69d9a1';
    all((i?'.hor':'.vert')+' button').forEach((btn,n)=>{
      const on=pair.includes(n);
      mark(btn,on);
      btn.classList.toggle('gold',on&&i===1);
      const coords=i?'x1="36" x2="311" y1="'+H(n)+'" y2="'+H(n)+'"':'y1="244" y2="24" x1="'+V(n)+'" x2="'+V(n)+'"';
      pic+='<line '+coords+' stroke="'+(on?color:'#8194ac')+'" stroke-width="'+(on?3:1.2)+'"/>'+
        '<text text-anchor="middle" x="'+(i?16:V(n))+'" y="'+(i?H(n)+5:266)+'" font-size="14">'+n+'</text>';
    });
  });
  const ready=b!==undefined&&d!==undefined;
  if(ready){
    pic+='<rect x="'+V(a)+'" y="'+H(d)+'" width="'+(V(b)-V(a))+'" height="'+(H(c)-H(d))+
      '" fill="#66afff" fill-opacity=".34" stroke="#d7efff" stroke-width="2.5"/>';
  }
  pic+='<path d="M36 244 L256 24" stroke="#fa7377" stroke-width="4"/>';
  if(ready) {
    const touch=b===c||a===d;
    if(touch) pic+='<circle cx="'+V(b===c?b:a)+'" cy="'+H(b===c?c:d)+'" r="6" fill="#ffc367"/>';
    if(b<c) say('Целиком выше! Даже правый нижний угол выше трещины, ведь '+c+' > '+b+'.',true);
    else if(a>d) say('Целиком ниже! Даже левый верхний угол правее трещины на его высоте, ведь '+a+' > '+d+'.',true);
    else if(touch) say('Касание в точке на линии '+(b===c?b:a)+'. Попробуй убрать этот угол с трещины, сдвинув сторону.');
    else say('Трещина проходит внутри. Сравни номер правой вертикали с номером нижней горизонтали.');
  } else say('Осталось выбрать вертикалей — '+(2-lines[0].length)+', горизонталей — '+(2-lines[1].length)+'.');
  get('svg').innerHTML=pic;
}
setup('<svg style="max-width:330px" viewBox="0 0 330 277" role="img" aria-label="Окно и трещина от (0, 0) до (4, 4)"></svg><div class="vert"></div><div class="hor"></div><div class="notelet">Чтобы сдвинуть линию, сними её повторным нажатием и укажи другую.</div>',()=>{
  ['Вертикали','Горизонтали'].forEach((s,i)=>{
    lines[i]=[];
    const row=buttons(Array.from({length:6-i},(_,n)=>n),s,n=>{
      const pair=lines[i];
      if(pair.includes(n)) pair.splice(pair.indexOf(n),1);
      else if(pair.length===2) return say('Обе линии уже выбраны. Сними одну повторным нажатием.');
      else pair.push(n);
      pair.sort(); drawWindow();
    });
    const label=document.createElement('b'); label.textContent=s; label.style.minWidth='118px';
    row.prepend(label);
    get(i?'.hor':'.vert').replaceChildren(row);
  });
  drawWindow();
});
