let scores, found;
function draw(){
  const low=scores.filter(v=>v===7).length;
  const high=scores.filter(v=>v===9).length;
  const total=48+high-low;
  if(total===51)found.add(low);
  all('.row button').forEach((b,i)=>{
    const v=scores[i];
    b.textContent=v;
    b.setAttribute('aria-label','Судья '+(i+1)+', оценка '+v+'. Изменить');
    b.style.cssText='font:23px var(--mono);width:62px;height:48px;transform:translateY('+
      (8-v)*30+'px);color:'+(v===9?'#86c4ff':v===7?'#ff8587':'#e8eef6');
  });
  get('.math').textContent='48 + '+high+' − '+low+' = '+total;
  say((total===51 ? (found.size===2 ? 'Найдены оба состава! В обоих девяток на три больше, чем семёрок.' :
      'Есть 51! Сможешь получить ту же сумму с другим количеством семёрок?') :
      'Девятки прибавляют по 1, семёрки отнимают по 1.')+' Составов найдено '+found.size+' из 2.',total===51);
}
function reset(){scores=Array(6).fill(8);found=new Set();draw();}
setup('<div class="notelet">Нажимай на таблички судей, чтобы менять оценки.</div><div class="math"></div>',reset);
const judges=buttons(scores,'Оценки по порядку номеров судей',i=>{scores[i]=scores[i]===9?7:scores[i]+1;draw();});
judges.style.cssText='height:118px;gap:15px;background:linear-gradient(transparent 49%,#5a7083 50%,transparent 51%) center/490px 100% no-repeat';
get('.math').before(judges);
draw();
