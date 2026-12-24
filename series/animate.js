// Renders the shots of an episode's build/film.json. Usage: node animate.js EPISODE_DIR [--stills] [shot ids...]
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process'),B=require('path').resolve(process.argv[2])+'/build';
const film=JSON.parse(fs.readFileSync(B+'/film.json')),FPS=24,arg=process.argv.slice(3),stills=arg.includes('--stills'),ids=arg.filter(a=>/^\d+$/.test(a)).map(Number);
const inPage=()=>{
 const cv=document.querySelector('canvas'),c=cv.getContext('2d');let S;
 window.load=async s=>{S=s;for(const l of s.layers){if(l.motes)continue;if(l.rain){let z=l.rain*7919+s.id;const R=()=>(z=(z*16807)%2147483647)/2147483647;l.d=Array.from({length:l.rain},()=>[R(),R(),R(),R()]);continue}
   l.im={};await Promise.all(Object.entries(l.imgs).map(async([k,v])=>{const i=new Image();i.src=URL.createObjectURL(new Blob([v],{type:'image/svg+xml'}));await i.decode();l.im[k]=await createImageBitmap(i)}));
   l.f=new Function('t','q','e','return '+(l.fx||'({})'));l.g=new Function('t','q','return '+(l.pick||'null'))}
  s.c=new Function('t','q','return '+s.cam)};
 window.draw=n=>{const s=S,t=n/24,u=n/(s.n-1),q=u*u*(3-2*u),cam=s.c(t,q);c.setTransform(1,0,0,1,0,0);c.fillStyle='#041018';c.fillRect(0,0,1080,1920);
  s.layers.forEach((l,li)=>{c.save();if(li<s.layers.length-1){const hw=540/cam.z,hh=960/cam.z,x=Math.min(1080-hw,Math.max(hw,cam.x)),y=Math.min(1920-hh,Math.max(hh,cam.y));c.translate(540,960);c.scale(cam.z,cam.z);c.translate(-x,-y)}
   if(l.motes){const[x0,y0,x1,y1]=l.box,w=x1-x0,h=y1-y0;c.fillStyle=l.col;for(let i=0;i<l.motes;i++){const a=(i*.61803)%1,b=(i*.7548777)%1,d=(i*.569840)%1,y=y0+(((b*h+t*l.vy*(.5+d))%h)+h)%h,x=x0+(((a*w+t*l.vx*(.5+d)+Math.sin(t*.9+i)*26)%w)+w)%w;c.globalAlpha=(.25+.55*d)*(.6+.4*Math.sin(t*3+i*2.1));c.beginPath();c.arc(x,y,l.size*(.4+d),0,7);c.fill()}c.restore();return}
   if(l.rain){const[x0,y0,x1,y1]=l.box,w=x1-x0,h=y1-y0+80;if(l.win){const[k,a,b]=l.win;c.translate(a,b);c.scale(k,k);c.clip(new Path2D('M90 640V330a190 190 0 0 1 380 0V640Z'),'nonzero')}
     c.strokeStyle=l.col||'#cfeaf2';const sl=l.slant??.3;c.lineCap='round';c.lineWidth=l.w;for(const[a,b,d,o]of l.d){const len=16+l.speed*.018*(.6+d),y=(b*h+t*l.speed*(.8+d*.4))%h,x=x0+((a*w-y*sl)%w+w)%w;c.globalAlpha=.2+o*.45;c.beginPath();c.moveTo(x,y0+y-40);c.lineTo(x-len*sl,y0+y-40+len);c.stroke()}
     c.restore();return}
   const k12=n-(n%2),en=l.mouth?s.env[l.mouth]:null,e=en?en[n]:0,m=en?Math.max(en[k12],en[Math.min(k12+1,s.n-1)]):0,f=l.f(t,q,e);if((f.o??1)<=0){c.restore();return}
   let st=l.g(t,q);if(st==null){st=l.im.a?'a':m<.14?'0':m<.62?'1':'2';const bl=(n+li*17)%67;if(bl<4&&l.im[st+'b'])st+='b'}
   c.globalAlpha=Math.min(1,f.o??1);c.translate(l.x+(f.x||0),l.y+(f.y||0));c.rotate((l.r+(f.r||0))*Math.PI/180);const k=l.s*(f.s??1);c.scale(k/Math.sqrt(f.sy??1),k*(f.sy??1));
   c.drawImage(l.im[st],l.b[0]-l.p[0],l.b[1]-l.p[1],l.b[2],l.b[3]);c.restore()});
  c.textAlign='center';c.direction='rtl';c.lineJoin='round';
  for(const b of s.subs)if(t>=b.a&&t<b.b){const L=b.t.split('|');c.font="bold 62px 'DejaVu Sans'";L.forEach((x,i)=>{const y=s.suby+(i-(L.length-1))*88;c.lineWidth=16;c.strokeStyle='rgba(20,10,5,.92)';c.strokeText(x,540,y);c.fillStyle='#fff6df';c.fillText(x,540,y)})}
  if(s.title){c.globalAlpha=Math.min(1,t*2.5);c.fillStyle='#ffc928';c.font="bold 104px 'DejaVu Sans'";c.lineWidth=18;c.strokeStyle='rgba(20,10,5,.9)';c.strokeText(s.main||'مكتب المفقودات',540,900);c.fillText(s.main||'مكتب المفقودات',540,900);c.globalAlpha=Math.min(1,Math.max(0,(t-.7)*2.5));c.fillStyle='#fff6df';c.font="50px 'DejaVu Sans'";c.fillText(s.title,540,1010);c.globalAlpha=1}
  const fade=s.fi||s.fo?Math.max(s.fi?1-n/s.fi:0,s.fo?(n-s.n+1+s.fo)/s.fo:0):s.id===1?Math.max(0,1-n/7):s.title?Math.max(1-n/8,(n-s.n+12)/11,0):0;if(fade>0){c.globalAlpha=fade;c.fillStyle='#02080c';c.fillRect(0,0,1080,1920);c.globalAlpha=1}
  return cv.toDataURL('image/jpeg',.93)};
};
(async()=>{const br=await chromium.launch();const Q=film.filter(s=>!ids.length||ids.includes(s.id)).sort((a,b)=>b.n-a.n);
 await Promise.all([0,1,2,3].map(async()=>{let s;while(s=Q.shift()){const p=await br.newPage();p.on('pageerror',e=>{console.error('shot',s.id,e.message);process.exitCode=1});
  await p.setContent('<canvas width=1080 height=1920></canvas>');await p.evaluate(inPage);await p.evaluate(x=>window.load(x),s);const id=String(s.id).padStart(2,'0');
  if(stills){for(const[i,f]of[.12,.5,.85].entries())fs.writeFileSync(`${B}/s${id}_${i}.jpg`,Buffer.from((await p.evaluate(n=>window.draw(n),Math.floor(s.n*f))).slice(23),'base64'))}
  else{const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',FPS+'','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','2',`${B}/s${id}.mp4`],{stdio:['pipe','inherit','inherit']});const done=new Promise(r=>ff.on('close',r));
   for(let n=0;n<s.n;n++){const j=Buffer.from((await p.evaluate(n=>window.draw(n),n)).slice(23),'base64');if(!ff.stdin.write(j))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();if(await done)process.exitCode=1}
  await p.close()}}));await br.close()})()
