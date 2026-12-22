from common import *
DUR=12.0
w,h=180,320   # pixel grid, x6
def C(s): return (int(s[4:6],16),int(s[2:4],16),int(s[0:2],16))
rng=np.random.default_rng(11)
BAYER=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16
bay=np.tile(BAYER,(h//4,w//4))
def dither(stops,y0,y1):
    img=np.zeros((h,w,3),np.uint8); n=len(stops)-1
    for y in range(y0,y1):
        u=(y-y0)/max(1,y1-y0-1)*n; i=min(n-1,int(u)); f=u-i
        img[y]=np.where((bay[y]<f)[:,None],C(stops[i+1]),C(stops[i]))
    return img[y0:y1]
sky=np.zeros((h,w,3),np.uint8)
sky[0:220]=dither(['0b0b24','16163f','27265c','4a3a72','8a4f7d','d9776a','f4a868'],0,220)
stars=[(int(rng.integers(w)),int(rng.integers(130)),rng.random()*6.3) for _ in range(90)]
def ridge(base,amp,period,seed,colr,snow=None):
    W2=360; r=np.random.default_rng(seed); layer=np.zeros((h,W2,4),np.uint8)
    xs=np.arange(0,W2+1,period); ys=base-r.uniform(.2,1,len(xs))*amp; ys[-1]=ys[0]
    top=np.interp(np.arange(W2),xs,ys)+np.round(r.normal(0,.7,W2))
    for x in range(W2):
        t=int(top[x]); layer[t:,x]=(*C(colr),255)
        if snow:
            layer[t:t+max(0,int((base-amp*.55-t)*.6)),x]=(*C(snow),255)
    return layer
far=ridge(208,80,45,1,'3b2f63','c9b6d8'); mid=ridge(226,45,30,2,'241f4a'); near=ridge(250,28,18,3,'141331')
def pines(layer,n,seed,colr):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=int(r.integers(6,354)); y=int(r.integers(244,262)); s=int(r.integers(8,18))
        for k in range(s): 
            hw=max(0,int(k*.42))-(k%4==0)
            layer[y-s+k,x-hw:x+hw+1]=(*C(colr),255)
        layer[y:y+30,x-1:x+2]=(*C(colr),255)
pines(near,55,9,'0c0d24')
def scroll(img,layer,off):
    off=int(off)%360
    view=np.take(layer,(np.arange(w)+off)%360,axis=1)
    m=view[...,3]>0; img[m]=view[...,:3][m]
title=None
def frame(t):
    img=sky.copy()
    for x,y,p in stars:
        v=np.sin(t*2.2+p)
        if v>-.4:
            img[y,x]=C('fff6d8') if v>.3 else C('9d9ac8')
            if v>.93 and 1<x<w-2 and 1<y:
                img[y,x-1]=img[y,x+1]=img[y-1,x]=img[y+1,x]=C('b9b2dc')
    mm=np.zeros((h,w),np.uint8); cv2.circle(mm,(136,62),17,255,-1); cv2.circle(mm,(143,57),14,0,-1); img[mm>0]=C('f8edc4')
    if 6.2<t<7.0:
        u=(t-6.2)/.8
        for k in range(14):
            x=int(20+u*110-k*2); y=int(30+u*45-k*.8)
            if 0<=x<w: img[y,x]=C('ffffff') if k<4 else C('9d9ac8')
    scroll(img,far,t*4); scroll(img,mid,t*11)
    scroll(img,near,t*30)
    # viaduct
    img[262:268]=C('2a2745'); img[262]=C('6f6890'); img[268:]=C('100f28')
    off=int(t*48)%36
    for x in range(-off,w+36,36):
        cv2.rectangle(img,(x,268),(x+6,319),C('2a2745'),-1)
        cv2.ellipse(img,(x+21,285),(15,15),0,180,360,C('2a2745'),2)
    # river glints
    for i in range(26):
        x=int((i*47-t*14)%w); y=292+(i*13)%27
        img[y,x:x+3+(i%4)]=C('6b4a72') if (i+int(t*3))%3 else C('d9a27a')
    # train
    bob=1 if int(t*8)%4==0 else 0
    lead=int(-40+ss(0,4.5,t)*178)
    def car(x,engine):
        y=242+bob
        cv2.rectangle(img,(x,y),(x+43,259),C('b0405a'),-1)
        img[y:y+2,max(0,x):max(0,x+44)]=C('e8c9a0')
        img[255:257,max(0,x):max(0,x+44)]=C('f2d27a')
        for k in range(4):
            wx=x+4+k*10
            if engine and k==3: wx+=2
            cv2.rectangle(img,(wx,y+4),(wx+6,y+10),C('ffe39a'),-1)
            if (k*7+x//200)%3==0: cv2.rectangle(img,(wx+2,y+7),(wx+3,y+10),C('7a4b4a'),-1)
        if engine:
            cv2.fillConvexPoly(img,np.array([(x+44,y),(x+52,y+8),(x+53,259),(x+44,259)]),C('b0405a'))
        for wx in (x+7,x+36):
            cv2.circle(img,(wx,260),2,C('0a0a14'),-1)
    for i in range(4): car(lead-i*46,i==0)
    # headlight
    hx=lead+53
    if hx<w:
        ov=img.copy(); cv2.fillConvexPoly(ov,np.array([(hx,252),(hx+60,240),(hx+60,264)]),C('ffe8a0'))
        cv2.addWeighted(ov,.25,img,.75,0,img)
    # smoke
    for k in range(14):
        u=(t*1.1+k/14)%1
        x=int(lead+34-u*75); y=int(238-u*26-np.sin(u*9+k)*2)
        if 0<=x<w: cv2.circle(img,(x,y),int(1+u*5),C('8d83ab') if u<.6 else C('5a5285'),-1)
    # snow
    for i in range(110):
        sp=12+(i%3)*9
        x=int((i*83+np.sin(t+i)*4-t*(6+i%5))%w); y=int((i*59+t*sp)%h)
        img[y,x]=C('ffffff') if i%3==2 else C('b9b2dc')
    big=cv2.resize(img,(W,H),interpolation=cv2.INTER_NEAREST)
    put_text(big,T1,float(ss(7.5,9,t)))
    return big
T1=text_layer('막차는 별 사이로',GAE,90,(216,246,255),540,640)
au=Audio(DUR,5)
def sq(at,m,d=.22,g=.09,pan=0):
    n=int(d*SR); t=np.arange(n)/SR; f=440*2**((m-69)/12)
    au.put(at,(np.sign(np.sin(2*np.pi*f*t))*np.exp(-t*7)).astype(np.float32),pan,g)
mel=[76,79,83,81,79,76,74,76, 72,76,79,83,81,79,76,79]
for i in range(44): sq(.2+i*.26,mel[i%16],pan=np.sin(i/3)*.3)
for i in range(11): 
    sq(.2+i*1.04,[45,41,48,43][(i//2)%4],.9,.1)
for i in range(46): au.noise(.1+i*.26,.06,.09 if i%4 in(0,1) else .04,300,1500,env=lambda x:np.exp(-x*50))
run('5_pixel',DUR,frame,au)
