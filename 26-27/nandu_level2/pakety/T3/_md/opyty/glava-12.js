const paint = {'К':'#ed8080','Б':'#edf3fa','С':'#65b0ff','З':'#74d6a1','Ж':'#f2d04b','Ф':'#cda0fc'};
let shown, choices, reflections;
setup('<svg viewBox="0 0 480 133" role="img" aria-label="Шесть мест на подоконнике"></svg>' +
  '<div class="notelet">К — красная, Б — белая, С — синяя, З — зелёная, Ж — жёлтая, Ф — фиолетовая.</div>' +
  '<div class="places"></div><div class="actions"><div class="row"><button type="button" class="undo">Шаг назад</button>' +
  '<button type="button" class="mirror">Отразить ряд</button></div></div>', () => {
  if (!get('.places button')) {
    get('.places').append(buttons([1,2,3,4,5,6], 'Поставить вазу на место', i => pick(i)));
    get('.undo').onclick = () => {choices.pop(); reflections=0; draw();};
    get('.mirror').onclick = () => {reflections++; draw();};
  }
  Object.assign(get('.places .row').style, {display:'grid',gridTemplateColumns:'repeat(6, 1fr)',gap:0,maxWidth:'570px',margin:'8px auto',justifyItems:'center'});
  choices = [];
  reflections = 0;
  draw();
});
function pick(i) {
  if (shown[i]) return say('Место '+(i+1)+' уже занято. Выбери свободное место или вернись на шаг назад.');
  if (choices.length === 0 && i===1) return say('Здесь белая ваза станет соседкой красной. Выбери другое место.');
  if (choices.length === 2 && Math.abs(i-choices[1])===1) return say('Здесь зелёная окажется рядом с синей. Выбери другое место.');
  choices.push(i);
  draw();
}
function draw() {
  const full = choices.length === 3;
  shown = ['К','','','','',''];
  choices.forEach((pos,j) => {shown[pos]='БСЗ'[j];});
  if (full) {
    for (const v of 'ЖФ') shown[shown.indexOf('')] = v;
    if (reflections%2) shown.reverse();
  }
  get('.mirror').disabled = !full;
  get('.undo').disabled = !choices.length;
  get('.undo').textContent = reflections ? 'К выбору зелёной' : 'Шаг назад';
  all('.places button').forEach((b,i) => {
    b.disabled = full;
    mark(b,!!shown[i]);
  });
  get('svg').setAttribute('aria-label',shown.map(v => v || 'свободно').join(', '));
  get('svg').innerHTML = shown.map((v,i) => {
    const color = paint[v] || '#72869a';
    return '<g transform="translate('+(40+i*80)+' 4)">' +
      '<path d="M-13 7H13L10 31Q39 54 16 87H-16Q-39 54-10 31Z" fill="'+color+'" fill-opacity="'+(v ? '.3' : '.04')+'" stroke="'+color+'" stroke-width="2"/>' +
      '<text y="65" text-anchor="middle" font-size="20" style="fill:'+color+'">'+(v||'·')+'</text>' +
      '<text y="114" text-anchor="middle" font-size="17">'+(i+1)+'</text></g>';
  }).join('');
  if (!full) return say(['Красная уже на месте 1. Куда поставишь белую?', 'Выбери место для синей.', 'Теперь выбери место для зелёной.'][choices.length]);
  const pos = v => shown.indexOf(v)+1;
  const gap = (a,b) => Math.abs(pos(a)-pos(b));
  if (!reflections) return say('Жёлтая и фиолетовая заняли два оставшихся места. Где окажутся красная и белая после отражения?');
  say((reflections%2 ? 'Красная теперь на месте 6. ' : 'Вернулись все шесть ваз! ') +
    'Шагов от красной до белой '+gap('К','Б')+', от синей до зелёной '+gap('С','З')+'. Расстояния сохранились.',true);
}
