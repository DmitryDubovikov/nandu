let count, stage;
function draw(){
  const n=count-5, half=Math.floor(n/2);
  const dots=Array.from({length:count},(_,i)=>{
    const removed=i>=n;
    const color=removed?'#f0a83c':stage<2?'#b3bfd1':i<half?'#5ba8f5':i<half*2?'#f2686c':'#b3bfd1';
    return '<span style="height:33px;width:33px;border-radius:50%;border:2px solid '+color+
      ';background:'+color+'45;opacity:'+(stage&&removed?'.15':'1')+'"></span>';
  });
  get('.beads').innerHTML=dots.join('');
  get('.math').textContent=stage===0 ? count+' бусин' : stage===1 ? count+' − 5 = '+n :
    count+' − 5 = '+n+' = '+half+' + '+half+(n%2?' + 1':'');
  get('.act').disabled=stage===2;
  get('.act').textContent=stage===0?'Убрать пять красных':stage===1?'Разделить поровну':'Проверено';
  say(stage===0?'Золотым отмечены пять дополнительных красных бусин.':
    stage===1?'Теперь синих и красных должно остаться поровну.':
    n%2?'Одна бусина осталась без пары. Такую нитку собрать нельзя.':
    'Синих 2. Вернём пять красных к двум красным и получим 7.',stage===2&&n%2===0);
}
function select(n){
  count=n; stage=0;
  all('.length button').forEach((b,i)=>mark(b,n===9+i));
  draw();
}
setup('<div class="length"></div><div class="beads row"></div><div class="math"></div><div class="row"><button type="button" class="act"></button></div>',()=>select(9));
get('.length').append(buttons(['9 бусин','10 бусин'],'Длина нитки',i=>select(9+i)));
get('.act').onclick=()=>{stage++;draw();};
select(9);
