"""Synthesised instruments, effects and the final mix, shared by episodes 2 onwards."""
import json,wave
import numpy as np
SR=44100;R=np.random.default_rng(5)
def start(ep):
    """Loads EP/build/timeline.json and returns (timeline, {shot id: start}, end)."""
    global D,TL,N,voice,music,fx
    D=ep;TL=json.load(open(D+'/build/timeline.json'));end=TL[-1]['start']+TL[-1]['dur'];N=int(end*SR);voice,music,fx=(np.zeros(N) for _ in range(3));return TL,{x['id']:x['start'] for x in TL},end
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
def knock(f=180,d=.09):
    t=tt(d);return np.exp(-t*60)*(np.sin(2*np.pi*f*t)+.4*R.standard_normal(len(t)))
def whoosh(d,lo,hi):
    n=int(d*SR);return band(n,lo,hi)*np.sin(np.pi*np.linspace(0,1,n))**2
def snore(d=1.5):
    n=int(d*SR);t=np.arange(n)/SR;e=np.sin(np.pi*np.clip(t/(d*.62),0,1))**1.5;return band(n,70,650)*(.55+.45*np.sign(np.sin(2*np.pi*27*t)))*e+.25*np.sin(2*np.pi*(620+260*t)*t)*np.sin(np.pi*np.clip((t-d*.62)/(d*.35),0,1))**2
def ring(d):
    t=tt(d);x=np.zeros(len(t));i=0
    while i/21<d-.05:
        a=int(i/21*SR);u=t[:len(t)-a];f=2050 if i%2 else 2420;x[a:]+=np.exp(-u*16)*(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*1.51*u)+.25*np.sin(2*np.pi*f*2.32*u));i+=1
    return x/np.abs(x).max()
def finish(mg=.084):
    for s in TL:
        for k,a in s['lines']:
            with wave.open(f'{D}/audio/{k}.wav') as w:add(voice,s['start']+a,np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768)
    k=int(.12*SR);c=np.cumsum(np.pad(voice**2,(k,k+1)));env=np.sqrt(np.maximum(0,(c[2*k:2*k+N]-c[:N])/(2*k)));duck=1-.62*np.clip(env/.06,0,1)
    m=music*mg/np.sqrt((music**2).mean());bed=(m+fx*.55)*duck;mix=voice+bed;mix/=max(1,np.abs(mix).max()/.95)
    print('voice/bed dB while speaking',round(20*np.log10(np.sqrt((voice[env>.04]**2).mean())/np.sqrt((bed[env>.04]**2).mean())),1))
    with wave.open(D+'/build/mix.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes())
