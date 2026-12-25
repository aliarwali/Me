// Series logo: a Yemeni qamariya (coloured plaster window) whose rings are the "layers" of time. draw(c,t,o): t in seconds, o.mode 'intro'|'outro'|'full'.
(function(root){
const RINGS=[ // r0,r1,panes,colours
 [150,212,5,['#ffcf4a','#ff9d2e']],[226,300,9,['#e2433a','#ffb52e','#e2433a']],[314,386,13,['#1f8f8a','#38b56b']],[400,468,17,['#2456c4','#5b3fb0','#2f8fe0']]];
const ez=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
function pane(c,r0,r1,a0,a1){const m=(a0+a1)/2,g=.011*300/r1+.008;c.beginPath();c.arc(0,0,r0,a0+g,a1-g);const s=(r1-r0)*.42;
 c.lineTo(Math.cos(a1-g)*(r1-s),Math.sin(a1-g)*(r1-s));c.quadraticCurveTo(Math.cos(a1-g*2)*r1,Math.sin(a1-g*2)*r1,Math.cos(m)*(r1+4),Math.sin(m)*(r1+4));
 c.quadraticCurveTo(Math.cos(a0+g*2)*r1,Math.sin(a0+g*2)*r1,Math.cos(a0+g)*(r1-s),Math.sin(a0+g)*(r1-s));c.closePath()}
function window_(c,t){ // centred at the middle of the base line; radius 500
 c.save();
 const base=ez(t/.7);c.globalAlpha=base;
 const gl=c.createRadialGradient(0,-150,60,0,-150,760);gl.addColorStop(0,'rgba(255,196,90,'+(.42*ez((t-.5)/1.6))+')');gl.addColorStop(1,'rgba(255,170,60,0)');c.fillStyle=gl;c.fillRect(-900,-900,1800,1500);
 c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=40;c.shadowOffsetY=16;
 const pl=c.createLinearGradient(-500,-500,500,40);pl.addColorStop(0,'#fffaf0');pl.addColorStop(.55,'#f1e3cc');pl.addColorStop(1,'#cfb996');c.fillStyle=pl;
 c.beginPath();c.arc(0,0,506,Math.PI,0);c.lineTo(506,44);c.lineTo(-506,44);c.closePath();c.fill();c.shadowColor='transparent';c.shadowOffsetY=0;
 c.strokeStyle='#a98a5c';c.lineWidth=3;c.beginPath();c.arc(0,0,490,Math.PI,0);c.stroke();c.beginPath();c.arc(0,0,506,Math.PI,0);c.stroke();
 // brick-frieze zigzag on the sill, as on San'ani houses
 c.strokeStyle='#b0763a';c.lineWidth=5;c.beginPath();for(let i=0;i<=44;i++){const x=-484+i*22;c[i?'lineTo':'moveTo'](x,i%2?14:32)}c.stroke();
 RINGS.forEach(([r0,r1,n,cs],k)=>{for(let i=0;i<n;i++){const a0=Math.PI+i*Math.PI/n,a1=a0+Math.PI/n,d=.45+k*.42+Math.abs(i-(n-1)/2)/n*.5,v=ez((t-d)/.55),fl=Math.max(0,1-Math.abs(t-d-.45)/.4),tw=.06*Math.sin(t*1.7+i*1.3+k*2);
  pane(c,r0,r1,a0,a1);c.fillStyle='#4a4038';c.fill();c.globalAlpha=base*v;const m=(a0+a1)/2,g=c.createRadialGradient(Math.cos(m)*r0,Math.sin(m)*r0,4,Math.cos(m)*(r0+r1)/2,Math.sin(m)*(r0+r1)/2,(r1-r0)*1.05);
  const col=cs[(k===1?Math.min(i,n-1-i):i<n/2?i:n-1-i)%cs.length];g.addColorStop(0,'#fff6d8');g.addColorStop(.35,col);g.addColorStop(1,col);c.shadowColor=col;c.shadowBlur=22;c.fillStyle=g;c.fill();c.shadowBlur=0;
  c.globalAlpha=base*Math.min(1,fl*.7+tw+.06);c.fillStyle='#fff';c.fill();c.globalAlpha=base;pane(c,r0,r1,a0,a1);c.strokeStyle='rgba(90,60,30,.55)';c.lineWidth=2.5;c.stroke()}});
 // the heart: a half sun
 const h=ez((t-.2)/.6);c.fillStyle='#4a4038';c.beginPath();c.arc(0,0,136,Math.PI,0);c.closePath();c.fill();c.globalAlpha=base*h;const s=c.createRadialGradient(0,0,6,0,0,140);s.addColorStop(0,'#fffbe6');s.addColorStop(.5,'#ffd75c');s.addColorStop(1,'#f08a1c');c.fillStyle=s;c.shadowColor='#ffc040';c.shadowBlur=50;c.beginPath();c.arc(0,0,132,Math.PI,0);c.closePath();c.fill();c.shadowBlur=0;
 c.strokeStyle='#f7ead2';c.lineWidth=9;for(let i=1;i<7;i++){const a=Math.PI+i*Math.PI/7;c.beginPath();c.moveTo(Math.cos(a)*52,Math.sin(a)*52);c.lineTo(Math.cos(a)*134,Math.sin(a)*134);c.stroke()}c.beginPath();c.arc(0,0,50,Math.PI,0);c.stroke();c.restore()}
function gold(c,y,h){const g=c.createLinearGradient(0,y-h,0,y+h*.3);g.addColorStop(0,'#fff6d0');g.addColorStop(.5,'#ffcf62');g.addColorStop(1,'#d08a2e');return g}
function logo(c,t,o={}){const cx=o.x??540,cy=o.y??850,s=o.s??.86;c.save();c.translate(cx,cy);c.scale(s,s);c.translate(0,20*(1-ez(t/.8)));window_(c,t);c.restore();
 const a=ez((t-1.25)/.6);c.save();c.globalAlpha=a;c.direction='rtl';c.textAlign='center';c.shadowColor='rgba(0,0,0,.8)';c.shadowBlur=26;c.fillStyle=gold(c,cy+307,170);c.font="190px ArefRuqaa";c.fillText('طبقات اليمن',cx,cy+312+18*(1-a));
 c.globalAlpha=ez((t-1.7)/.6);c.fillStyle='#fdeed0';c.font='54px Amiri';c.fillText(o.tag||'حكاياتُ أرضٍ قديمة',cx,cy+425);c.restore()}
root.brand={logo,window_,gold,ez}})(typeof window==='undefined'?globalThis:window);
