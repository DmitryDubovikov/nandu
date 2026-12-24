let hidden;
function draw(){
  all('.row button').forEach((b,i)=>{
    mark(b,hidden.has(i));
    b.style.opacity=hidden.has(i) ? '0.3':'1';
    b.style.textDecoration=hidden.has(i) ? 'line-through':'none';
  });
  const ok=hidden.has(1)&&hidden.has(3);
  get('.math').textContent=ok?'x₁ + x₃ = 29 − 17 = 12':'x₁ + x₂ + x₃ + x₄ = 29';
  say(ok?'Общие слагаемые ушли. Рост первой и третьей вместе равен 12 см.':
    hidden.size===2?'Для этой пары сумма не дана. Верни лишнюю матрёшку нажатием.':
    'Нажми на две матрёшки, рост которых вместе равен 17 см.',ok);
}
function reset(){hidden=new Set();draw();}
setup('<div class="math"></div>',reset);
const group=buttons(['x₁','x₂','x₃','x₄'],'Матрёшки слева направо',i=>{
  if(hidden.has(i))hidden.delete(i);
  else if(hidden.size<2)hidden.add(i);
  else {say('Сначала верни одну из двух убранных матрёшек.');return;}
  draw();
});
Array.from(group.children).forEach((b,i)=>{
  const color=i%2?'#73bafa':'#65d79c';
  b.style.cssText='border:0;background:transparent;color:'+color+';font:20px var(--mono);padding:0 8px';
  b.insertAdjacentHTML('afterbegin',`<svg viewBox="0 0 80 125" style="width:${52+i*15}px;margin:0 auto 6px" aria-hidden="true">
    <g stroke="currentColor" stroke-width="2" fill="currentColor" fill-opacity=".18">
    <path d="M22 43A25 25 0 1 1 58 43C91 86 78 122 58 122H22C2 122 -11 86 22 43Z"/>
    <path d="M17 52L40 68L63 52M12 104Q39 116 68 104" fill="none"/>
    <circle cx="40" cy="28" r="16" fill="#152030" fill-opacity="1"/>
    <circle cx="34" cy="26" r="1"/><circle cx="46" cy="26" r="1"/>
    <path d="M35 33Q40 38 45 33" fill="none"/>
    <path d="M40 77L50 87L40 97L30 87Z"/></g>
  </svg>`);
});
group.style.alignItems='end';
lab.prepend(group);
draw();
