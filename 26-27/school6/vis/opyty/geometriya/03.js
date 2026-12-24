const places = new Set();
function refresh() {
  all('.pick').forEach((b,i)=>{
    const on = places.has(i);
    mark(b,on);
    b.textContent = on ? '✓' : '+';
    b.disabled = !on && places.size===2;
  });
  get('.check').disabled = places.size!==2;
  say(['Выбери место для первого квадрата.', 'Куда приставишь второй квадрат?',
    'Как думаешь, закроются оба отверстия? Проверь. Чтобы перенести квадрат, сними его и выбери другое место.'][places.size]);
}
function check() {
  if (places.size!==2) return;
  const [a,b]=[...places].sort((x,y)=>x-y);
  const ok = a<4 && b>=4;
  if (ok) return say(`Получилось! Квадрат у стенки ${a+1} станет крышкой, а у стенки ${b-3} — дном. Попробуй переставить крышку.`,true);
  const top = a<4;
  say(`Оба квадрата претендуют на ${top ? 'крышку' : 'дно'}. ${top ? 'Внизу' : 'Наверху'} останется дыра. Сними один квадрат и переставь его.`);
}
let strip='';
for (let i=0;i<12;i++) {
  if (i>=4 && i<8) strip+=`<span style="display:grid;place-items:center;border:1px solid #9acbff;background:#1b354f">${i-3}</span>`;
  else strip+=`<button type="button" style="min-width:0;border-radius:2px" class="pick gold"
      aria-label="${i<4?'Над стенкой':'Под стенкой'} ${i%4+1}"></button>`;
}
setup(`<div style="display:grid;width:min(300px,100%);aspect-ratio:4/3;margin:auto;
   grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr)">${strip}</div>
   <div class="row"><button type="button" class="check blue">Проверить выкройку</button></div>`,
   () => { places.clear(); refresh(); });
all('.pick').forEach((b,i)=>b.onclick=()=>{
  if (places.has(i)) places.delete(i);
  else if (places.size<2) places.add(i);
  refresh();
});
get('.check').onclick=check;
