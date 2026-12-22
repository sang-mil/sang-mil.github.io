from common import *
DUR=13.0
rng=np.random.default_rng(8)
pap=paper((214,231,238),14,11)
fib=np.zeros((H,W),np.uint8)
for i in range(2600):
    x,y=rng.integers(W),rng.integers(H); a=rng.random()*6.3; L=rng.integers(6,26)
    cv2.line(fib,(int(x),int(y)),(int(x+L*np.cos(a)),int(y+L*np.sin(a))),int(rng.integers(6,16)),1,cv2.LINE_AA)
pap=cv2.subtract(pap,cv2.merge([fib,fib,fib]))
grain=noise(H,W,4,70,3); cloud=noise(H,W,150,71,4)
INK=np.array((26,24,24),np.float32)
def bez(p0,p1,p2,n):
    u=np.linspace(0,1,n)[:,None]; p0,p1,p2=map(np.array,(p0,p1,p2))
    return (1-u)**2*p0+2*u*(1-u)*p1+u**2*p2
class Stroke:
    def __init__(s,p0,p1,p2,width,t0,dur,dark,kind='leaf',dry=.25,seed=0):
        r=np.random.default_rng(seed)
        n=90; P=bez(p0,p1,p2,n); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-6
        N=np.stack([-T[:,1],T[:,0]],1); u=np.linspace(0,1,n)
        if kind=='leaf': prof=np.sin(np.pi*np.clip(u*.92+.04,0,1))**.8*(1-.45*u)*1.25
        elif kind=='stalk': prof=.82+.3*(np.exp(-((u-.03)/.05)**2)+np.exp(-((u-.97)/.05)**2))
        else: prof=1-.75*u
        half=prof*width/2
        L=P+N*half[:,None]; R=P-N*half[:,None]
        allp=np.vstack([L,R]); x0,y0=np.floor(allp.min(0)-12).astype(int); x1,y1=np.ceil(allp.max(0)+12).astype(int)
        s.x0,s.y0,s.x1,s.y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        hh,ww=s.y1-s.y0,s.x1-s.x0; o=np.array((s.x0,s.y0))
        m=np.zeros((hh,ww),np.uint8); tm=np.ones((hh,ww),np.float32)*2
        nb=max(8,int(width/3))
        for k in range(nb):
            f=(k+.5)/nb*2-1
            Q=P+N*(half*f)[:,None]+r.normal(0,.8,(n,2))-o
            start=r.uniform(0,.03); gap=r.random()<dry
            shade=int(np.clip(255*(1-.28*abs(f))*r.uniform(.75,1),0,255))
            th=max(2,int(width/nb*1.9))
            for i in range(int(start*n),n-1):
                if gap and u[i]>r.uniform(.45,.75) and r.random()<.7: continue
                if half[i]<1: continue
                a=(int(Q[i,0]*8),int(Q[i,1]*8)); b=(int(Q[i+1,0]*8),int(Q[i+1,1]*8))
                cv2.line(m,a,b,shade,max(1,int(th*min(1,half[i]*2/width+.15))),cv2.LINE_AA,3)
        for i in range(n-1):
            quad=(np.array([L[i],L[i+1],R[i+1],R[i]])-o).astype(np.int32)
            big=np.zeros((hh,ww),np.uint8); cv2.fillConvexPoly(big,quad,1)
            big=cv2.dilate(big,np.ones((7,7),np.uint8))
            tm[(big>0)&(tm>1.5)]=u[i]
        d=m.astype(np.float32)/255
        d=np.clip(d+cv2.GaussianBlur(d,(0,0),4)*.35,0,1)
        sl=(slice(s.y0,s.y1),slice(s.x0,s.x1))
        s.d=(d*dark*(.8+.4*grain[sl])).astype(np.float32); s.T=tm; s.t0,s.dur=t0,dur
    def draw(s,img,p):
        a=np.clip((p*1.08-s.T)/.06,0,1)*s.d
        roi=img[s.y0:s.y1,s.x0:s.x1]; k=np.clip(a,0,1)[...,None]
        roi[:]=(roi*(1-k)+INK*k).astype(np.uint8)
strokes=[]; n_=[0]
def S(*a,**k):
    n_[0]+=1; strokes.append(Stroke(*a,seed=n_[0],**k))
def stalk(x0,y0,lean,segs,width,t0,dark,segL):
    x,y=x0,y0; t=t0
    for i in range(segs):
        nx=x+lean*(1+i*.35); ny=y-segL
        S((x,y),((x+nx)/2+lean*.2,(y+ny)/2),(nx,ny+14),width*(1-i*.05),t,.32,dark,kind='stalk',dry=.35)
        S((x-width*.62+lean*.2,y+4),(x+2,y+13),(x+width*.62,y+1),width*.22,t+.26,.12,min(1,dark+.2),kind='tail',dry=0)
        x,y=nx,ny; t+=.25
    return x,y
stalk(230,1700,6,8,58,2.0,.92,178)
stalk(400,1700,17,7,36,2.9,.6,190)
stalk(110,1700,-3,6,24,3.6,.34,200)
def twig(p0,p2,t):
    S(p0,((p0[0]+p2[0])/2,(p0[1]+p2[1])/2-30),p2,11,t,.3,.82,kind='tail',dry=.1)
