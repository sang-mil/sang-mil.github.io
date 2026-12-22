from common import *
DUR=12.0
def C(s): return np.array((int(s[4:6],16),int(s[2:4],16),int(s[0:2],16)),np.float32)
rng=np.random.default_rng(21)
CX,CY,R=540,820,470
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# pieces: tree of seasons inside a round window, plus a lancet base
lab=np.zeros((H,W),np.int32)-1; cols=[]; order=[]
d=np.hypot(xx-CX,yy-CY); a=np.arctan2(yy-CY,xx-CX)
def cells(mask,n,palette,seed,key):
    r=np.random.default_rng(seed)
    ys,xs=np.nonzero(mask)
    idx=r.choice(len(ys),n,replace=False); sd=np.stack([xs[idx],ys[idx]],1).astype(np.float32)
    P=np.stack([xs,ys],1).astype(np.float32)
    for _ in range(3):
        best=np.full(len(P),1e12,np.float32); who=np.zeros(len(P),np.int32)
        for i,s in enumerate(sd):
            dd=((P-s)**2).sum(1); m=dd<best; best[m]=dd[m]; who[m]=i
        sd=np.array([P[who==i].mean(0) if (who==i).any() else sd[i] for i in range(n)])
    base=len(cols)
    lab[ys,xs]=base+who
    for i in range(n):
        cols.append(C(palette[r.integers(len(palette))])*r.uniform(.85,1.15)); order.append(key(sd[i]))
inner=d<360
ground=inner&(yy>1040+np.sin(xx/80)*22)
def M(f):
    m=np.zeros((H,W),np.uint8); f(m); return (m>0)&inner
trunk=M(lambda m:(cv2.fillPoly(m,[np.array([(500,1100),(518,950),(505,860),(420,760),(440,745),(525,830),(532,700),(555,700),(552,840),(650,735),(668,752),(575,890),(568,960),(595,1100)])],255)))
def canopy(m):
    for x,y,r in [(400,690,105),(540,600,135),(690,690,110),(470,780,70),(635,800,70)]: cv2.circle(m,(x,y),r,255,-1)
leaf=M(canopy)&~trunk&~ground
moon=np.hypot(xx-760,yy-590)<62
moon&=~leaf
sky=inner&~trunk&~leaf&~ground&~moon
cells(sky,60,['1d4fa0','2563b8','173d85','2f7bc4','23579c'],1,lambda s:2.0+np.hypot(s[0]-CX,s[1]-CY)/360*1.6)
cells(ground,22,['2e7d4f','3f9a55','1f5e42','7aa83c'],2,lambda s:1.0+abs(s[0]-CX)/500)
cells(trunk,14,['7a4324','91532c','65361f'],3,lambda s:1.8+(1100-s[1])/300)
cells(leaf,75,['e8a21c','f2c230','d8661f','c8392b','f0e05a','6fae3a'],4,lambda s:3.8+np.hypot(s[0]-540,s[1]-700)/240*1.8)
cells(moon,6,['fff1b0','ffe27a','fff8d8'],5,lambda s:6.0)
# rose ring
ring=(d>=374)&(d<R-22)
seg=(((a+np.pi)/(2*np.pi)*24).astype(int))%24
for i in range(24):
    m=ring&(seg==i); lab[m]=len(cols); cols.append(C(['b5243a','7b2d8e','1f6f8b','d98c1f'][i%4])); order.append(.2+i*.045)
    m2=m&(np.hypot(xx-(CX+411*np.cos((i+.5)/24*2*np.pi-np.pi)),yy-(CY+411*np.sin((i+.5)/24*2*np.pi-np.pi)))<27)
    lab[m2]=len(cols); cols.append(C('f4d35e')); order.append(.3+i*.045)
