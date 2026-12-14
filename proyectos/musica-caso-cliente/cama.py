"""Cama tipo caso-cliente: sub/bombo grave a ~100 BPM en Fa, pad suave filtrado. Todo sintetizado (sin samples)."""
import numpy as np, soundfile as sf, sys
from scipy.signal import butter, sosfilt
SR=44100; BPM=100.8; Q=60/BPM; DUR=float(sys.argv[2]) if len(sys.argv)>2 else 81.0
N=int(DUR*SR); out=np.zeros((N,2))
rng=np.random.default_rng(7)
def lp(x,fc,o=4): return sosfilt(butter(o,fc,'low',fs=SR,output='sos'),x,axis=0)
def hp(x,fc,o=2): return sosfilt(butter(o,fc,'high',fs=SR,output='sos'),x,axis=0)
def kick(f_end=43.65,dur=0.55):
    t=np.arange(int(dur*SR))/SR
    f=f_end+(130-f_end)*np.exp(-t*38)
    ph=2*np.pi*np.cumsum(f)/SR
    env=np.exp(-t*5.2)*(1-np.exp(-t*900))
    k=np.sin(ph)*env
    click=lp(rng.standard_normal(len(t))*np.exp(-t*220),2500)*0.06
    return np.tanh((k+click)*1.6)*0.8
K=kick()
# patrón: negras, frases de 8 compases; huecos en el último compás de algunas frases (como el original)
nbeats=int(DUR/Q)+1
for i in range(nbeats):
    bar=i//4; beat=i%4; phrase=bar//8; pos=bar%8
    if bar==0 and beat<2: continue                      # entra suave
    if pos==7 and beat>=2: continue
    if pos==3 and beat==3: continue     # respiro al final de frase
    s=int(i*Q*SR); e=min(N,s+len(K)); g=0.9 if beat in (0,2) else 0.75
    out[s:e]+= (K[:e-s]*g)[:,None]
# sub sostenido muy bajo en Fa1 bajo cada compás (da el colchón grave)
t=np.arange(N)/SR
notas=[43.65,43.65,36.71,38.89]   # Fa1, Fa1, Re1, Mib1 (i-i-vi-VII aprox), cambia cada 2 compases
sub=np.zeros(N)
for b in range(int(DUR/(4*Q))+1):
    s=int(b*4*Q*SR); e=min(N,int((b+1)*4*Q*SR)); f=notas[(b//2)%4]
    tt=np.arange(e-s)/SR; sub[s:e]=np.sin(2*np.pi*f*tt)*np.minimum(1,tt*8)*np.minimum(1,(len(tt)/SR-tt)*8)
out+= (sub*0.07)[:,None]
# pad: acordes Fm - Dbmaj7 - Bbm - C(sus) muy filtrado, entra en el tramo medio y vuelve suave
acordes=[[174.6,207.7,261.6],[138.6,174.6,207.7,261.6],[116.5,138.6,174.6],[130.8,174.6,196.0]]
pad=np.zeros((N,2))
for b in range(int(DUR/(4*Q))+1):
    s=int(b*4*Q*SR); e=min(N,int((b+2)*4*Q*SR))
    if (b%2) or s>=N: continue
    tt=np.arange(e-s)/SR; L=len(tt)/SR; env=np.minimum(1,tt/1.2)*np.minimum(1,(L-tt)/1.2)
    ch=acordes[(b//2)%4]
    for fz in ch:
        for det,pan in [(-0.12,0.3),(0.12,0.7)]:
            w=2*((fz+det)*tt%1)-1  # saw
            pad[s:e,0]+=w*env*(1-pan); pad[s:e,1]+=w*env*pan
pad=lp(pad,1300,4)
# automatización: más presente entre 18 y 40 s (como el original), bajito el resto
g=np.full(N,0.25); m=(t>18)&(t<40); g[m]=1.0
g=np.convolve(g,np.ones(SR)/SR,'same')
out+=pad*0.06*g[:,None]
# shaker suave en corcheas, muy bajo (da aire arriba como el original)
SH=hp(rng.standard_normal(int(0.07*SR))*np.exp(-np.arange(int(0.07*SR))/SR*60),5000)
for i in range(int(DUR/(Q/2))):
    bar=int(i//8)
    if bar<2 or bar%8==7: continue
    s0=int(i*Q/2*SR); e0=min(N,s0+len(SH)); gg=0.05 if i%2 else 0.03
    out[s0:e0]+= (SH[:e0-s0]*gg)[:,None]
out=hp(out,28)
out=lp(out,6000,2)
out/=np.max(np.abs(out))*1.12
sf.write(sys.argv[1],out,SR,subtype='PCM_24')
