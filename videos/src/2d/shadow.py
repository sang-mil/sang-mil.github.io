from common import *
DUR=13.0
A=cv2.LINE_AA
rng=np.random.default_rng(12)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
paper_tex=(1+(noise(H,W,5,90,3)-.5)*.16+(noise(H,W,180,91,3)-.5)*.18).astype(np.float32)
def I(p): return (np.array(p,np.float32)*8).astype(np.int32)
def poly(m,p,v=255): cv2.fillPoly(m,[I(p)],v,A,3)
def blank(): return np.zeros((H,W*2),np.uint8)
def range_layer(base,amp,seed,step):
    m=blank(); r=np.random.default_rng(seed)
    xs=np.arange(0,W*2+step,step); ys=base-r.uniform(.1,1,len(xs))*amp
    X=np.arange(0,W*2,8); Y=np.interp(X,xs,ys)
    Y=cv2.GaussianBlur(Y.astype(np.float32)[None,:],(31,1),6)[0]
    poly(m,list(zip(X,Y))+[(W*2,H),(0,H)]); return m
far=range_layer(1150,330,1,230); mid=range_layer(1270,210,2,190)
def pagoda(m,x,y):
    w=150
    for i in range(5):
        h=62-i*5; ww=w*(1-i*.14)
        poly(m,[(x-ww*.38,y),(x+ww*.38,y),(x+ww*.34,y-h),(x-ww*.34,y-h)])
        y-=h
        poly(m,[(x-ww*.82,y-4),(x-ww*.62,y+6),(x+ww*.62,y+6),(x+ww*.82,y-4),(x+ww*.4,y-24),(x-ww*.4,y-24)])
        y-=20
    cv2.line(m,(int(x),int(y)),(int(x),int(y-60)),255,8,A)
    for k in range(3): cv2.circle(m,(int(x),int(y-14-k*16)),11-k*2,255,-1,A)
pagoda(mid,830,1190)
def pine(m,x,y,h,seed):
    r=np.random.default_rng(seed); pts=[]
    for i in range(9):
        u=i/8; pts.append((x+np.sin(u*3.4+seed)*h*.09,y-u*h))
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        cv2.line(m,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),255,int(h*.055*(1-i/11)),A)
    for i,s in [(3,-1),(4,1),(6,-1),(7,1),(8,-1)]:
        px,py=pts[i]; ex,ey=px+s*h*.3*r.uniform(.7,1.1),py-h*.04
        cv2.line(m,(int(px),int(py)),(int(ex),int(ey)),255,int(h*.022),A)
        for k in range(4):
            cx,cy=ex+r.uniform(-.1,.1)*h,ey+r.uniform(-.03,.02)*h
            cv2.ellipse(m,(int(cx),int(cy)),(int(h*.12),int(h*.038)),0,180,360,255,-1,A)
            for q in range(26):
                xx_=cx+(q/25-.5)*h*.24; cv2.line(m,(int(xx_),int(cy-1)),(int(xx_+r.uniform(-6,6)),int(cy+r.uniform(6,16))),255,3,A)
front=blank()
poly(front,[(0,1560),(180,1520),(330,1575),(420,1640),(430,1920),(0,1920)])
pine(front,235,1550,720,2)
for i in range(240):
    x=rng.integers(0,520); b=1600+rng.integers(-40,60)+max(0,x-300)*.5
    cv2.line(front,(int(x),int(b+40)),(int(x+rng.integers(-18,18)),int(b-rng.integers(20,70))),255,4,A)
def boat(img_m,x,y):
    poly(img_m,[(x-190,y-25),(x-130,y+28),(x+120,y+28),(x+200,y-40),(x+110,y-6),(x-120,y-4)])
    cv2.line(img_m,(int(x-20),int(y)),(int(x-20),int(y-270)),255,9,A)
    sail=[(x-12,y-262),(x+95,y-225),(x+120,y-140),(x+92,y-48),(x-12,y-36)]
    poly(img_m,sail)
    for k in range(1,5): cv2.line(img_m,(int(x-10),int(y-262+k*45)),(int(x+100+10*np.sin(k)),int(y-240+k*45)),120,4,A)
def crane(m,x,y,s,f):
    flap=np.sin(f)
    poly(m,[(x-60*s,y),(x-10*s,y-12*s),(x+35*s,y-6*s),(x+70*s,y-18*s),(x+95*s,y-16*s),(x+72*s,y-10*s),(x+40*s,y+8*s),(x-15*s,y+12*s)])
    cv2.line(m,(int(x-55*s),int(y+4*s)),(int(x-112*s),int(y+16*s)),255,max(2,int(3*s)),A)
    for d,sh in [(1,0),(.8,18)]:
        poly(m,[(x-5*s+sh*s,y-5*s),(x-30*s+sh*s,y-75*s*flap*d),(x-78*s+sh*s,y-118*s*flap*d),(x-38*s+sh*s,y-58*s*flap*d),(x+28*s+sh*s,y-2*s)])
