const lengths = [12,24,48], scales = [200,400,800,1600];
let metres, n;
const paths = buttons(lengths.map(v => v+' м'), 'Длина дорожки', i => { metres = lengths[i]; draw(); });
const plans = buttons(scales.map(v => '1 : '+v), 'Масштаб плана', i => { n = scales[i]; draw(); });
const ticks = Array.from({length:25}, (_,i) => {
  const x = 20 + i*20;
  return `<path d="M${x} 67 v${i%3 ? 6 : 12}" stroke="#8fa0b7"/>${i%3 ? '' : `<text x="${x}" y="98" text-anchor="middle">${i}</text>`}`;
}).join('');
function draw() {
  Array.from(paths.children).forEach((b,i) => mark(b, lengths[i] === metres));
  Array.from(plans.children).forEach((b,i) => mark(b, scales[i] === n));
  const cm = metres * 100 / n;
  const best = scales.find(v => metres * 100 / v <= 6);
  get('svg').innerHTML = `<text x="20" y="18">Место на плане</text>
    <path d="M20 34 V25 H140 V34 M140 25 V82" fill="none" stroke="#ffcd75" stroke-width="2"/>
    <rect x="20" y="39" height="19" width="${Math.min(6,cm)*20}" fill="#53c8a4"/>
    <rect x="140" y="39" height="19" width="${Math.max(0,cm-6)*20}" fill="#e56e74"/>
    <path d="M20 67 H500" stroke="#8fa0b7"/>${ticks}`;
  get('.math').textContent = `${metres*100} см : ${n} = ${String(cm).replace('.',',')} см`;
  say(cm>6 ? 'Красный конец не поместился. Как уменьшить длину на плане?' :
      n>best ? 'Поместилась с запасом. Попробуй изобразить её крупнее.' :
      'Поместилась точно! Из предложенных масштабов это самый крупный из тех, что подходят.', best === n);
}
setup(`<div class="paths"></div><div class="plans"></div><svg viewBox="0 0 520 105" role="img" aria-label="Длина дорожки на плане и граница в шесть сантиметров"></svg>
  <div class="notelet">Условная линейка в сантиметрах на плане</div><div class="math"></div>`, () => {
  metres = 24; n = 200; draw();
});
get('.paths').append(paths);
get('.plans').append(plans);
