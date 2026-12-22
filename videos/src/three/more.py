from run3 import *
name=sys.argv.pop(1)
num,DUR,cap,col,cy,t0={'iso':(27,12.0,'작은 도시의 하루',(235,245,255),300,9.0),'holo':(28,13.0,'요청 하나의 여행',(255,235,200),200,.2),
 'diorama':(29,11.0,'창밖의 숲',(215,240,255),330,6.5),'owl':(30,11.0,'한 겹씩, 부엉이',(40,50,80),330,7.0)}[name]
L=text_layer(cap,GAE,100,col,540,cy)
def overlay(im,t): put_text(im,L,float(ss(t0,t0+1.2,t)))
au=Audio(DUR,num)
if name=='iso':
    au.pad(0,DUR,[48,55,64],.04)
    for i,a in enumerate([.6,1.2,1.8,2.4,2.8,3.1,3.4,3.7,4.0]): au.pluck(a+.2,[60,64,67,72,74,76,79,81,84][i],.2,1.2)
    for i in range(8): au.pluck(4.5+i*.75,[72,76,79,76,69,72,76,72][i],.11,1.5)
    au.noise(8,4,.012,3000,7000)
elif name=='holo':
    au.pad(0,DUR,[38,50,57,62],.05)
    for i,a in enumerate([2.0,3.6,5.2,6.8]): au.pluck(a,[74,78,81,86][i],.26,2)
    for i,a in enumerate([7.0,8.4,9.8,11.2]): au.pluck(a,[86,83,81,90][i],.24,2)
    for i in range(48): au.pluck(.2+i*.26,[50,62,57,62][i%4],.07,.4,pan=np.sin(i)*.5)
elif name=='diorama':
    au.pad(0,DUR,[45,52,60,64],.045); au.noise(0,DUR,.015,3500,6000,env=lambda x:np.maximum(0,np.sin(x*38))*(np.sin(x*2.3)>0))
    for i,n in enumerate([69,72,76,74,72,69,67,69]): au.pluck(1+i*1.2,n,.18,2.5,pan=np.sin(i)*.3)
    au.pluck(4.3,88,.2,2.5)
else:
    au.pad(0,DUR,[48,55,64,67],.04)
    for i in range(10):
        a=.45+i*.22; au.noise(a,.12,.12,1500,7000,env=lambda x:np.exp(-x*30)); au.pluck(a,60+[0,2,4,7,9,12,14,16,19,21][i],.16,1)
    for i,n in enumerate([72,76,79,84]): au.pluck(6.8+i*.08,n,.22,2.5)
    for a in (8.1,9.6): au.pluck(a,91,.12,.6)
run3(f'{num}_{name}',DUR,f'more.html?s={name}',overlay,au)