def col(a,b,u): return np.array(a,np.float32)*(1-u)+np.array(b,np.float32)*u
def shift(m,off): off=int(off); return m[:,off:off+W]
def comp(img,m,color,alpha=1.0,blur=0):
    if blur: m=cv2.GaussianBlur(m,(0,0),blur)
    a=(m.astype(np.float32)*(alpha/255))[...,None]
    img*=1-a; img+=a*np.array(color,np.float32)
title=text_layer('해 지고, 달 뜨는 나루',MJ,78,(186,226,250),540,330)
def frame(t):
    u=ss(3,8.5,t)  # dusk -> night
    cx,cy=540,900
    glow=np.exp(-(((xx[::4,::4]-cx)/760)**2+((yy[::4,::4]-cy)/900)**2))
    center=col((120,205,255),(215,175,120),u); edge=col((30,70,170),(70,40,22),u)
    img=cv2.resize((edge+(center-edge)*glow[...,None]).astype(np.float32),(W,H))
    sun_y=640+ss(0,6,t)*620; moon_y=1180-ss(5,10,t)*640
    for x,y,r,c,al in [(690,sun_y,150,(50,100,240),1-ss(5,6.5,t)),(330,moon_y,125,(215,244,255),ss(5,7,t))]:
        if al>0:
            m=np.zeros((H,W),np.uint8); cv2.circle(m,(x,int(y)),r,255,-1,A)
            halo=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),18),(W,H))
            img+=(halo.astype(np.float32)*al/255*.55)[...,None]*np.array(c,np.float32)
            comp(img,m,c,al)
    comp(img,shift(far,40+t*9),col((45,75,160),(100,66,40),u),.62,2.5)
    comp(img,shift(mid,120+t*18),col((30,45,110),(62,38,22),u),.84,1)
    # water
    wy=1360; refl=img[wy-260:wy][::-1].copy()
    h=H-wy
    gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(h,dtype=np.float32)*.46)
    gx+=(np.sin(gy/4-t*2.4)*7+np.sin(gy/11+t*1.3)*6).astype(np.float32)
    water=cv2.remap(refl,gx,gy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    img[wy:]=water*.68
    for i in range(46):
        y=wy+14+(i*37)%520; x=int((i*263+t*(14+i%5*6))%1300-100); L=30+(i*17)%90
        cv2.line(img,(x,y),(x+L,y),col((150,215,255),(230,205,160),u).tolist(),2+(y>1600),A)
    m=np.zeros((H,W),np.uint8)
    bx=-220+ss(.5,12.5,t)*930+t*6; by=1450+np.sin(t*1.7)*7
    boat(m,bx,by)
    if u>.3:
        pass
    for k in range(8):
        cv2.line(m,(int(bx-120+k*9),int(by+50+k*17)),(int(bx+120-k*13+np.sin(t*3+k)*16),int(by+50+k*17)),int(150-k*16),7,A)
    ink=col((14,16,48),(30,18,10),u)
    comp(img,m,ink,.96)
    m=np.zeros((H,W),np.uint8)
    for i,(dx,dy,s) in enumerate([(0,0,1.15),(-190,-95,.85),(-330,40,.7),(-470,-60,.6)]):
        x=-120+(t-1.5)*150+dx; y=660+dy-(t*14)+np.sin(t*1.4+i)*16
        if -150<x<W+150: crane(m,x,y,s,t*4.6+i*1.3)
    comp(img,m,ink,.95)
    # hanging lantern-like light on the boat
    if u>.35:
        k=ss(.35,.7,float(u))*(.85+.15*np.sin(t*9)*np.sin(t*5))
        px,py=int(bx+120),int(by-48)
        g=np.zeros((H//4,W//4),np.float32); cv2.circle(g,(px//4,py//4),12,1.0,-1)
        g=cv2.resize(cv2.GaussianBlur(g,(0,0),10),(W,H))
        img+=g[...,None]*np.array((60,150,255),np.float32)*k*2.2
        cv2.circle(img,(px,py),13,(130,215,255),-1,A)
    comp(img,shift(front,0),col((8,10,28),(16,9,5),u),.98)
    flick=1+.025*np.sin(t*11)*np.sin(t*7.3)
    d=np.hypot((xx-540)/720,(yy-960)/1180)
    img*=(paper_tex*(1-.45*np.clip(d-.55,0,1))*flick*ss(0,1.2,t))[...,None]
    out=np.clip(img,0,255).astype(np.uint8)
    put_text(out,title,float(ss(9.3,11,t)))
    return out
au=Audio(DUR,9)
au.pad(0,7,[45,52,57,60],.05); au.pad(6,7,[41,48,57,64],.055)
for t,n in [(.6,69),(1.5,72),(2.4,74),(3.6,76),(4.8,72),(5.8,69),(6.8,76),(7.7,79),(8.6,81),(9.4,76),(10.3,74),(11.2,69)]:
    au.pluck(t,n,.2,3.0,pan=np.sin(t)*.4)
au.noise(0,DUR,.07,200,900,env=lambda x:(.4+.6*np.sin(x*1.5)**4)*np.minimum(1,x))
for i in range(9): au.noise(1.6+i*1.37/2,.18,.03,300,1800,env=lambda x:np.sin(np.pi*np.clip(x/.18,0,1)),pan=-.5+i*.1)
run('9_shadow',DUR,frame,au)
