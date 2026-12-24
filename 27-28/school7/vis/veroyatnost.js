// veroyatnost.py встраивает в каждую иллюстрацию общую часть и её именованный раздел.
// Все данные локальны. Чтобы открыть страницу, достаточно браузера и самого HTML.
// @part common
const root = document.currentScript.closest('.prb');
const $ = sel => root.querySelector(sel);
const all = sel => Array.from(root.querySelectorAll(sel));
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const series = (n, fn) => Array.from({length:n}, (_,i) => fn(i)).join('');
const num = (n, digits=2) => n.toLocaleString('ru-RU',{maximumFractionDigits:digits});
const pct = (n,d=1) => num(n*100,d)+' %';
const gcd = (a,b) => b ? gcd(b, a%b) : a;
function fraction(n,d) {
  if (!n || n===d) return String(n/d);
  const k=gcd(n,d);
  return n+'/'+d+(k>1 ? ' = '+n/k+'/'+d/k : '');
}
function svg(w,h,content,label) {
  return `<svg role="img" aria-label="${label}" viewBox="0 0 ${w} ${h}">${content}</svg>`;
}
function text(x,y,str,color='var(--ink)',size=16,align='middle') {
  return `<text x="${x}" y="${y}" text-anchor="${align}" font-size="${size}" fill="${color}">${str}</text>`;
}
function line(x,y,u,v,color='#415469',width=1,dash='') {
  return `<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${color}" stroke-width="${width}" stroke-dasharray="${dash||'none'}"/>`;
}
const button = (id,title,primary=false) => `<button type="button" data-do="${id}" class="${primary?'primary':''}">${title}</button>`;
const choice = labels => `<div class="row">${labels.map((x,i)=>button(i,x)).join('')}</div>`;
function select(i) {
  all('button[data-do]').filter(b=>/^\d+$/.test(b.dataset.do)).forEach(b=>b.setAttribute('aria-pressed',Number(b.dataset.do)===i));
}
function slider(id,title,min,max,value,step=1) {
  return `<label class="range">${title}<output></output><input aria-label="${title}" type="range" data-key="${id}" min="${min}" max="${max}" step="${step}" value="${value}"></label>`;
}
function value(id,format=num) {
  const s=$(`[data-key="${id}"]`);
  s.previousElementSibling.value=format(+s.value);
  return +s.value;
}
const read = '<div class="read" aria-live="polite"></div>';
function init(html,click,update) {
  $('.lab-body').innerHTML=html;
  root.addEventListener('click',e=>{
    const b=e.target.closest('[data-do]');
    if(b && !b.disabled) click(b.dataset.do,b);
  });
  if(update) root.addEventListener('input',update);
}
function whenVisible(fn) {
  if(reduced || !('IntersectionObserver' in window)) return;
  const io=new IntersectionObserver(entries=>{
    if(entries.some(e=>e.intersectionRatio>=.5)) {io.disconnect();fn();}
  },{threshold:.5});
  io.observe(root);
}
const gold='var(--gold)', green='var(--green)', blue='var(--blue)', muted='#afc1d4';

// @part event
const faces=[1,2,3,4,5,6];
const presets=[[2,4,6],[6],[],faces];
function die(n) {
  const pips=['','4','08','048','0268','02468','023568'][n];
  return svg(56,56,[...pips].map(i=>`<circle cx="${10+i%3*18}" cy="${10+Math.floor(i/3)*18}" r="4.6" fill="currentColor"/>`).join(''),'Грань '+n);
}
init(`<div class="lab-cols"><div><div class="faces">${faces.map(n=>button('f'+n,die(n))).join('')}</div>
  <div class="hint" style="text-align:center;margin-top:18px">↓ Исходы, входящие в событие A</div>
  <div class="pick" aria-hidden="true"></div></div><div>
  <div class="hint">Выбери событие или нажимай на грани</div>
  ${choice(['Чётное','Шестёрка','Выпало 7','Меньше 10'])}
  <div class="row">${button('roll','Бросить кубик',true)}${button('demo','Пример с 4 и 3')}</div>${read}</div></div>`,act);
