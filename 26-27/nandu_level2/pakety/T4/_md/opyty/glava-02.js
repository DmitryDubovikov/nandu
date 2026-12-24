const flags = [2,3,6,7,8];
const coords = [[40,40],[145,40],[250,40],[250,145],[250,250],[145,250],[40,250],[40,145]];
let corner, phase;

function draw() {
  const total = 46 + corner;
  const s = total / 4;
  const fill = phase === 'walls';
  const values = [4, fill ? s-4-1 : null, 1, fill ? s-1-5 : null, 5,
    fill ? s-5-corner : null, corner, fill ? s-corner-4 : null];
  const chart = get('svg');
  chart.innerHTML = '<path d="M40,40H250V250H40Z" fill="none" stroke="#586c83" stroke-width="5"/>' +
    coords.map(([x,y], i) => {
      const n = values[i];
      const repeat = n && values.filter(v => v === n).length > 1;
      const col = repeat ? '#ff8887' : i === 6 ? '#ffd17b' : i%2 ? '#8ccaff' : '#d9e5ef';
      return '<g transform="translate('+x+' '+y+')"><rect x="-26" y="-26" width="52" height="52" rx="4" stroke="'+col+
        '" stroke-width="2" fill="'+(repeat ? '#532932' : '#152334')+'"/><text text-anchor="middle" y="8" font-size="24" style="fill:'+col+'">'+
        (n || (i===6 ? 'x' : '·'))+'</text></g>';
    }).join('') + '<text x="145" y="154" text-anchor="middle" font-size="23">'+
      (phase==='division' || fill ? 'S = '+s : 'S = ?')+'</text>';
  chart.setAttribute('aria-label', 'От левого верхнего угла по часовой стрелке: '+values.map(n => n || 'пусто').join(', '));
  all('.choose button').forEach((b,i) => mark(b,flags[i]===corner));
  all('.predict button').forEach(b => { b.disabled = phase!=='guess'; });
  get('.check').disabled = phase!=='division';
  get('.math').textContent = corner ? '36 + 4 + 1 + 5 + '+corner+' = '+total : 'Сумма четырёх стен';
  if (!corner) say('Поставь свободный флаг на нижнюю левую башню.');
  else if (phase==='guess') say('К 36 прибавили четыре угловых номера ещё раз. Разделится ли '+total+' на 4 без остатка?');
  else if (phase==='division') say('Да, на каждой стене нужно '+s+'. Вычти из этого числа угловые номера. Проверь средние флаги.');
  else if (phase==='reject') say('Верно, '+total+' не делится на 4. Попробуй другой номер углового флага.', true);
  else if (new Set(values).size !== 8) say('Суммы равны, но для двух башен нужен флаг 5, и ещё для двух нужен флаг 6. Поменяй угол.');
  else say('Каждая стена даёт '+s+', все номера разные. Проверь, бывает ли так, что суммы равны, а флаги повторяются.', true);
}
function reset() {
  corner = null;
  phase = 'start';
  draw();
}
setup('<div class="choose"></div><svg viewBox="0 0 290 290" role="img" style="max-width:275px"></svg>'+
  '<div class="math"></div><div class="predict"></div><div class="row"><button class="check" type="button">Проверить средние флаги</button></div>', reset);
get('.choose').append(buttons(flags,'Угловой флаг',i => {
  corner = flags[i]; phase = 'guess'; draw();
}));
get('.predict').append(buttons(['Делится на 4','Не делится'], 'Деление суммы стен', i => {
  const total = 46 + corner;
  if ((total%4===0) !== (i===0)) {
    const k = Math.floor(total / 4);
    say('Проверь ещё раз. '+k+' · 4 = '+(4*k)+', '+(k+1)+' · 4 = '+(4*k+4)+'. А у нас '+total+'.');
    return;
  }
  phase = i===0 ? 'division' : 'reject';
  draw();
}));
get('.check').onclick = () => { phase='walls'; draw(); };
reset();