# lead lines
L=lab.astype(np.float32)
edge=((cv2.dilate(L,np.ones((3,3)))!=cv2.erode(L,np.ones((3,3))))).astype(np.uint8)*255
edge=cv2.dilate(edge,np.ones((5,5),np.uint8))
for rr,th in [(360,16),(374,8),(R-22,14),(R,30)]: cv2.circle(edge,(CX,CY),rr,255,th,cv2.LINE_AA)
lead=cv2.GaussianBlur(edge,(3,3),0).astype(np.float32)/255
cols=np.array(cols+[np.zeros(3,np.float32)]); order=np.array(order+[99])
N=len(cols)-1
# glass texture
tex=.82+.5*noise(H,W,70,31,4)+.22*(noise(H,W,7,32,2)-.5)
grad=np.zeros((H,W),np.float32)
for i in range(N):
    m=lab==i
    if not m.any(): continue
    ys,xs=np.nonzero(m); gx,gy=rng.normal(0,1,2); v=(xs*gx+ys*gy); v=(v-v.min())/(np.ptp(v)+1e-6)
    grad[m]=(v-.5)*.35
tex=(tex+grad-.12).astype(np.float32)
wall=noise(H,W,9,40,4); wall=(np.stack([30+wall*26,28+wall*24,30+wall*24],2)*np.clip(1.25-d/1300,0,1)[...,None]).astype(np.float32)
floor_y=1380
win=(d<R).astype(np.float32)
lead3=lead[...,None]
labi=np.where(lab<0,N,lab)
title=text_layer('빛이 지나가면',MJ,82,(200,232,255),540,1440)
def frame(t):
    on=ss(0,1,(t-order[:N])/.7)
    flash=np.exp(-((t-order[:N]-.3)/.22)**2)
    tab=np.zeros((N+1,3),np.float32)
    tab[:N]=cols[:N]*(.16+.92*on+.45*flash)[:,None]
    img=tab[labi]*tex[...,None]
    # sun sweeping behind the glass
    sx=np.interp(t,[6,11],[-200,1300])
    if 6<t<11: img*= (1+.75*np.exp(-(((xx-sx)+(yy-CY)*.45)/120)**2))[...,None]
    img=img*(1-lead3)+np.array((22,20,20),np.float32)*lead3
    out=wall.copy(); m=(labi<N)|((d<R+15)&(lead>.01)); out[m]=img[m]
    u8=np.clip(out,0,255).astype(np.uint8)
    small=cv2.resize(u8,(W//4,H//4),interpolation=cv2.INTER_AREA)
    gl=cv2.GaussianBlur((small*(cv2.resize(win,(W//4,H//4))[...,None])).astype(np.uint8),(0,0),14)
    u8=cv2.add(u8,cv2.resize((gl*.42).astype(np.uint8),(W,H)))
    # coloured light pooling on the floor
    proj=cv2.warpAffine(small,np.float32([[1.05,.28,-60],[0,.36,floor_y/4-(CY-R)/4*.36]]),(W//4,H//4))
    proj[:floor_y//4]=0
    proj=cv2.GaussianBlur(proj,(0,0),4)
    u8=cv2.add(u8,cv2.resize((proj*.55).astype(np.uint8),(W,H)))
    for i in range(70):
        x=int((i*151+np.sin(t*.5+i)*30+t*7)%W); y=int((i*233+t*(8+i%7)*2)%1700)
        c=int(90+80*np.sin(t*2+i))
        cv2.circle(u8,(x,y),1+i%3//2,(c,c+20,c+40),-1,cv2.LINE_AA)
    put_text(u8,title,float(ss(8,9.5,t)))
    return u8
au=Audio(DUR,6)
au.pad(0,DUR,[50,57,62,66,69],.045)
scale=[62,66,69,74,78,81,86]
times=np.sort(order[:N])
for k,t in enumerate(times[::7]):
    au.pluck(float(t),scale[k%7],.13,2.8,pan=np.sin(k)*.6)
for k,n in enumerate([74,78,81,86,90]): au.pluck(6.2+k*.7,n,.16,3.5,pan=(k-2)*.3)
run('6_glass',DUR,frame,au)
