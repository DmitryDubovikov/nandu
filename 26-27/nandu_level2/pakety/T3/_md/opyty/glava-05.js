let box;
const kinds = ['Эклер','Корзиночка','Безе'];
const names = ['без эклеров','без корзиночек','без безе'];
const list = [0,0,1,1,1,2,2,2,2,2];
setup('<div class="cakes"></div><div class="math"></div><div class="row missing"></div>', () => {
  if (!get('.cakes button')) {
    kinds.forEach((name,k) => {
      const items = list.filter(n => n===k).map((_,i) => name+' '+(i+1));
      get('.cakes').append(buttons(items, name, i => toggle(list.indexOf(k)+i)));
    });
  }
  box = [];
  draw();
});
function toggle(i) {
  if (box.includes(i)) box = box.filter(j => j !== i);
  else if (box.length === 5) return say('В коробке уже пять пирожных. Вынь одно, чтобы заменить его.');
  else box.push(i);
  draw();
}
function draw() {
  all('.cakes button').forEach((b,i) => mark(b,box.includes(i)));
  const counts = kinds.map((_,k) => box.filter(i => list[i] === k).length);
  const miss = names.filter((_,i) => !counts[i]);
  get('.math').textContent = 'В коробке  ' + counts.join(' + ') + ' = ' + box.length;
  get('.missing').innerHTML = '';
  if (box.length < 5) return say('Выбрано ' + box.length + ' из 5. Готовую коробку проверим по трём спискам.');
  get('.missing').innerHTML = '<span class="tile blue">+1 коробка</span>' +
    miss.map(label => '<span class="tile gold">−1 '+label+'</span>').join('');
  if (!miss.length) return say('Есть все три вида. Коробка не попала ни в один список на вычёркивание.',true);
  if (miss.length === 1) return say('Эту коробку вычли один раз. Получилось 1 − 1 = 0, как и нужно. Попробуй обойтись без двух видов.');
  say('Коробку из пяти безе вычли дважды. Вернём её разок ⇒ 1 − 1 − 1 + 1 = 0.',true);
}