let chosen=presets[0], result=0, touched=false, timers=[];
const dice=all('.faces button');
function render(gather=false) {
  select(presets.findIndex(a=>String(a)===String(chosen)));
  dice.forEach((b,i)=>{
    b.setAttribute('aria-pressed',chosen.includes(i+1));
    b.classList.toggle('drawn',result===i+1);
  });
  $('.pick').innerHTML=chosen.map(n=>`<span class="${n===result?'drawn':''}">${n}</span>`).join('') || '∅';
  const k=chosen.length;
  const hit=chosen.includes(result);
  const status=result ? `Выпало ${result}. ${hit?'Событие произошло.':'Событие не произошло.'}` : 'Бросок ещё не сделан.';
  $('.read').innerHTML=`A = ${k?'{'+chosen.join(', ')+'}':'∅'} · <b>P(A) = ${fraction(k,6)}</b><br>${status}`;
  if (gather && !reduced) all('.pick span').forEach((node,i)=>{
    const a=dice[chosen[i]-1].getBoundingClientRect(), b=node.getBoundingClientRect();
    const x=a.left+a.width/2-b.left-b.width/2, y=a.top+a.height/2-b.top-b.height/2;
    node.animate([{transform:`translate(${x}px,${y}px)`,opacity:0},{opacity:1,offset:.3},{transform:'none',opacity:1}],
      {duration:800,delay:i*115,fill:'backwards',easing:'ease-in-out'});
  });
}
function demonstrate() {
  chosen=presets[0]; result=0; render(true);
  timers=[4,3].map((n,i)=>setTimeout(()=>{result=n;render();},1450+1950*i));
}
function act(id) {
  touched=true; timers.forEach(clearTimeout);
  if(id==='demo') return demonstrate();
  if(id==='roll') result=1+Math.floor(Math.random()*6);
  else {
    result=0;
    if(id.startsWith('f')) {
      const n=Number(id[1]);
      chosen=faces.filter(v=>v===n ? !chosen.includes(v) : chosen.includes(v));
    } else chosen=presets[+id];
  }
  render(id!=='roll');
}
render();
whenVisible(()=>{if(!touched) demonstrate();});

// @part dice
let counts, n;
init(`<div class="row">${button(10,'+10 бросков')}${button(100,'+100')}${button(1000,'+1000',true)}${button('reset','Сначала')}</div>
  <div class="lab-cols" style="grid-template-columns:1fr 1fr"><div></div><div></div></div>${read}`,run);
function run(id) {
  if(id==='reset') {counts=[Array(6).fill(0),Array(6).fill(0)];n=0;}
  else {
    for(let i=0;i<+id;i++){
      counts[0][Math.floor(Math.random()*6)]++;
      counts[1][Math.min(5,Math.floor(Math.random()*10))]++;
    }
    n+=+id;
  }
  all('.lab-cols > div').forEach((el,k)=>{
    const color=k?gold:blue;
    let body=text(10,20,k?'Нечестный кубик':'Честный кубик',color,18,'start');
    for(const q of [0,.5,1]) body+=line(46,195-141*q,420,195-141*q)+text(40,200-141*q,pct(q),muted,13,'end');
    counts[k].forEach((v,i)=>{
      const x=54+i*62, share=n?v/n:0, y=195-141*share, expected=k?(i===5?.5:.1):1/6;
      body+=`<rect x="${x}" width="42" style="transform-origin:0 195px" rx="3" fill="${color}" y="${y}" height="${141*share}" opacity=".72"/>`;
      body+=line(x-4,195-141*expected,x+46,195-141*expected,'var(--ink)',2,'5 3')+text(x+21,217,i+1);
      if(n) body+=text(x+21,Math.min(y,195-141*expected)-7,pct(share),color,14);
    });
    el.innerHTML=svg(430,224,body,'Число выпадений граней от 1 до 6 — '+counts[k].join(', '));
    if(n && !reduced) el.querySelectorAll('rect').forEach(r=>r.animate([{transform:'scaleY(0)'},{transform:'scaleY(1)'}],{duration:340,easing:'ease-out'}));
  });
  $('.read').innerHTML=n?`Бросков каждого кубика — <b>${num(n)}</b>. Шестёрок у первого — ${counts[0][5]}, у второго — ${counts[1][5]}.`:'Пунктир показывает вероятности. После бросков появятся столбики частот.';
}
run('reset');

