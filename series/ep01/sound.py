"""Mixes dialogue, music and effects (all synthesised here) into build/mix.wav."""
import json,os,wave
import numpy as np
D=os.path.dirname(os.path.abspath(__file__));SR=44100;R=np.random.default_rng(5)
TL=json.load(open(D+'/build/timeline.json'));at={x['id']:x['start'] for x in TL};END=TL[-1]['start']+TL[-1]['dur'];N=int(END*SR)
voice,music,fx=(np.zeros(N) for _ in range(3))
def add(b,t,x,g=1):
    i=int(t*SR);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def band(n,lo,hi):
    f=np.fft.rfftfreq(n,1/SR);X=np.fft.rfft(R.standard_normal(n));X*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);x=np.fft.irfft(X,n);return x/np.abs(x).max()
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=.7):
    t=tt(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(5+2.6*k))/k**1.3 for k in range(1,7))*np.minimum(1,t*400)
def bellt(m,d=2.2):
    t=tt(d);f=hz(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*2)+.3*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*4))*np.minimum(1,t*150)
def pad(ms,d):
    t=tt(d);e=np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5);return sum(np.sin(2*np.pi*hz(m)*c*t+m)/(k*k) for m in ms for c,k in((1,1),(1.004,1.2),(2,1.7)))*e/len(ms)
Dm,Bb,F,C,Gm,A=(50,57,62,65),(46,53,58,62),(53,57,60,65),(48,55,60,64),(43,50,58,62),(45,52,57,61)
def play(t0,t1,ch,style):
    t=t0;i=0
    while t<t1-.05:
        c=ch[i%len(ch)];d=min(2,t1-t)
        if style=='fun':
            add(music,t,pluck(c[0]-0),.5)
            for j,k in enumerate((1,2,3,2,1,3,2,1)):
                if j*.25<d-.05:add(music,t+j*.25,pluck(c[k]+12,.5),.27 if j%2 else .36)
        if style=='soft':
            add(music,t,pad(c,d+.4),.2)
            for j,k in enumerate((3,2,1,2)):
                if j*.5<d-.05:add(music,t+j*.5,bellt(c[k]+12),.2)
        if style=='big':
            add(music,t,pad(c+(c[1]+12,c[3]+12),d+.4),.46);add(music,t,pluck(c[0]-12,1.4),.5)
            for j,k in enumerate((1,2,3,2,3,2,1,2)):
                if j*.25<d-.05:add(music,t+j*.25,bellt(c[k]+24,1),.16)
        t+=2;i+=1
play(at[1],at[3],(Dm,A),'fun');play(at[3],at[6],(F,C,Dm,Bb),'fun');play(at[6],at[9],(Bb,F,Gm,C),'soft');play(at[9],at[11],(F,C,Dm,Bb,F),'big');play(at[11],at[12]-.3,(F,C,Dm,Bb),'fun')
add(music,at[12],pad((38,45),2.2),.3);add(music,at[12]+1.75,bellt(74,3),.35);add(music,at[12]+1.75,bellt(68,3),.22)
play(at[13],END-.6,(F,),'fun');add(music,END-1.4,pad(F,1.4),.25)
# rain: muffled inside, full outside
for s in TL:
    n=int((s['dur']+.3)*SR);out=s['id'] in(7,8,9,10);x=band(n,500 if out else 150,7000 if out else 900);e=np.minimum(1,np.arange(n)/(.15*SR))*np.minimum(1,(n-np.arange(n))/(.3*SR));add(fx,s['start'],x*e,.13 if out else .06)
def knock(f=180,d=.09):
    t=tt(d);return np.exp(-t*60)*(np.sin(2*np.pi*f*t)+.4*R.standard_normal(len(t)))
t=0
while t<TL[0]['dur']-.1:
    e=max(0,np.sin(t*2.6+.6))**2+.1;add(fx,t,knock(R.uniform(150,230)),.2*e);t+=R.uniform(.05,.08)
def whoosh(d,lo,hi):
    n=int(d*SR);return band(n,lo,hi)*np.sin(np.pi*np.linspace(0,1,n))**2
add(fx,at[2]+.1,whoosh(.7,400,3500),.4);add(fx,at[2]+.72,bellt(84,1),.2);add(fx,at[2]+.8,bellt(88,1),.15)
add(fx,at[9]+.4,whoosh(.6,300,2500),.35);add(fx,at[9]+1,knock(110,.2),.75);add(fx,at[9]+1,whoosh(.25,900,6000),.5);add(fx,at[9]+1.2,whoosh(2.4,200,1200),.45)
add(fx,at[10],whoosh(1.1,300,2200),.25);add(fx,at[12]+1.15,whoosh(.45,300,2500),.3);add(fx,at[12]+1.68,knock(75,.35),1.1);add(fx,at[12]+1.7,knock(140,.2),.6)
add(fx,at[13]+.05,bellt(91,1.6),.22)
for s in TL:
    for k,a in s['lines']:
        with wave.open(f'{D}/audio/{k}.wav') as w:add(voice,s['start']+a,np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768)
k=int(.12*SR);env=np.sqrt(np.maximum(0,np.convolve(np.pad(np.cumsum(np.pad(voice**2,(k,k))),(1,0)),[1],'same')));c=np.cumsum(np.pad(voice**2,(k,k+1)));env=np.sqrt(np.maximum(0,(c[2*k:2*k+N]-c[:N])/(2*k)))
duck=1-.62*np.clip(env/.06,0,1)
music*=.2/np.sqrt((music**2).mean())*.42
mix=voice*1.0+(music+fx*.55)*duck;mix/=max(1,np.abs(mix).max()/.95)
print('voice/bed dB while speaking',round(20*np.log10(np.sqrt((voice[env>.04]**2).mean())/np.sqrt((((music+fx*.55)*duck)[env>.04]**2).mean())),1))
with wave.open(D+'/build/mix.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes())
