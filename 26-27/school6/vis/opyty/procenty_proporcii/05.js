// Во всех трёх задачах первая пара — 4 и 16.
const xs = [4,8,16,2];
const ys = [x => 4*x, x => 64/x, x => 20-x];
const stories = [
  'Наливаем в бидон по 4 л в час. За x часов налили y литров. Постоянно частное y : x = 4.',
  'Разливаем 64 л из бидона поровну в x вёдер, по y литров. Постоянно произведение x × y = 64.',
  'В бидоне 20 л. Отлили x литров, осталось y литров. Постоянна сумма x + y = 20.'
];
let mode, count, guess;
const menu = buttons(['Бидон А', 'Бидон Б', 'Бидон В'], 'Выбери один сюжет', i => start(i));
const choices = buttons(['Частное', 'Произведение', 'Сумма'], 'Что постоянно?', i => { guess = i; draw(); });
function start(i) { mode = i; count = 1; guess = null; draw(); }
function draw() {
  Array.from(menu.children).forEach((b,i) => mark(b, mode === i));
  Array.from(choices.children).forEach((b,i) => mark(b, i === guess));
  const yy = xs.map(ys[mode]);
  const rows = [xs,yy,xs.map((v,i)=>yy[i]/v),xs.map((v,i)=>v*yy[i]),xs.map((v,i)=>v+yy[i])];
  const labels = ['x','y','y : x','x × y','x + y'];
  get('.grid').innerHTML = rows.map((values,i) => {
    const ok = count>1 && values.slice(0,count).every(v => v===values[0]);
    return `<div style="display:grid;grid-template-columns:1.2fr repeat(4,1fr);gap:4px;margin:4px auto;max-width:480px;text-align:center">
       <b style="padding:4px">${labels[i]}</b>
       ${values.map((v,j) => `<span style="padding:4px;background:${i===guess+2 && guess!==null ? '#193b5b' : '#1a2635'};color:${ok && j<count ? '#7ce4b5' : 'inherit'}">${i===0 || j<count ? String(v).replace('.',',') : '?'}</span>`).join('')}</div>`;
  }).join('');
  get('.next').disabled = count===xs.length;
  get('.story').textContent = count===xs.length ? stories[mode] : '';
  const correct = mode===guess;
  say(count===1 ? 'Одна пара подходит ко всем трём правилам. Выбери, что хочешь проверить.' :
    guess===null ? 'Сравни числа внутри каждой строки. Где они одинаковы?' :
    correct ? (count<4 ? 'Пока всё сходится. Сможешь предсказать следующее значение y для x = '+xs[count]+'?' :
      'Верно! Теперь выбери другой бидон и сравни те же строки.') :
    'В выбранной строке уже есть два разных числа. Проверь другую догадку.', count>1 && correct);
}
setup(`<div class="menu"></div><div class="grid" style="margin-top:13px"></div>
  <div class="notelet">Что останется постоянным?</div><div class="choices"></div>
  <div class="row"><button type="button" class="next">Открыть столбец</button></div><div class="notelet story"></div>`, () => start(0));
get('.menu').append(menu); get('.choices').append(choices);
get('.next').onclick = () => { count++; draw(); };
