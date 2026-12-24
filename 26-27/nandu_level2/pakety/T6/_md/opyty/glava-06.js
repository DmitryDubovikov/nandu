const doors = ['57','67','58','68'];
const pos = {1:[34,143],2:[137,143],3:[240,39],4:[308,143],5:[412,39],6:[412,247],7:[412,143],8:[516,143]};
const chosen = new Set();
let sawCircle;
function draw() {
  const circle = chosen.size === 4;
  const degree = n => [...chosen].filter(e => e.includes(n)).length;
  const active = circle ? '#f2686c' : '#f0a83c';
  let svg = '';
  for (const e of ['12','23','26','34','35','45','46',...doors]) {
    const [x,y] = pos[e[0]], [u,v] = pos[e[1]];
    const highlight = chosen.has(e);
    svg += `<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${highlight?active:'#627488'}" stroke-width="${highlight?6:3}"/>`;
  }
  for (const [n,[x,y]] of Object.entries(pos)) {
    svg += `<circle cx="${x}" cy="${y}" r="22" stroke="${degree(n)?active:'#cfdae6'}" stroke-width="3" fill="#142133"/>
      <text x="${x}" y="${y+7}" text-anchor="middle" font-size="21">${n}</text>`;
  }
  get('svg').innerHTML = svg;
  all('.doors button').forEach((b,i) => mark(b,chosen.has(doors[i])));
  get('.math').textContent = `У зала 7 выбрано ${degree('7')} из 2 · у зала 8 выбрано ${degree('8')} из 2`;
  if (circle) {
    sawCircle = true;
    return say('Замкнулся круг! У 5 и 6 обе соседние позиции заняты, остальные залы уже не пристроить. Сними одну отметку повторным нажатием.');
  }
  if (chosen.size===3) {
    const end = degree('7')===1?'7':'8';
    const middle = end==='7'?'8':'7';
    const last = chosen.has('5'+end)?'5':'6';
    const start = last==='5'?'6':'5';
    const chain = [start,middle,last,end].join(' → ');
    return say(sawCircle ? `Получился конец обхода ${chain}. Из зала 4 можно войти в ${start}, а зал ${end} будет последним.` :
      `Сейчас зал ${end} на конце цепочки. Что случится, если добавить его вторую дверь?`,sawCircle);
  }
  if (sawCircle) return say('Собери цепочку из трёх дверей. Для одного зала выбери обе двери, для другого одну.');
  if (chosen.size===0) return say('Отметь двери, через которые группа вошла бы в залы 7 и 8 и вышла бы из них.');
  say(`В зале ${degree('7')<2?'7':'8'} нужны и вход, и выход. Добавь ещё дверь.`);
}
function reset() {
  chosen.clear();
  sawCircle = false;
  draw();
}
setup('<svg viewBox="0 0 550 285" style="max-width:500px" role="img" aria-label="Музей и выбранные двери"></svg>' +
  '<div class="doors"></div><div class="math"></div>', reset);
get('.doors').append(buttons(doors.map(e => e[0]+'–'+e[1]),'Двери между залами',i => {
  const edge = doors[i];
  if (chosen.has(edge)) chosen.delete(edge); else chosen.add(edge);
  draw();
}));
reset();
