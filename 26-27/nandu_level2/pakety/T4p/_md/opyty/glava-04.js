const steps=Array.from({length:11},(_,i)=>i+1);
const digits='₀₁₂₃₄₅₆₇₈₉';
const variable=n=>'v'+String(n).replace(/\d/g,d=>digits[d]);
let start,move;
const picked=new Set();
function draw() {
  let svg='';
  for(let r=0;r<2;r++){
    const a=start+r;
    for(const n of steps){
      const x=4+(n-1)*45, y=6+r*45;
      const inside=n>=a&&n<a+3;
      svg+='<rect x="'+x+'" y="'+y+'" width="41" height="35" rx="4" fill="'+(inside?r?'#593c21':'#193e66':'none')+
           '" stroke="'+(picked.has(n)?'#f0a83c':inside?r?'#d59651':'#6fb5ff':'#475564')+'"/>'+
           '<text x="'+(x+20.5)+'" y="'+(y+23)+'" font-size="17">'+(inside?variable(n):'·')+'</text>';
    }
    svg+='<text x="532" y="'+(29+r*45)+'">= 20</text>';
  }
  get('svg').innerHTML=svg;
  get('svg').setAttribute('aria-label','Верхняя тройка '+start+'–'+(start+2)+', нижняя '+(start+1)+'–'+(start+3)+'.');
  all('.steps button').forEach((b,i)=>mark(b,picked.has(i+1)));
  const wrong=[...picked].find(n=>n!==start&&n!==start+3);
  const done=wrong===undefined&&picked.size===2;
  get('.math').textContent=done?variable(start+3)+' − '+variable(start)+' = 20 − 20 = 0':'Какие номера останутся?';
  if(wrong!==undefined) say('Ступенька '+wrong+(wrong>start&&wrong<start+3?' входит в обе тройки. Её число сократится.':' не входит ни в одну тройку.')+' Нажми ещё раз, чтобы убрать её.');
  else if(done) say('Верно! '+variable(start+3)+' = '+variable(start)+'. Разность номеров равна 3. Проверь, что будет после сдвига.',true);
  else say(picked.size?'Одно число нашлось. Найди второе.':'Выбери номера ступенек, входящих только в одну тройку.');
}
setup('<svg style="max-width:632px" viewBox="-64 0 632 92" text-anchor="middle" role="img"></svg><div class="math"></div><div class="steps"></div>',()=>{if(move) move(1);});
const row=buttons(steps,'Номера ступенек',i=>{
  const n=i+1;
  if(picked.has(n)) picked.delete(n);
  else if(picked.size===2){say('Уже выбраны две ступеньки. Чтобы снять выбор, нажми на номер ещё раз.');return;}
  else picked.add(n);
  draw();
});
row.style.gap='4px';
for(const b of row.children) b.style.cssText='min-width:0;width:41px;padding:4px';
get('.steps').append(row);
move=slider('Начало верхней тройки',1,8,n=>{start=n;picked.clear();draw();});
move(1);
