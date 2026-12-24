let values, selected;
const found = new Set();
function draw() {
  const [a,b,c,d] = values;
  const ok = a*d === b*c;
  all('.cards button').forEach((btn,i) => {
    const v = values[i], edge = i===0 || i===3;
    btn.textContent = v;
    btn.setAttribute('aria-label', `Место ${i+1}, число ${v}`);
    btn.style.color = edge ? '#ffc368' : '#87c7fc';
    btn.style.fontWeight = i===selected ? '700' : '400';
    mark(btn, i===selected);
  });
  get('.cmp').textContent = ok ? '=' : '≠';
  get('.math').textContent = `${a} × ${d} = ${a*d}         ${b} × ${c} = ${b*c}`;
  if (ok) found.add(`${a} : ${b} = ${c} : ${d}`);
  get('.found').textContent = `Найдено разных записей — ${found.size}`;
  get('.list').replaceChildren(...Array.from(found, entry => {
    const el = document.createElement('span');
    el.style.padding = '0 10px';
    el.textContent = entry;
    return el;
  }));
  if (selected !== null) say(`Выбрано число ${values[selected]}. Нажми другую карточку для обмена или эту же для отмены.`);
  else if (!ok) say('Произведения не совпали. Какое число надо поставить в пару к четвёрке, чтобы получить 60?');
  else if (found.size === 8) say('Ты нашёл все восемь записей! Как убедиться, что девятой нет?', true);
  else say('Крайние и средние дали одинаковое произведение. Попробуй ещё одну перестановку.', true);
}
setup(`<div class="notelet">Для обмена нажми две карточки. Золотые места — крайние, синие — средние.</div>
  <div class="row cards"><button type="button"></button> : <button type="button"></button>
    <b class="cmp" style="min-width:22px;text-align:center"></b>
    <button type="button"></button> : <button type="button"></button></div>
  <div class="math"></div><div class="notelet found"></div><div class="row list"></div>`, () => {
  values = [4,15,6,10]; selected = null; found.clear(); draw();
});
all('.cards button').forEach((btn,i) => btn.onclick = () => {
  if (selected===null) selected = i;
  else {
    [values[i], values[selected]] = [values[selected], values[i]];
    selected = null;
  }
  draw();
});
