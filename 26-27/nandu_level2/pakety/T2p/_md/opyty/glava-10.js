let shift;
function draw(n) {
  const X=50+40*n, left=2*n, right=20-left;
  const marks=Array.from({length:11},(_,i)=>`<path d="M${50+i*40} 193v15" stroke="#cfdae6" stroke-width="2"/>`).join('');
  get('svg').innerHTML = `<g text-anchor="middle" font-size="20">
    <polygon points="50,200 250,40 ${X},200" fill="#5ba8f5" fill-opacity=".36" stroke="#5ba8f5" stroke-width="2.5"/>
    <polygon points="${X},200 250,40 450,200" fill="#5fd38d" fill-opacity=".3" stroke="#5fd38d" stroke-width="2.5"/>
    <path d="M250 40V200 M250 188h12v12" fill="none" stroke="#f0a83c" stroke-width="2" stroke-dasharray="4 3"/>
    ${marks}<circle cx="${X}" cy="200" r="6" fill="#f0a83c"/>
    <text x="50" y="234">A</text><text x="450" y="234">E</text>
    <text x="250" y="27">B</text><text x="${X}" y="234">F</text></g>`;
  get('.math').textContent=`S(ABF) = ${n} · 4 : 2 = ${left} см²\nS(FBE) = ${10-n} · 4 : 2 = ${right} см²`;
  if (left===4*right) say('Получилось! Площади 16 и 4 относятся как основания 8 и 2. Синий треугольник занимает 4 из 5 равных долей всего треугольника.',true);
  else if (left > 4*right) say('Синяя площадь больше даже четырёх зелёных. Подвинь F к A.');
  else if (right===4*left) say('Сейчас зелёная площадь вчетверо больше синей. Нужна обратная картина.');
  else say('Сравни длины AF и FE. Высота из B у двух треугольников одна, её длина 4 см.');
}
setup('<svg viewBox="0 0 500 244" role="img" aria-label="Отрезок BF делит треугольник ABE на синий и зелёный"></svg><div class="math" style="white-space:pre-line"></div>',()=>{if(shift) shift(5);});
shift=slider('AF, см',1,9,draw);
shift(5);
