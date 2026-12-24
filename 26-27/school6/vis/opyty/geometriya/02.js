let radius;
function redraw(r) {
  const R = r * 30, y = 164, m = 246, d = 90;
  const left = m - d, right = m + d;
  const n = r<3 ? 0 : r===3 ? 1 : 2;
  const dot = (x,y,color) => `<circle cx="${x}" cy="${y}" r="5" fill="${color}"/>`;
  let s = `<path d="M${left} ${y}H${right}" stroke="#dae4f1" stroke-width="2"/>`;
  for (const [x,name,color] of [[left,'A','#7eb9ff'],[right,'B','#ffbd57']]) {
    s += `<circle cx="${x}" cy="${y}" r="${R}" stroke="${color}" stroke-width="2.5" fill="none"/>
      ${dot(x,y,color)}<text x="${x}" y="${y+23}" fill="${color}" text-anchor="middle">${name}</text>`;
  }
  if (!n) {
    s+=`<path d="M${left+R} ${y} H${right-R}" stroke="#fa7676" stroke-width="5"/>`;
  } else if (n===1) {
    s+=dot(m,y,'#68e0a4');
  } else {
    const h=Math.sqrt(R*R-d*d);
    s+=`<path d="M${m} ${y-h-18} V${y+h+18}" stroke="#68e0a4" stroke-width="2"/>
       ${dot(m,y-h,'#68e0a4')}${dot(m,y+h,'#68e0a4')}${dot(m,y,'#edf3ff')}
       <text x="${m+6}" y="${y-h-19}">M</text><text x="${m+6}" y="${y+h+30}">N</text>`;
  }
  get('svg').innerHTML=s;
  get('svg').setAttribute('aria-label',`Радиус ${r} см. Общих точек у окружностей — ${n}.`);
  get('.math').textContent=`${r} + ${r} ${['<','=','>'][n]} 6`;
  say(n===0 ? `Между окружностями ещё ${6-2*r} см. Увеличь раствор.` :
    n===1 ? 'Окружности коснулись. Есть одна общая точка, но какую прямую через неё провести?' :
    'Общих точек две. Измени раствор так, чтобы их осталось две. Сдвинется ли зелёная прямая?', n===2);
}
setup('<svg viewBox="0 0 492 328" role="img"></svg><div class="math"></div>', () => {
  if (!radius) radius=slider('Радиус, см',1,5,redraw);
  radius(2);
});