// @part sets
const A=[2,4,6], B=[4,5,6], both=A.filter(x=>B.includes(x));
const whole=[1,2,3,4,5,6], conditional=root.dataset.lab==='conditional';
const sets=conditional ? [both,both,both] : [A,B,[2,4,5,6],both,[1,3,5],[2]];
const labels=conditional ? ['A и B','A, если B','B, если A'] : ['A','B','A или B','A и B','Не A','A, но не B'];
const names=conditional ? ['A ∩ B','A | B','B | A'] : ['A','B','A ∪ B','A ∩ B','не A','A без B'];
const coords=[[48,54],[146,137],[432,217],[240,100],[334,137],[240,170]];
const lens='M240,55.44 A100,100 0 0 1 240,214.56 A100,100 0 0 1 240,55.44Z';
const circles=[179,301].map((cx,i)=>`<circle cx="${cx}" cy="135" r="100" stroke="${i?gold:blue}" stroke-width="2.5" fill="none"/>`);
let group=`<rect x="4" y="4" width="472" height="262" rx="15" fill="#0d151f" stroke="#43536a"/>
  <g class="paint"></g>${circles.join('')}${text(125,77,'A',blue,21)}${text(355,77,'B',gold,21)}`;
group+=coords.map(([x,y],i)=>`<g class="place" transform="translate(${x} ${y})"><circle r="19"/>${text(0,7,i+1,'currentColor',20)}</g>`).join('');
const graphic=svg(480,270,`<defs><clipPath id="keep-${root.dataset.lab}"><circle cy="135" r="100"/></clipPath></defs><g class="zoom">${group}</g>`,'Шесть исходов. В пересечении находятся 4 и 6.');
init(`<div class="lab-cols"><div>${graphic}</div><div><div class="blue">A — чётное</div><div class="gold">B — больше трёх</div>
 ${choice(labels)}${read}</div></div>`,id=>show(+id));
function show(i) {
  select(i);
  if (!reduced) $('.paint').animate([{opacity:0},{opacity:.21}],{duration:320});
  const keep=conditional && i ? (i===1?B:A) : whole;
  const zoom=$('.zoom'), clip=$('clipPath circle');
  const cx=i===1?301:179;
  clip.setAttribute('cx',cx);
  zoom.style.transition='transform .65s ease';
  zoom.style.transform=keep===whole?'none':`translate(${240-cx*1.27}px,-36.45px) scale(1.27)`;
  zoom.setAttribute('clip-path',keep===whole?'none':`url(#keep-${root.dataset.lab})`);
  const c1='M240,55.44 A100,100 0 1 0 240,214.56 A100,100 0 0 1 240,55.44Z';
  const shade=conditional || i===3 ? `<path d="${lens}"/>` :
    [circles[0],circles[1],circles.join(''),'',`<path fill-rule="evenodd" d="M4 4H476V266H4Z M79 135a100 100 0 1 0 200 0a100 100 0 1 0 -200 0"/>`,`<path d="${c1}"/>`][i];
  $('.paint').innerHTML=shade.replaceAll('fill="none"','');
  $('.paint').setAttribute('fill',green);$('.paint').setAttribute('opacity','.21');
  all('.place').forEach((g,j)=>{
    const hit=sets[i].includes(j+1);
    g.querySelector('circle').setAttribute('fill',hit?green:'#263446');
    g.style.color=hit?'#0b1915':'#b6c4d4';
  });
  $('.read').innerHTML=`${conditional?'Остались':'Все исходы'} &nbsp;{${keep.join(', ')}}<br>Подходят &nbsp;{${sets[i].join(', ')}}<br><b>P(${names[i]}) = ${fraction(sets[i].length,keep.length)}</b>`;
}
show(conditional?0:2);
// Из обычного ряда исходов получаем два множества. Общие исходы остаются в одном экземпляре.
if (!conditional) whenVisible(()=>{
  all('.place').forEach((el,i)=>{
    const [x,y]=coords[i];
    el.animate([{transform:`translate(${40+80*i}px,135px)`},
                {transform:`translate(${x}px,${y}px)`}],
               {duration:850,delay:90*i,fill:'backwards',easing:'ease-in-out'});
  });
});

