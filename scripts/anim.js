// 骨架字动画工具。数据来自 strokes.export() 写出的 data.js；用法见 example/example.html
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), P=(t,a,b)=>cl((t-a)/(b-a)); // P：时间 t 在 a→b 之间走到几成
const ss=x=>x*x*(3-2*x), out=x=>1-(1-x)**3, inn=x=>x**3, io=x=>x<.5?4*x**3:1-(-2*x+2)**3/2;
// 预算弧长，用之前调一次
function prep(D){for(const s of Object.values(D.strokes)){s.s=[0];for(let i=1;i<s.c.length;i++)s.s[i]=s.s[i-1]+Math.hypot(s.c[i][0]-s.c[i-1][0],s.c[i][1]-s.c[i-1][1]);s.L=s.s.at(-1)}return D}
// 画多边形；F 是位移场 [x,y]→[x,y]，全部笔画共用同一个 F，缝就始终等宽
function trace(X,polys,F=p=>p){X.beginPath();for(const p of polys)for(const r of p){r.forEach((q,i)=>{const a=F(q);i?X.lineTo(...a):X.moveTo(...a)});X.closePath()}}
// 笔画上走到 b（0–1）处的位置和方向，用来让物件沿笔画走
function along(s,b){const u=b*s.L;let i=1;while(i<s.s.length-1&&s.s[i]<u)i++;const k=cl((u-s.s[i-1])/(s.s[i]-s.s[i-1]||1)),[a,c]=[s.c[i-1],s.c[i]];
  return{p:[a[0]+(c[0]-a[0])*k,a[1]+(c[1]-a[1])*k],th:Math.atan2(c[1]-a[1],c[0]-a[0]),w:s.w[i]}}
// 沿笔势显露 a→b 这一段；笔头细、后面逐渐吹满，grow 是吹满所需长度
function reveal(X,s,a,b,F=p=>p,grow=s.L*.5){if(b<=a)return;if(a<=0&&b>=1){trace(X,s.shape,F);return X.fill()}
  const A=a*s.L,B=b*s.L,l=[],r=[],n=Math.max(4,Math.ceil((B-A)/8));
  for(let i=0;i<=n;i++){const u=A+(B-A)*i/n,{p,th,w}=along(s,u/s.L);let g=1;if(b<1)g*=.05+.95*out(cl((B-u)/grow));if(a>0)g*=.05+.95*out(cl((u-A)/grow));
    const h=w*.66*g+2,q=F(p);l.push([q[0]-Math.sin(th)*h,q[1]+Math.cos(th)*h]);r.push([q[0]+Math.sin(th)*h,q[1]-Math.cos(th)*h])}
  X.save();trace(X,s.shape,F);X.clip();X.beginPath();[...l,...r.reverse()].forEach((q,i)=>i?X.lineTo(...q):X.moveTo(...q));X.fill();X.restore()}
// 浏览器里直接打开时循环播放；渲染时（网址带 #r）由 render.py 控制时间
function play(dur){if(location.hash.includes('r'))return;const t0=performance.now();(function l(){seek(((performance.now()-t0)/1000)%dur);requestAnimationFrame(l)})()}
