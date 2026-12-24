const trays = [8, 11, 14, 17, 26, 29, 30];
let teacher, picked;
function draw() {
  const left = 135 - (teacher || 0), q = Math.floor(left / 4), r = left % 4;
  all('.teacher button').forEach((b,i) => mark(b, teacher === trays[i]));
  get('.math').textContent = (teacher ? '135 − ' + teacher + ' = ' : '') + left + ' = 4 · ' + q + ' + ' + r;
  const dots = Array.from({length:left}, (_,i) => {
    const x = 64 + 14 * Math.floor(i/4), y = 15 + 22 * (i%4);
    const fill = i >= 4*q ? '#ffbe57' : i%4 ? '#5eabed' : '#67d19c';
    return '<circle cx="'+x+'" cy="'+y+'" r="5" fill="'+fill+'"/>';
  });
  get('svg').innerHTML = [1,2,3,4].map((i) =>
    '<text x="44" y="'+(20+(i-1)*22)+'" text-anchor="end" font-size="15">'+i+'</text>').join('')+dots.join('');
  get('svg').setAttribute('aria-label','Полных четвёрок ' + q + ', остаток ' + r);
  get('.classroom').hidden = r !== 0;
  all('.classroom button').forEach((b,i) => {
    b.hidden = trays[i] === teacher;
    mark(b,picked.has(trays[i]));
  });
  if (!teacher) return say('В каждом полном столбике по четыре пирожка. Золотым отмечен остаток. Выбери поднос для учителей.');
  if (r) return say('Поднос даёт остаток '+teacher%4+' при делении на 4. После его удаления последняя четвёрка неполная. Какой остаток нужен у подноса?');
  const sum = [...picked].reduce((a,b)=>a+b,0);
  if (sum === q) return say([...picked].join(' + ')+' = '+q+'. Другому классу достанется '+(left-sum)+' = 3 · '+q+'. Все подносы целы!',true);
  if (sum > q) return say('Уже '+sum+', это больше одной доли на '+(sum-q)+'. Нажми на выбранный поднос, чтобы вернуть его.');
  say('Теперь четыре равные доли. Собрано '+sum+' из '+q+'. До одной доли не хватает '+(q-sum)+'.');
}
function reset() {
  teacher = null;
  picked = new Set();
  draw();
}
setup('<div class="teacher"></div><div class="math"></div><svg viewBox="0 0 560 98" role="img"></svg>' +
  '<div class="classroom"><div class="notelet">Подносы для класса, которому досталась одна доля</div></div>', reset);
get('.teacher').append(buttons(trays,'Поднос учителям',i=>{
  teacher = trays[i];
  picked.clear();
  draw();
}));
get('.classroom').append(buttons(trays,'Подносы первому классу',i=>{
  const n = trays[i];
  if (picked.has(n)) picked.delete(n); else picked.add(n);
  draw();
}));
reset();
