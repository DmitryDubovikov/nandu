const tape=[];
for(let n=1;n<=6;n++) for(let j=0;j<n;j++) tape.push(n);
let stop,move;
function draw(guess) {
  const number=tape[stop-1];
  const before=tape.indexOf(number);
  const count=stop-before;
  const hit=guess===count;
  let svg='';
  for(let i=0;i<tape.length;i++){
    const x=3+30*i;
    const last=i+1===stop;
    const waiting=i>=stop;
    const fill=waiting?'none':hit&&i>=before?'#295539':tape[i]%2?'#193957':'#313449';
    svg+='<g transform="translate('+x+',0)"><text x="14" y="16" font-size="14">'+(i+1)+'</text>'+
         '<rect x="0" y="25" width="28" height="34" rx="3" fill="'+fill+'" stroke="'+(last?'#f0a83c':'#5c7188')+
         '" stroke-width="'+(last?2:1)+'"'+(waiting?' stroke-dasharray="3 3"':'')+'/>'+
         (waiting?'':'<text x="14" y="48">'+tape[i]+'</text>')+'</g>';
  }
  get('svg').innerHTML=svg;
  get('svg').setAttribute('aria-label','Лента до места '+stop+'. Последнее число '+number+'.');
  all('.choices button').forEach((b,i)=>mark(b,guess===i+1));
  get('.math').textContent=hit?stop+' − '+before+' = '+count:'Сколько раз напечатано число '+number+'?';
  if(!guess) say('Посмотри, на каком месте кончился предыдущий кусок. Не считай пустые клетки.');
  else if(hit) say('Верно! '+(count===1?'На месте '+stop+' только что начался новый кусок. ':'Места '+(before+1)+'–'+stop+' заняты числом '+number+'. ')+
    (count===number?'Кусок закончился ровно на месте остановки.':'Кусок ещё не закончен.'),true);
  else if(guess>count) say('Слишком много. Проверь, сколько клеток после места '+before+' уже заполнено.');
  else say('Получилось мало. Первое вхождение на месте '+(before+1)+' тоже считается.');
}
setup('<svg role="img" viewBox="0 0 636 65" style="max-width:740px" text-anchor="middle" font-size="18"></svg>'+
      '<div class="math"></div><div class="choices"></div>',()=>{if(move) move(10);});
get('.choices').append(buttons([1,2,3,4,5,6],'Сколько раз напечатано последнее число',i=>draw(i+1)));
move=slider('Место остановки',6,21,n=>{stop=n;draw(0);});
move(10);