// @part birthday
const matches=[0];
let distinct=1;
for(let n=1;n<=60;n++) {distinct*=(366-n)/365;matches.push(1-distinct);}
const bx=n=>54+(n-1)*588/59, by=p=>236-p*210;
let grid='';
for(const p of [0,.25,.5,.75,1]) grid+=line(54,by(p),642,by(p),p===.5?gold:'#35465a',1.2,'4 4')+text(46,by(p)+5,pct(p),muted,14,'end');
for(const n of [1,10,20,30,40,50,60]) grid+=text(bx(n),257,n,muted,14);
const points=matches.slice(1).map((p,i)=>bx(i+1)+','+by(p)).join(' ');
grid+=`<polyline points="${points}" stroke="${blue}" fill="none" stroke-width="3"/><g class="pointer"></g>`;
init(`<div class="lab-cols"><div>${svg(665,268,grid,'Вероятность совпадения дат в зависимости от числа людей')}</div><div>${slider('people','Человек в группе',1,60,12)}
 <div class="row">${button('-','−1 человек')}${button('+','+1 человек')}</div>${read}</div></div>`,id=>{
   const s=$('input');s.value=+s.value+(id==='+'?1:-1);update();
 },update);
function update(){
  const n=value('people'), p=matches[n];
  $('.pointer').innerHTML=line(bx(n),by(p),bx(n),236,gold,1.5)+`<circle cx="${bx(n)}" cy="${by(p)}" r="7" fill="${gold}"/>`;
  all('button').forEach((b,k)=>b.disabled=n===(k?60:1));
  $('.read').innerHTML=`Разных пар — ${n*(n-1)/2}<br>Все даты разные — ${pct(1-p,2)}<br><b>Есть совпадение — ${pct(p,2)}</b>`;
}
update();

// @part candy
init(`<div class="lab-cols"><div class="tree"></div><div>
 ${choice(['Без возвращения','С возвращением'])}
 <div class="hint">В — вишнёвая, М — мятная. В каждой строке показан состав мешка после первого шага.</div>
 ${read}</div></div>`,id=>draw(+id,true));
