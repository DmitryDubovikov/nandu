const angles = [60, 120, 30, 150, 90, 20, 160, 70, 110];
let k, left;
const initial = () => { k = 0; left = false; draw(); };

function draw() {
  const a = angles[k], target = left ? 180 - a : a, start = left ? 180 : 0;
  const pt = (angle, r) => [250 + r * Math.cos(angle * Math.PI / 180),
                           238 - r * Math.sin(angle * Math.PI / 180)];
  const scale = ['#88bfff', '#76d7b5'];
  const base = side => side ? 'слева' : 'справа';
  let s = '<path d="M40 238 A210 210 0 0 1 460 238Z" fill="#182637" stroke="#8397af"/>';
  for (let i = 0; i <= 180; i += 2) {
    const end = i % 10 === 0 ? 196 : 204;
    s += `<path d="M${pt(i,210)} L${pt(i,end)}" stroke="#91a5bd"/>`;
  }
  s += `<path d="M250 238 L${pt(start,72)} A72 72 0 0 ${left ? 1 : 0} ${pt(a,72)}Z"
       fill="#f0a83c" fill-opacity=".24" stroke="#f0a83c"/>
       <path d="M${pt(start,223)} L250 238 L${pt(a,226)}" stroke="#f0a83c" stroke-width="3" fill="none"/>
       <circle cx="250" cy="238" r="4" fill="#f0a83c"/>`;
  for (let i = 0; i <= 180; i += 10) {
    for (let j = 0; j < 2; j++) {
      const [x,y] = pt(i, j ? 144 : 182);
      const v = j ? 180 - i : i;
      // У внутренней шкалы прореживаем подписи около выбранного деления.
      if (j && i!==a && (i%20 || Math.abs(i-a)===10)) continue;
      s += `<text x="${x}" y="${y+(i===0||i===180 ? -5 : 5)}"
           text-anchor="middle" font-size="${i===a ? 16 : 14}" fill="${scale[j]}"
           stroke="#182637" stroke-width="3" paint-order="stroke">${v}</text>`;
    }
  }
  const svg = get('svg');
  svg.innerHTML = s;
  svg.setAttribute('aria-label', `Начало ${base(left)}. На внешней шкале ${a}, на внутренней ${180-a}.`);
  const choices = [...new Set([a,180-a,90])].sort((x,y) => x-y);
  if (target===90) choices.splice(0,1,80,90,100);
  get('.answers').replaceChildren(buttons(choices.map(n=>n+'°'), 'Чему равен угол?', (i,b) => {
    all('.answers button').forEach(btn=>mark(btn,btn===b));
    if (choices[i]!==target) return say(target===90 ?
      'Верхнее деление делит развёрнутый угол пополам.' :
      `Поищи ноль ${base(left)} и иди по шкале того же цвета.`);
    say(target===90 ? 'Верно! На верхнем делении обе шкалы показывают 90°.' :
      `Верно, ${target}°. Начали ${base(left)}, отсчитали по ${left ? 'внутренней' : 'внешней'} шкале. По другую сторону луча осталось ${180-target}°.`, true);
  }));
  say('От какого нуля идёт жёлтая сторона? Выбери величину закрашенного угла.');
}
setup('<svg viewBox="0 0 500 252" role="img"></svg><div class="answers"></div><div class="actions"></div>', initial);
get('.actions').append(buttons(['Сменить начальную сторону','Другой наклон'], 'Поменять условие', i=>{
  if (i) k=(k+1)%angles.length; else left=!left;
  draw();
}));
