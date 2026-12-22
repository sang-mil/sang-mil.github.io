from run3 import *
name=sys.argv.pop(1)
DUR={'voxel':12.0,'brick':11.0,'clay':11.0,'popup':12.0}[name]
num={'voxel':11,'brick':12,'clay':13,'popup':14}[name]
cap={'voxel':('블록으로 쌓은 섬',(60,40,20),7.0),'brick':('한 조각씩, 등대',(255,255,255),7.8),'clay':('천천히 피어나기',(50,46,110),6.6),'popup':('펼치면 밤이 온다',(215,240,255),8.2)}[name]
L=text_layer(cap[0],GAE,100,cap[1],540,330)
def overlay(im,t): put_text(im,L,float(ss(cap[2],cap[2]+1.3,t)))
au=Audio(DUR,num)
au.pad(0,DUR,[48,55,60,64],.04)
if name in('voxel','brick'):
    for i in range(int(7/.18)):
        t=.4+i*.18
        au.noise(t,.05,.12 if name=='brick' else .06,900,4000,env=lambda x:np.exp(-x*80),pan=np.sin(i)*.5)
        if i%3==0: au.pluck(t,[60,64,67,72,76,79][(i//3)%6]+(i//18)*2,.12,1.2)
elif name=='clay':
    for i in range(12): au.pluck(1+i*.22,60+[0,2,4,7,9,12,14,16,19,21,24,26][i],.14,1.0)
    for i,n in enumerate([79,83,86,91]): au.pluck(4.3+i*.14,n,.2,2.6)
    au.noise(6,5,.035,180,320,env=lambda x:(.5+.5*np.sin(x*9)**2)*np.minimum(1,x))
else:
    for i,t in enumerate([.5,1.0,1.8,2.3,2.7,2.9,3.2,3.4,3.5,3.7,3.9,4.2]):
        au.noise(t,.3,.09,600,6000,env=lambda x:np.sin(np.pi*np.clip(x/.3,0,1))); au.pluck(t+.25,[60,62,64,67,69][i%5],.12,1.4)
    for i in range(14): au.pluck(7+i*.12,[84,88,91,96][i%4],.07,1.6,pan=np.sin(i)*.6)
for i,n in enumerate([72,76,79,84]): au.pluck(cap[2]+i*.25,n,.16,2.5)
run3(f'{num}_{name}',DUR,f'world.html?s={name}',overlay,au)
