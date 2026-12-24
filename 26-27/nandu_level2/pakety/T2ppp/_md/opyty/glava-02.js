// В каждой строке две клетки закрашенной прямоугольной детали несут один и тот же запрет.
const pattern = ['##..##..##','.##....##.','..##..##..'];
const board = pattern.concat(pattern.slice().reverse()).join('');
let pieces = [], start = -1;
const coords = i => 'Ряд '+(1+Math.floor(i/10))+', столбец '+(1+i%10);
const near = (i,j) => Math.abs(i%10-j%10)+Math.abs(Math.floor(i/10)-Math.floor(j/10))===1;
const owner = i => pieces.findIndex(pair=>pair.includes(i));
function clickCell(i) {
  const k = owner(i);
  if (k >= 0) {
    pieces.splice(k,1);
    start = -1;
    draw('Деталь снята. Попробуй повернуть её.');
  } else if (i === start) {
    start = -1;
    draw();
  } else if (start === -1) {
    start = i;
    draw('Выбери соседку по стороне. Повторное нажатие отменит выбор.');
  } else if (!near(i,start)) {
    draw('Эти клетки не имеют общей стороны. Выбери клетку рядом с золотой.');
  } else {
    pieces.push([start,i]);
    start = -1;
    draw();
  }
}
function draw(note) {
  const free = Array.from(board,(_,i)=>i).filter(i=>board[i]==='.' && owner(i)<0);
  const alone = free.filter(i=>!free.some(j=>near(i,j)));
  all('.field button').forEach((b,i)=>{
    const k = owner(i), busy = k>=0, closed = board[i]==='#', chosen = i===start;
    const bad = alone.includes(i), bg = closed ? '#253141' : busy ? '#22598b' :
      chosen ? '#f4b14c' : bad ? '#ffc4be' : '#e3ecfa';
    b.disabled = closed;
    b.style.cssText='min-width:0;min-height:0;aspect-ratio:1;padding:0;line-height:1;font-weight:600;'+
      'font-size:clamp(12px,1.25vw,18px);border-radius:2px;opacity:1;background:'+bg+
      ';border:1px solid '+(busy?'#84c5ff':'#4c637c')+';color:'+(busy?'#fff':'#152333');
    if (busy) {
      const d = pieces[k][0]+pieces[k][1]-2*i;
      const edge = {'-10':'Top','10':'Bottom','-1':'Left','1':'Right'}[d];
      b.style['border'+edge+'Color'] = bg;
    }
    b.textContent = busy ? String(k+1) : chosen ? '•' : bad ? '!' : '';
    mark(b,chosen || busy);
    b.setAttribute('aria-label',coords(i)+'. '+(closed?'Закрашено': busy?'Снять деталь '+(k+1):
       chosen?'Выбрано':bad?'Нет свободной соседки':'Свободно'));
  });
  get('.math').textContent = 'Деталей на поле '+pieces.length+' · Свободных клеток '+free.length;
  if (!free.length) say('Поле закрыто! Каждая из '+pieces.length+' деталей заняла две клетки, ни одна клетка не пропущена.',true);
  else if (alone.length && start===-1) say('У клетки со знаком ! нет свободной соседки. Сними одну из соседних деталей нажатием на её номер.');
  else say(note || (pieces.length?'Выбирай следующую пару. Чтобы снять деталь, нажми на её номер.':'Закрой две белые клетки одной деталью. Тёмные клетки уже заняты.'));
}
function reset() {
  pieces = [];
  start = -1;
  if (get('.field button')) draw();
}
setup('<div class="field" role="group" aria-label="Поле из шести рядов по десять клеток" '+
  'style="display:grid;grid-template-columns:repeat(10,1fr);max-width:500px;margin:auto"></div>'+
  '<div class="math"></div>',reset);
Array.from(board).forEach((_,i)=>{
  const b=document.createElement('button');
  b.type='button';
  b.onclick=()=>clickCell(i);
  get('.field').append(b);
});
reset();