function draw(back,animate=false) {
  select(back);
  const den=4+back;
  let body=text(65,19,'До выбора',muted,15)+text(207,19,'После первой',muted,15)+text(413,19,'Пара',muted,15)+text(537,19,'Шанс',muted,15);
  const kinds=['В','М'], colors=['#ff868b',green];
  function candy(x,y,k) {
    return `<g transform="translate(${x} ${y})"><path d="M-6 -4L-14 -8V8L-6 4M6 -4L14 -8V8L6 4" fill="${colors[k]}" opacity=".7"/><circle r="8.5" fill="${colors[k]}"/>${text(0,4,kinds[k],'#121820',12)}</g>`;
  }
  const sweets=[0,0,0,1,1];
  body+=sweets.map((k,i)=>candy(22+i%2*33,132+Math.floor(i/2)*23,k)).join('');
  const chance=[];
  for(let first=0;first<2;first++) {
    const y=first?216:86, total=3-first;
    body+=line(72,150,127,y+6,colors[first],2)+text(103,first?210:104,total+'/5',colors[first],17);
    body+=text(208,y-19,'Взяли '+kinds[first],colors[first],16);
    sweets.forEach((k,i)=>{
      const removed=i===(first?4:0);
      const sweet=candy(146+i*31,y+6,k);
      body+=removed?`<g class="first" opacity="${back?1:.14}">${sweet}</g>`:sweet;
    });
    for(let second=0;second<2;second++) {
      const yy=y+(second?32:-32), left=3-second-Number(!back && first===second);
      const count=total*left;
      chance.push(count);
      body+=line(287,y+6,390,yy,colors[second],2)+text(338,yy+(second?8:-2),left+'/'+den,colors[second],17);
      body+=text(414,yy+6,kinds[first]+kinds[second],'var(--ink)',18)+text(535,yy+6,count+'/'+(5*den),first===second?muted:gold,18);
    }
  }
  $('.tree').innerHTML=svg(590,284,body,'Дерево выбора двух конфет');
  if(animate && !reduced) all('.first').forEach((el,i)=>{
    const off=`translate(${i?32:-32}px,-35px)`;
    el.animate(back?[{transform:off,opacity:.1},{transform:'none',opacity:1}]:[{transform:'none',opacity:1},{transform:off,opacity:0}],{duration:650,easing:'ease-out'});
  });
  $('.read').innerHTML=`Две вишнёвые — <b>${fraction(chance[0],5*den)}</b><br>Разные — <b>${fraction(chance[1]+chance[2],5*den)}</b>`;
}
draw(0);

// @part fair
init(`<div class="lab-cols"><div class="balance"></div><div>${slider('prize','Приз за ОО',0,24,10)}
 ${slider('fee','Плата за партию',0,8,4,.5)}${read}<div class="row">${button('reset','Вернуть 10 и 4')}</div></div></div>`,()=>{
  all('input').forEach(el=>el.value=el.defaultValue);update();
},update);
function update(){
  const top=value('prize'), fee=value('fee'), mean=(top+4)/4, diff=mean-fee;
  const x=v=>112+49*v;
  let g=text(12,24,'Призы при ОО, ОР, РО, РР',muted,16,'start')+text(12,56,`(${top} + 2 + 2 + 0) : 4 = ${num(mean)}`,gold,22,'start');
  for(let v=0;v<=8;v++) g+=line(x(v),82,x(v),184,'#324559')+text(x(v),208,v,muted,14);
  [mean,fee].forEach((v,k)=>{
    let y=92+k*52;
    g+=text(98,y+20,k?'Плата':'В среднем',muted,16,'end')+
      `<rect x="112" y="${y}" width="${49*v}" height="29" rx="4" fill="${k?blue:gold}"/>`+text(x(v)+8,y+20,num(v),'var(--ink)',17,'start');
  });
  $('.balance').innerHTML=svg(560,222,g,'Средний приз и стоимость одной игры в жетонах');
  $('.read').innerHTML=`Чистый выигрыш в среднем<br>${num(mean)} − ${num(fee)} = <b>${num(diff)}</b><br>${diff===0?'Игра честная.':diff>0?'Выгодно игроку.':'Выгодно устроителю.'}`;
}
update();

