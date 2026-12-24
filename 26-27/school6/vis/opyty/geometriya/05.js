let height, mode, setHeight;
const unit=18, x=200, y=210, l=4, r=9;
const point=(u,v)=>[x+u*unit,y-v*unit];
const blue='#81bdff', gold='#ffc265', green='#6de3a4';
const line=(a,b,c,w=2,dash='')=>`<path d="M${a} L${b}" stroke="${c}" stroke-width="${w}" stroke-dasharray="${dash}"/>`;
function draw(h) {
  height=h;
  const A=point(0,h),B=point(-l,0),C=point(r,0), D=point(0,0);
  const H=point(0,l*r/h), O=point((r-l)/2,(h-l*r/h)/2);
  const radius=Math.hypot(O[0]-B[0], O[1]-B[1]);
  const vertex=h===6;
  let s='';
  if (!mode) {
    s+=`<circle cx="${O[0]}" cy="${O[1]}" r="${radius}" stroke="${blue}" stroke-width="2" fill="#74b9ff" fill-opacity=".045"/>`;
    for (const p of [A,B,C]) s+=line(O,p,blue,1.7,'6 4');
  }
  s+=`<path d="M${B} L${A} L${C} Z" fill="#ffd281" fill-opacity=".08" stroke="#eef4ff" stroke-width="2.5"/>`;
  s+=line(A,D,gold,2,'6 4')+`<path d="M200 201 H209 V210" fill="none" stroke="${gold}"/>`;
  if (mode) {
    s+=line(A,D,green);
    if(h<6) s+=line(A,H,green,2,'5 4');
    for (const [p,q] of [[B,C],[C,B]]) {
      const dx=q[0]-A[0], dy=q[1]-A[1];
      const t=((p[0]-A[0])*dx+(p[1]-A[1])*dy)/(dx*dx+dy*dy);
      const f=[A[0]+t*dx,A[1]+t*dy];
      if (t<0) s+=line(A,f,'#adbccd',2,'5 4');
      s+=line(p,f,green);
      if (h<6) s+=line(f,H,green,2,'5 4');
    }
  }
  if (vertex) {
    const u=10/Math.hypot(4,6),v=10/Math.hypot(9,6);
    s+=`<path d="M${A} l${-4*u} ${6*u} l${9*v} ${6*v} l${4*u} ${-6*u}" stroke="${gold}" fill="none" stroke-width="2"/>`;
  }
  for (const [p,name,col,dx,dy] of [[O,'O',blue,12,vertex?23:6],[H,vertex?'A = H':'H',green,-13,-9]]) {
    s+=`<circle cx="${p[0]}" cy="${p[1]}" r="5" fill="${col}"/>
        <text x="${p[0]+dx}" y="${p[1]+dy}" fill="${col}" text-anchor="${dx<0?'end':'start'}"
           stroke="#131a25" paint-order="stroke" stroke-width="3" font-weight="600">${name}</text>`;
  }
  if(!vertex) s+=`<text x="185" y="${A[1]-6}" fill="${gold}">A</text>`;
  get('svg').innerHTML=s;
  all('.modes button').forEach((b,i)=>mark(b,i===mode));
  const seeHeights = mode ? 'Проследи за продолжениями высот до точки H.' :
    'Выбери «Показать высоты» и проследи за их продолжениями.';
  const msg = vertex ? 'Угол A прямой. O попал в середину длинной стороны, H совпал с A.' :
    h<6 ? 'Угол A тупой. O и H снаружи. '+seeHeights :
    'Угол A острый. Обе точки внутри треугольника. Попробуй уменьшить высоту.';
  get('svg').setAttribute('aria-label','Высота делит основание на отрезки 4 и 9. '+msg);
  say(msg,vertex);
}
setup(`<div class="modes"></div>
  <svg viewBox="0 0 490 394" role="img" style="max-width:460px"></svg>
  <div class="notelet">O — центр описанной окружности. H — ортоцентр. Высота делит основание на 4 и 9 клеток.</div>`, ()=>{
  mode=0;
  if (!setHeight) setHeight=slider('Высота',4,10,draw);
  setHeight(8);
});
get('.modes').append(buttons(['Показать окружность','Показать высоты'],'Чертёж',i=>{mode=i;draw(height);}));
draw(height);
