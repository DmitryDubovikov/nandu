function words(pool) {
  return pool ? [...new Set(pool)].flatMap(d =>
    words(pool.replace(d,'')).map(w=>d+w)) : [''];
}
const shelf=words('1135');
let prefix;
setup('<div class="math head"></div><div class="row bar" aria-label="Места на полке"></div><div class="notelet">Золотая метка — восьмое место. Выбери блок с этой меткой.</div><div class="blocks"></div><div class="math path"></div><div class="row"><button type="button" class="back">На шаг назад</button></div>',()=>{
  prefix='';
  draw();
});
function draw() {
  const inside=shelf.filter(w=>w.startsWith(prefix));
  const skip=shelf.indexOf(inside[0]), local=8-skip;
  const done=inside.length===1;
  get('.notelet').textContent=done ? 'Осталось дописать единственную свободную цифру.' : 'Золотая метка — восьмое место. Выбери блок с этой меткой.';
  get('.head').textContent=prefix ? 'Начало '+prefix+' · место '+local+' из '+inside.length : 'Место 8 на полке';
  get('.back').disabled=!prefix;
  get('.back').onclick=()=>{prefix=prefix.slice(0,-1);draw();};
  get('.bar').style.gap='4px';
  get('.bar').innerHTML=shelf.map((w,i)=>'<span class="tile '+(i===7?'gold':w.startsWith(prefix)?'blue':'')+'" style="min-width:35px;padding:6px;font-size:16px;opacity:'+(w.startsWith(prefix)?1:0.4)+'">'+(i+1)+'</span>').join('');
  get('.path').textContent=done ? 'Место 8 → '+inside[0] : '8 − '+skip+' = '+local;
  if (done) {
    get('.blocks').replaceChildren();
    return say('В блоке остался один номер. Его соседи на полке — '+shelf[6]+' и '+shelf[8]+'.',true);
  }
  let n=0;
  const groups=[...new Set(inside.map(w=>w.slice(0,prefix.length+1)))].map(p=>{
    const start=n+1;
    n+=inside.filter(w=>w.startsWith(p)).length;
    return {p,start,end:n};
  });
  const row=buttons(groups.map(g=>g.p+'… · '+g.start+(g.start===g.end?'':'–'+g.end)), 'Начало номера и места в текущем блоке',i=>{
    const g=groups[i];
    if (g.start>local) return say('Этот блок начинается с места '+g.start+'. Место '+local+' раньше.');
    if (g.end<local) return say('Этот блок заканчивается на месте '+g.end+'. Место '+local+' дальше.');
    prefix=g.p;
    draw();
  });
  get('.blocks').replaceChildren(row);
  say(!prefix ? 'После первой единицы остаются три разные цифры. Почему блок с началом 1 длиннее остальных?' :
    'До блока уже пропущено '+skip+' номеров. Найди место '+local+' внутри него. Счёт снова идёт с 1.');
}