// @part graphs
// В обоих опытах у всех линий одной диаграммы одинаковые оси.
function graph(curves,title,xTicks,X,low,high,ticks,base,colors) {
  const y=v=>156-119*(v-low)/(high-low);
  let g=text(64,19,title,'var(--ink)',16,'start');
  ticks.forEach(t=>{
    g+=line(64,y(t),778,y(t),t===base?muted:'#314358',1.2,t===base?'5 4':'')+text(54,y(t)+5,num(t,3),muted,14,'end');
  });
  for(const t of xTicks) g+=line(X(t),156,X(t),162)+text(X(t),180,num(t),muted,13);
  curves.forEach((curve,k)=>{
    let points='';
    for(let i=0;i<curve.length;i++) if(curve[i]!=null)
      points+=X(i).toFixed(1)+','+y(curve[i]).toFixed(2)+' ';
    const active=k===curves.length-1 || root.dataset.lab==="risk";
    const color=colors[k%colors.length];
    g+=`<polyline fill="none" stroke="${color}" stroke-width="${active?2.2:1.5}" opacity="${active?1:.53}" points="${points}"/>`;
    g+=`<circle cx="${X(curve.length-1)}" cy="${y(curve[curve.length-1])}" r="${active?4:3}" fill="${color}"/>`;
  });
  return svg(816,190,g,title);
}
function trace(){
  if(reduced) return;
  all('.plot svg').forEach(s=>s.animate([{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0 0 0)'}],{duration:750,easing:'ease-out'}));
}

// @part risk
init(`<div class="row">${button('toss','Играть 100 партий',true)}${button('next','Ещё 100')}${button('reset','Сначала')}</div>
  <div class="plot"></div>${read}`,run);
let money;
function run(id){
  if(id!=='next') money=[0];
  if(id!=='reset') for(let i=0;i<100;i++) money.push(money.at(-1)+(Math.random()<.5?1:-1));
  const n=money.length-1;
  $('[data-do="next"]').disabled=!n || n>=1000;
  $('[data-do="toss"]').textContent=n?'Новая серия из 100':'Играть 100 партий';
  const extent=100*Math.max(1,...money.map(Math.abs));
  const end=money.at(-1), step=(n||100)/5;
  $('.plot').innerHTML=graph([money.map(v=>100*v),money],'Суммарный выигрыш в жетонах',
     Array.from({length:6},(_,i)=>i*step),t=>64+714*t/(n||100),-extent,extent,[-extent,0,extent],0,[gold,blue]);
  $('.read').innerHTML=`Партий — ${n}. Орлов — ${(n+end)/2}, решек — ${(n-end)/2}.<br>
   <span class="blue">±1 за партию · итог ${num(end)}</span> &nbsp; <span class="gold">±100 за партию · итог ${num(100*end)}</span>`;
  if(n) trace();
}
run('reset');

// @part monty
init(`${choice(['Знает, где приз','Открывает наугад'])}
 <div class="lab-cols"><div><div class="boxes">${series(3,i=>button('box'+i,i+1))}</div>
 <div class="hint" style="text-align:center" aria-live="polite"></div>
 <div class="row" style="justify-content:center">${button('stay','Остаться')}${button('switch','Поменять',true)}${button('again','Новая партия')}</div></div>
 <div><div class="score"></div><div class="row">${button('batch','+1000 партий',true)}${button('clear','Сбросить счёт')}</div></div></div>`,act);
const boxes=[0,1,2], random=a=>a[Math.floor(Math.random()*a.length)];
let mode=0, game=null, scores=[empty(),empty()];
function empty(){return {stay:0,switch:0,void:0};}
function play(pick,prize=random(boxes)){
  const opened=random(boxes.filter(i=>i!==pick && (mode===1 || i!==prize)));
  const other=boxes.find(i=>i!==pick && i!==opened);
  return {pick,prize,opened,other};
}
function count(g){
  const outcome=g.prize===g.opened?'void':g.prize===g.pick?'stay':'switch';
  scores[mode][outcome]++;
}
function act(id){
  if(id==='0'||id==='1'){mode=+id;game=null;}
  if(id==='again') game=null;
  if(id==='clear'){scores[mode]=empty();game=null;}
  if(id==='batch') for(let i=0;i<1000;i++) count(play(0));
  if(id.startsWith('box')){
    game=play(Number(id[3]));
    if(game.prize===game.opened) {game.done=true;count(game);}
  }
  if(id==='stay'||id==='switch'){
    game.last=id==='stay'?game.pick:game.other;
    game.done=true;count(game);
  }
  display();
}
function chest(i) {
  const mine=game?.pick===i, opened=game?.opened===i, visible=opened||game?.done;
  const color=mine?gold:blue, prize=visible && game.prize===i;
  let art=`<rect x="14" y="41" width="112" height="58" rx="6" stroke="${color}" stroke-width="2" fill="${color}" fill-opacity=".08"/>
    <g transform="${visible?'translate(-5 -10) rotate(-10 14 33)':''}">
    <rect x="9" y="24" width="122" height="18" rx="4" fill="${color}" opacity=".94"/></g>`;
  if(prize) art+=text(70,84,'★',green,42);
  else if(visible) art+=text(70,76,'пусто',muted,17);
  else art+=text(70,81,i+1,color,29);
  const label=opened?'Открыл ведущий':mine?'Твоя коробка':'Коробка '+(i+1);
  return svg(140,106,art,'Коробка '+(i+1)+(visible?(prize?', приз':', пусто'):''))+label;
}
function display(){
  const waiting=game&&!game.done;
  select(mode);
  all('.boxes button').forEach((b,i)=>{
    b.innerHTML=chest(i); b.disabled=!!game; b.setAttribute('aria-pressed',game?.pick===i);
  });
  for(const key of ['stay','switch']) $(`[data-do="${key}"]`).hidden=!waiting;
  $('[data-do="again"]').hidden=!game?.done;
  for(const key of ['0','1','batch','clear']) $(`[data-do="${key}"]`).disabled=!!waiting;
  $('.hint').textContent=!game?'Выбери одну из трёх коробок.':waiting?
    `Открыта пустая коробка № ${game.opened+1}. Оставить № ${game.pick+1} или взять № ${game.other+1}?`:
    game.prize===game.opened?'Ведущий открыл приз. Выбора нет, партию отложим.':
    (game.last===game.prize?'Ты выиграл! ':'На этот раз мимо. ')+
    (game.prize===game.pick?'Выиграл бы тот, кто остался.':'Выиграл бы тот, кто поменял.');
  const s=scores[mode], n=s.stay+s.switch;
  $('.score').innerHTML=`<div class="legend"><span>Партий с выбором</span><b>${num(n)}</b></div>`+
    ['stay','switch'].map((k,i)=>`<div class="legend" style="margin-top:12px"><span>${i?'Поменять':'Остаться'}</span><span>${n?num(s[k])+' · '+pct(s[k]/n):'—'}</span></div>
    <div class="scale"><i style="background:${i?green:gold};width:${n?s[k]*100/n:0}%"></i></div>`).join('')+
    `<div class="hint">Ведущий сам открыл приз в ${num(s.void)} из ${num(n+s.void)} партий. В этих случаях игрок не выбирал.</div>`;
}
display();

// @part bayes
init(`<div class="lab-cols"><div class="square"></div><div>
  ${slider('sick','Больны в деревне',0,100,10)}
  ${slider('true','Звонок у больных',0,100,90)}
  ${slider('false','Звонок у здоровых',0,100,10)}
  <div class="row">${button('reset','Как в начале')}${button('rare','Болен 1 из 100')}</div></div></div>
  <div class="scale"></div>${read}`,id=>{
    all('input').forEach((el,i)=>el.value=(id==='rare' && i===0)?1:el.defaultValue);update();
  },update);
function update(){
  const [s,t,f]=['sick','true','false'].map(id=>value(id,v=>v+' %'));
  // Квадрат из 10 000 равных частей. Числитель и знаменатель целые даже для редкого события.
  const a=s*t, b=(100-s)*f, sum=a+b;
  let art='';
  for(const [x,w,h,c] of [[0,s,t,gold],[s,100-s,f,blue]]) {
    art+=`<rect x="${97+3*x}" y="17" width="${3*w}" height="300" fill="${c}" opacity=".09"/>
      <rect x="${97+3*x}" y="${317-3*h}" width="${3*w}" height="${3*h}" fill="${c}" opacity=".84"/>`;
  }
  art+=line(97+s*3,17,97+s*3,317,muted,1,'5 5')+line(97,317,397,317)+
    text(86,24,'100 %',muted,14,'end')+text(86,321,'0 %',muted,14,'end')+
    text(247,345,'Доля больных и здоровых',muted,15);
  for(let i=1;i<10;i++) art+=line(97,317-i*30,397,317-i*30,'#aebfd433');
  $('.square').innerHTML=svg(494,355,art,'Площади звонков у больных и здоровых');
  $('.scale').innerHTML=sum?[a,b].map((v,i)=>`<i style="background:${i?blue:gold};width:${100*v/sum}%"></i>`).join(''):'';
  $('.read').innerHTML=`На 10 000 гномов в среднем приходится <span class="gold">${num(a)} звонков у больных</span> и <span class="blue">${num(b)} у здоровых</span>.<br>`+
    (sum?`Среди всех звонков доля больных — <b>${a}/${sum}${(a*100000)%sum===0?' = ': ' ≈ '}${pct(a/sum,3)}</b>`:
    'Звонков нет. Условная вероятность не определена — делить на ноль нельзя.');
}
update();

// @part chains
const words=Array.from({length:64},(_,i)=>i.toString(2).padStart(6,'0').replaceAll('0','О').replaceAll('1','Р'));
init(`<div class="row">${button('prev','Назад')}${button('next','Открыть следующую букву',true)}${button('play','Показать все шаги')}${button('reset','Сначала')}</div>
 <div class="chains" aria-hidden="true">${words.map(w=>`<span>${w}</span>`).join('')}</div>${read}`,act);
let step=0,timer;
function act(id){
  clearInterval(timer);
  if(id==='next') step++;
  else if(id==='prev') step--;
  else step=0;
  if(id==='play') timer=setInterval(()=>{step++;draw();if(step===5) clearInterval(timer);},850);
  draw();
}
function draw(){
  const prefix='О'.repeat(step);
  let count=0;
  all('.chains span').forEach((el,i)=>{
    const keep=words[i].startsWith(prefix);
    if(keep) count++;
    el.className=!keep?'out':step?'kept':'';
  });
  $('[data-do="prev"]').disabled=step===0;
  $('[data-do="next"]').disabled=step===5;
  $('.read').innerHTML=`Известно <b>${prefix}${'·'.repeat(6-step)}</b> &nbsp; Осталось цепочек — <b>${count}</b> из 64.
   ${step===5?'Одна цепочка заканчивается орлом, другая — решкой. Вероятность орла равна 1/2.':''}`;
}
draw();

// @part frequency
init(`<div class="row">${button('one','Новая серия',true)}${button('add','Добавить серию')}${button('ten','Сразу 10 серий')}</div>
 <div class="plot"></div>${slider('count','Бросков в каждой серии',1,4,3)}${read}`,run,draw);
const runs=[];
function run(id){
  if(id!=='add') runs.length=0;
  do {
    const tosses=[0];
    for(let i=1;i<=10000;i++) tosses.push(tosses[i-1]+Number(Math.random()<.5));
    runs.push(tosses);
  } while(id==='ten' && runs.length<10);
  draw(); trace();
}
function draw(){
  const power=value('count',v=>num(10**v)), n=10**power;
  $('[data-do="add"]').disabled=runs.length>=10;
  const xs=Array.from({length:power+1},(_,i)=>10**i), X=i=>64+714*Math.log10(i)/power;
  const freq=[], gaps=[];
  let max=0;
  runs.forEach(row=>{
    const f=[null],g=[null];
    for(let i=1;i<=n;i++){
      f.push(row[i]/i);
      const d=Math.abs(2*row[i]-i);
      g.push(d);max=Math.max(max,d);
    }
    freq.push(f);gaps.push(g);
  });
  const limit=2*Math.ceil(max/2);
  const colors=runs.map((_,i)=>i===runs.length-1?gold:blue);
  $('.plot').innerHTML=graph(freq,'Доля орлов',xs,X,0,1,[0,.5,1],.5,colors)+
    graph(gaps,'Разница между числом орлов и решек',xs,X,0,limit,[0,limit/2,limit],0,colors);
  const h=runs.at(-1)[n];
  $('.read').innerHTML=`Серий — ${runs.length}. <span class="gold">В последней</span> орлов ${num(h)}, решек ${num(n-h)}.
   Доля орлов <b>${num(h/n,4)}</b>, разница <b>${num(Math.abs(2*h-n))}</b>.`;
}
run('one');
