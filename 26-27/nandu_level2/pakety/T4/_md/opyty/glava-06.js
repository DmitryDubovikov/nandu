const places = ['Верхний', 'Средний слева','Средний справа','Нижний первый слева',
  'Нижний второй слева','Нижний третий слева','Нижний четвёртый слева'];
const mass = [2,1,6,3,4,18,24];
const coords = [[50,10],[25,50],[75,50],[12.5,90],[37.5,90],[62.5,90],[87.5,90]];
function coefficient(n,d) {
  for (let k=Math.min(n,d);k>1;k--) {
    if (n%k===0 && d%k===0) { n/=k; d/=k; break; }
  }
  return (n===1 ? 'x' : n+'x')+(d===1 ? '' : '/'+d);
}
function pick(i) {
  const ratios = i<0 ? [] : mass.map(n => coefficient(n,mass[i]));
  all('.tree button').forEach((b,j) => {
    const val = i<0 ? '?' : ratios[j];
    b.textContent = val;
    b.setAttribute('aria-label',places[j]+', '+val);
    b.classList.toggle('gold', j===i);
    mark(b,j===i);
  });
  get('.math').textContent = i<0 ? 'Выбери любой грузик' : 'Весь вес = '+coefficient(mass.reduce((a,b) => a+b,0),mass[i]);
  if (i<0) say('Нажми на грузик, чей вес хочешь обозначить буквой x.');
  else if (i===1) say('Получилось без дробей! На любом пути от x к другому грузику вес растёт на каждом шаге. Сколько раз надо взять x, чтобы получить 754 г?', true);
  else if (i===0) say('Верхний грузик вдвое тяжелее левого среднего. Поэтому для левого приходится делить x на 2. Попробуй выбрать грузик полегче.');
  else if (i===2) say('Верхний втрое легче выбранного. Поднявшись к нему, получим x/3. Где ещё легче?');
  else say('Чтобы подняться к среднему ряду, делим на '+(i%2===1 ? 3 : 4)+'. Получится '+ratios[i<5 ? 1 : 2]+'. Ищи грузик, от которого можно идти только умножая.');
}
function reset() { pick(-1); }
setup('<div class="tree" role="group" aria-label="Вес какого грузика обозначить через x" '+
  'style="position:relative;height:276px;max-width:540px;margin:auto">'+
  '<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;height:100%;margin:0">'+
  '<path d="M12.5,90L25,50L50,10L75,50L87.5,90M25,50L37.5,90M75,50L62.5,90" stroke="#8293a8" stroke-width="0.7" fill="none"/>'+
  '</svg></div><div class="math"></div>',reset);
coords.forEach(([x,y],i) => {
  const b = document.createElement('button');
  b.type = 'button';
  b.style.cssText = 'position:absolute;left:'+x+'%;top:'+y+'%;transform:translate(-50%,-50%);width:22%;max-width:90px;height:48px;padding:3px;font:18px var(--mono)';
  b.onclick = () => pick(i);
  get('.tree').append(b);
});
reset();