def cluster(x,y,t,n,dark,size,seed):
    r=np.random.default_rng(seed)
    for i in range(n):
        an=np.radians(r.uniform(5,160)); L=size*r.uniform(.7,1.2)
        sx,sy=x+r.uniform(-28,28),y+r.uniform(-18,18)
        ex,ey=sx+np.cos(an)*L,sy+np.sin(an)*L*.8
        S((sx,sy),((sx+ex)/2+r.uniform(-20,20),(sy+ey)/2-24),(ex,ey),L*.2,t+i*.14,.22,dark*r.uniform(.8,1),kind='leaf',dry=.2)
twig((272,985),(520,840),4.3); cluster(520,840,4.6,7,.95,230,1); cluster(400,890,5.2,4,.55,170,2)
twig((250,1340),(470,1270),5.4); cluster(470,1270,5.6,5,.9,200,3)
twig((300,630),(520,500),5.9); cluster(520,500,6.1,6,.93,200,4); cluster(330,360,6.5,5,.4,150,5)
def mountain(y,amp,dark,seed,blur):
    r=np.random.default_rng(seed)
    xs=np.linspace(-20,1100,9); ys=y-r.uniform(.1,1,9)*amp
    X=np.arange(W); top=np.interp(X,xs,ys)+(noise(2,W,40,seed,4)[0]-.5)*55
    yy=np.arange(H,dtype=np.float32)[:,None]
    d=np.clip(1-(yy-top[None,:])/230,0,1)*np.clip((yy-top[None,:])/6+.5,0,1)
    d=d**1.5*dark*(.55+cloud*.9)*(.85+.3*grain)
    return cv2.GaussianBlur(d.astype(np.float32),(0,0),blur)
m1=mountain(1180,400,.34,3,4); m2=mountain(1390,230,.55,9,1.5)
m1*=np.clip((np.arange(W)-200)/500,0,1)[None,:]; m2*=np.clip((np.arange(W)-330)/420,0,1)[None,:]
mount=np.clip(m1+m2,0,1).astype(np.float32)
xr=np.arange(W,dtype=np.float32)[None,:]
def vert(s,size,x,y): return text_layer('\n'.join(s),PEN,size,(30,28,30),x,y,spacing=2)
words=[vert('대숲에',88,930,470),vert('바람이 분다',88,830,650)]
seal=np.zeros((H,W,3),np.uint8); sm=text_layer('竹','/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',66,(225,236,245),832,1010)
canvas=pap.copy(); baked=set()
leaves=rng.random((7,4))
def frame(t):
    for i,s in enumerate(strokes):
        if i not in baked and t>=s.t0+s.dur: s.draw(canvas,1.0); baked.add(i)
    img=canvas.copy()
    p=ss(0,3.0,t)*1.25
    a=(np.clip((p-xr/W*.8-(1-cloud)*.3)/.2,0,1)*mount)
    a=a[560:1750]; roi=img[560:1750]; roi[:]=(roi*(1-a[...,None])+INK*a[...,None]).astype(np.uint8)
    for i,s in enumerate(strokes):
        if i not in baked and t>s.t0: s.draw(img,float((t-s.t0)/s.dur))
    put_text(img,words[0],float(ss(8,8.9,t)*1.0),float(ss(8,8.9,t)))
    put_text(img,words[1],1.0,float(ss(9,10,t)))
    if t>10.3:
        k=ss(10.3,10.45,t)
        cv2.rectangle(img,(792,970),(872,1050),tuple(int(c) for c in img[960,780]*(1-k)+np.array((40,52,176))*k),-1,cv2.LINE_AA)
        put_text(img,sm,1,float(k))
    for i,(a_,b_,c_,d_) in enumerate(leaves):
        t0=7+i*.55
        if t<t0: continue
        u=t-t0; x=420+a_*380+u*(60+b_*60)+np.sin(u*3+i)*40; y=420+c_*420+u*150
        ang=np.sin(u*2.6+i)*1.1+.5; L=34+d_*24
        dx,dy=np.cos(ang)*L,np.sin(ang)*L
        pts=np.array([(x-dx,y-dy),(x-dy*.18,y+dx*.18),(x+dx,y+dy),(x+dy*.18,y-dx*.18)],np.int32)
        cv2.fillConvexPoly(img,pts,(52,50,48),cv2.LINE_AA)
    return img
au=Audio(DUR,7)
for s in strokes:
    if s.dur>=.2: au.noise(s.t0,s.dur+.05,.04,700,4000,env=lambda x,d=s.dur+.05:np.sin(np.pi*np.clip(x/d,0,1)),pan=(s.x0+s.x1)/W-1)
au.noise(0,DUR,.09,150,900,env=lambda x:(.35+.65*np.sin(x*.9)**2)*np.minimum(1,x/2))
for t,n in [(.4,62),(1.8,69),(3.1,67),(4.6,74),(6.1,69),(7.4,72),(8.1,62),(9.1,69),(10.3,50),(11.2,74)]: au.pluck(t,n,.22,3.2)
run('7_ink',DUR,frame,au)
