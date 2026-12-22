from run3 import *
DUR=15.0
INKC=(40,52,78)
T=[(text_layer('콩이',GAE,190,INKC,540,330),1.0,3.4),(text_layer('톡이 등장!',GAE,110,INKC,540,330),5.0,5.9),
   (text_layer('비가 오면',GAE,110,INKC,540,330),6.2,7.2),(text_layer('꽃이 핀다',GAE,110,INKC,540,330),7.4,8.7),
   (text_layer('콩톡몽',GAE,200,INKC,540,330),11.2,99),(text_layer('씨앗 콩이 · 물방울 톡이 · 구름 몽이',PEN,66,INKC,540,480),11.8,99)]
def overlay(im,t):
    for l,a,b in T:
        if a<=t<b: put_text(im,l,alpha=float(ss(a,a+.25,t)*(1-ss(b-.25,b,t))))
au=Audio(DUR,11)
def boing(at,f0,g=.25,pan=0):
    t=np.arange(int(.35*SR))/SR; f=f0*(1+1.1*np.exp(-t*16))
    au.put(at,(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)).astype(np.float32),pan,g)
for a,f in [(.9,220),(3.45,260),(10.55,240),(11.3,300)]: boing(a,f)
for i,a in enumerate([3.9,4.45,4.95,5.2]): boing(a,420+i*40,.18,-.6+i*.15)
for a in [10.63,11.38]: boing(a,420,.16,-.4); boing(a+.08,180,.16,.4)
for i,n in enumerate([72,76,79,76,74,77,81,77,72,76,79,84,83,79,74,79,72,76,79,84,88]): au.pluck(.3+i*.55 if i<18 else 10.3+(i-17)*.5,n,.13,1.6,pan=np.sin(i)*.4)
au.pad(0,DUR,[48,55,64],.035)
au.noise(6.4,1.5,.08,1500,8000)
for i,n in enumerate([79,84,88,91]): au.pluck(7.45+i*.11,n,.2,2.4)
run3('10_mascot',DUR,'mascot.html',overlay,au)
