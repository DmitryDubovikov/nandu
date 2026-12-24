let gaps, held;
setup('<div class="strips"></div><div class="math"></div><div class="notelet">Нажми на перегородку и на свободный промежуток или перетащи её мышью.</div>',reset);
const strip = get('.strips');
strip.style.cssText = 'display:flex;align-items:center;justify-content:center;gap:3px;margin-top:20px';
function reset(){
  gaps = [1,2,3,6];
  held = null;
  draw();
}
function move(to){
  if (held === null || gaps.includes(to)) return;
  gaps[gaps.indexOf(held)] = to;
  gaps.sort((a,b)=>a-b);
  held = null;
  draw();
}
function draw(){
  all('.strips button').forEach((b,i)=>{
    const n=i+1, has=gaps.includes(n);
    b.textContent = has ? '┃' : '·';
    b.style.cssText = 'padding:0;min-width:32px;height:62px;font-size:24px;border-style:'+(has?'solid':'dashed');
    b.classList.toggle('gold',has && held!==n);
    b.draggable=has;
    b.setAttribute('aria-label','Промежуток '+n+(has?', перегородка':', свободен'));
    mark(b,n===held);
  });
  const cut = [0,...gaps,9];
  const digits = cut.slice(1).map((v,i)=>v-cut[i]);
  const code = digits.join('');
  get('.math').textContent = 'Код '+code+'     ·     '+digits.join(' + ')+' = 9';
  say(held!==null ? 'Выбери свободный промежуток для выделенной перегородки.' :
    code==='21231' ? 'Получилось! По первым четырём цифрам можно восстановить места перегородок: 2, 3, 5, 8.' :
    'Перегородки в промежутках '+gaps.join(', ')+'.'+
    (code==='11124' ? ' Сравни с 11133. Четвёртая цифра уменьшилась на 1, пятая увеличилась на 1.' : ''),
    held===null && code==='21231');
}
for(let i=1;i<=9;i++){
  strip.insertAdjacentHTML('beforeend','<span style="font:20px var(--mono);padding:3px 7px">1</span>');
  if(i===9) break;
  const b=document.createElement('button');
  b.type='button';
  b.onclick=()=>{
    if(gaps.includes(i)) { held=held===i?null:i; draw(); }
    else if(held===null) say('Сначала выбери золотую перегородку.');
    else move(i);
  };
  b.ondragstart=e=>{ held=i; e.dataTransfer.setData('text/plain',String(i)); };
  b.ondragover=e=>{if(held!==null&&!gaps.includes(i))e.preventDefault();};
  b.ondrop=e=>{e.preventDefault();move(i);};
  b.ondragend=()=>{held=null;draw();};
  strip.append(b);
}
draw();
