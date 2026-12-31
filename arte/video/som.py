import numpy as np, wave
from scipy.signal import butter,sosfilt,fftconvolve
R=44100; D=33.6; N=int(R*D); L=np.zeros(N+R*4); Rr=np.zeros(N+R*4); rng=np.random.default_rng(3)
def poe(s,t,g=1,p=0): i=int(t*R); n=min(len(s),len(L)-i); L[i:i+n]+=s[:n]*g*np.cos((p+1)*np.pi/4); Rr[i:i+n]+=s[:n]*g*np.sin((p+1)*np.pi/4)
T=lambda d:np.arange(int(d*R))/R
f=lambda m:440*2**((m-69)/12)
def caixa(m,d=2.4): t=T(d); return sum(a*np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*q) for k,a,q in((1,1,2.2),(2.0,.25,4),(3.01,.35,6),(5.4,.16,11)))*np.minimum(1,t/.002)
def corda(m,d): 
    t=T(d); s=sum(np.sin(2*np.pi*f(m)*k*(1+dt)*t+rng.random()*6)/k**1.5 for k in range(1,7) for dt in(-.002,.0015)); e=np.minimum(1,t/.5)*np.minimum(1,(d-t)/.7); return s*e*.3
def grave(d=1.6,a=95,b=34): t=T(d); ph=2*np.pi*np.cumsum(b+(a-b)*np.exp(-t*9))/R; return np.sin(ph)*np.exp(-t*3)
def ruido(d,lo,hi,e): s=sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.normal(size=int(d*R))); return s*e(T(d))
tique=lambda h:ruido(.05,2200 if h else 1500,6500 if h else 4200,lambda t:np.exp(-t*130))
sopro=lambda d=.5:ruido(d,500,5200,lambda t:np.sin(np.pi*t/d)**2)
fosforo=lambda:ruido(.9,1800,9000,lambda t:np.minimum(1,t/.03)*np.exp(-t*5.5))+.35*np.pad(caixa(88,.7),(0,int(.9*R)-int(.7*R)))
# valsa em la menor, 3/4; compasso de 1.6 s
B=1.6; ac=[(45,(57,60,64)),(41,(57,60,65)),(38,(57,62,65)),(40,(56,59,64))]; mel=[[76,None,72],[77,76,72],[74,None,77],[76,74,71],[72,None,76],[81,79,77],[77,76,74],[71,None,76]]
t0=3.6; k=0
while t0+k*B<31.8:
    b=t0+k*B; g,c=ac[k%4]; poe(corda(g,B+.5),b,.5); poe(corda(g+12,B+.5),b,.22,-.3)
    for j,n in enumerate(c): poe(corda(n,B+.5),b,.17,(j-1)*.5)
    for q in(1,2): 
        for n in c: poe(caixa(n,1.0),b+q*B/3,.045,.3)
    for q,n in enumerate(mel[k%8]):
        if n: poe(caixa(n),b+q*B/3,.2,-.15+.15*q)
    if k>=2: poe(grave(.7,70,38),b,.33)
    k+=1
poe(corda(33,4.2),0,.7); poe(corda(45,4.2),0,.3)
for i in range(7): poe(tique(i%2),.1+i*.5,.55,.35*(-1)**i)
for i in range(18): poe(tique(i%2),6.9+i*.533,.16,.4*(-1)**i)
for a in(.02,1.2,2.4): poe(grave(),a,.75); poe(sopro(.35),max(0,a-.18),.14)
poe(sopro(.6),3.15,.3); poe(grave(2.4,110,30),3.6,1.0)
for a in(6.8,16.4,22.8): poe(sopro(.45),a-.22,.2); poe(grave(1.1),a,.45)
poe(tique(1),11.9,.7); poe(sopro(.5),11.95,.42)
for a,b in((17.4,18.25),(19.15,20.0),(20.85,21.6)): poe(caixa(69,.4),a,.13,-.5)
for b,s in((18.25,0),(20.0,1),(21.6,0)):
    for j,n in enumerate((72,79) if s else (60,55)): poe(caixa(n,1.0),b+j*.09,.26,.4)
for a in(24.1,25.0,25.9): poe(tique(1),a,.5); poe(fosforo(),a+.02,.34)
for j,n in enumerate((69,72,76,81,84)): poe(caixa(n),26.05+j*.09,.24)
poe(sopro(.6),27.75,.28); poe(grave(2.4,110,30),28.2,.95); poe(tique(1),29.75,.4)
for n in(45,57,60,64,69): poe(corda(n,2.6),31.2,.24)
for j,n in enumerate((69,76,81)): poe(caixa(n,2.4),31.2+j*.13,.26)
ir=rng.normal(size=(2,int(1.7*R)))*np.exp(-np.arange(int(1.7*R))/R*3.6); m=[]
for x,h in((L,ir[0]),(Rr,ir[1])): w=fftconvolve(x,h/np.sqrt((h**2).sum()))[:len(x)]; m.append((x+.24*w)[:N])
y=np.array(m).T; y=np.tanh(y/np.percentile(np.abs(y),99.7)*.8)*.86; y[-int(.7*R):]*=np.linspace(1,0,int(.7*R))[:,None]; y[:400]*=np.linspace(0,1,400)[:,None]
w=wave.open('som.wav','wb'); w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((y*32767).astype('<i2').tobytes()); print('pico',abs(y).max())
