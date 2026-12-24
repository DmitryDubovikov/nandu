const colors = 'СБСКБСБСКБ';
const paint = {С:'#6b7a8c', Б:'#e9eef4', К:'#d9484c'};
function compare(d) {
  let mismatch = -1;
  let svg = '';
  for (let i = 0; i < colors.length; ++i) {
    const x = 6 + 40*i;
    const partner = i+d;
    if (partner < colors.length && d > 0) {
      const same = colors[i] === colors[partner];
      if (!same && mismatch < 0) mismatch = i;
      svg += '<g transform="translate('+(x+40*d)+',58)"><text x="17" y="7" font-size="19" '+
             'style="fill:'+(same?'#5fd38d':'#ff9898')+'">'+(same?'=':'≠')+'</text></g>';
    }
    const tile = '<rect width="34" height="28" rx="3" fill="'+paint[colors[i]]+'"/>'+
      '<text x="17" y="20" font-size="16" font-weight="700" style="fill:'+
      (colors[i]==='Б'?'#172131':'white')+'">'+colors[i]+'</text>';
    svg += '<g transform="translate('+x+',17)"><text x="17" y="-4">'+(i+1)+'</text>'+tile+'</g>'+
      '<g transform="translate('+(x+d*40)+',74)">'+tile+'<text x="17" y="44">'+(i+1)+'</text></g>';
  }
  get('svg').innerHTML = svg;
  get('svg').setAttribute('aria-label','Сверху дорожка, снизу её копия со сдвигом на '+d+'.');
  all('.row button').forEach((b,i)=>mark(b,i+1===d));
  if (d===0) say('Выбери сдвиг. Сравни верхнюю плиту и нижнюю в каждой паре.');
  else if (mismatch>=0) {
    const j = mismatch+d;
    say((mismatch>0?'Первая пара совпала, но дальше есть различие. ':'')+
        'Сверху плита '+(j+1)+' ('+colors[j]+'), снизу копия плиты '+(mismatch+1)+' ('+colors[mismatch]+'). Такой сдвиг не годится.');
  } else say('Все пять пар совпали! Почему красная плита не даёт взять сдвиг короче?',true);
}
setup('<svg viewBox="0 0 606 124" role="img" text-anchor="middle" font-size="14" style="max-width:710px"></svg>'+
      '<div class="notelet">На сколько плит сдвинуть копию вправо?</div><div class="choices"></div>',()=>compare(0));
get('.choices').append(buttons([1,2,3,4,5],'Сдвиг вправо',i=>compare(i+1)));
compare(0);
