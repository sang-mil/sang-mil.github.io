from common import *
DUR=13.0
rng=np.random.default_rng(7)
base=paper((228,240,246),3,9)
grain=noise(H,W,5,11,3); blotch=noise(H,W,130,12,4)
dx=(noise(H,W,60,13,5)-.5)*70; dy=(noise(H,W,60,14,5)-.5)*70
fx=(noise(H,W,9,15,2)-.5)*9; fy=(noise(H,W,9,16,2)-.5)*9
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
mx=xx+dx+fx; my=yy+dy+fy
tnoise=noise(H,W,90,17,5)-.5
def bgr(h): return np.array([int(h[4:6],16),int(h[2:4],16),int(h[0:2],16)],np.float32)/255
class Wash:
    def __init__(s,mask,color,t0,dur,origin,strength=.8,edge=.55,warp=True,soft=None,grad=None):
        m=mask.astype(np.float32)/255
        if warp: m=cv2.remap(m,mx,my,cv2.INTER_LINEAR)
        m=cv2.GaussianBlur(m,(0,0),1.2)
        ys,xs=np.nonzero(m>.01); pad=8
        s.y0,s.y1,s.x0,s.x1=max(0,ys.min()-pad),min(H,ys.max()+pad),max(0,xs.min()-pad),min(W,xs.max()+pad)
        sl=(slice(s.y0,s.y1),slice(s.x0,s.x1))
        mm=m[sl]
        ed=np.clip(mm-cv2.GaussianBlur(mm,(0,0),9),0,1)
        d=mm*strength*(.55+.75*blotch[sl]+(grain[sl]-.5)*.55)+ed*edge
        if soft is not None: d*=soft[sl]
        d=np.clip(d,0,1)
        c=np.broadcast_to(color,(H,W,3)) if grad is None else grad
        s.abs=(d[...,None]*(1-c[sl])).astype(np.float32)
        ox,oy=origin
        dist=np.hypot(xx[sl]-ox,yy[sl]-oy); dist=dist/dist[mm>.3].max()
        s.T=np.clip(dist*.85+tnoise[sl]*.5,0,1.1).astype(np.float32)
        s.t0,s.dur=t0,dur; s.baked=False
    def draw(s,img,p):
        a=np.clip((p*1.3-s.T)/.14,0,1).astype(np.float32)
        ring=np.clip(1-np.abs(p*1.3-s.T-.08)/.1,0,1) if p<1 else 0
        k=a*(1+.6*ring) if p<1 else a
        roi=img[s.y0:s.y1,s.x0:s.x1]
        roi[:]=(roi*np.clip(1-s.abs*(k[...,None] if np.ndim(k) else k),0,1)).astype(np.uint8)
def poly(pts):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(pts,np.int32)],255,cv2.LINE_AA); return m
def ridge(y,peaks,bottom,seed):
    r=np.random.default_rng(seed)
    pts=[(x+0,y+v) for x,v in peaks]
    fine=[]
    for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
        for i in range(8):
            u=i/8; fine.append((x1+(x2-x1)*u, y1+(y2-y1)*u+r.normal(0,7)))
    return poly(fine+[pts[-1],(pts[-1][0],bottom),(pts[0][0],bottom)])
WL=1180  # waterline
washes=[]
def grad(stops):
    ys=[s[0] for s in stops]; g=np.zeros((H,W,3),np.float32)
    for ch in range(3): g[...,ch]=np.interp(np.arange(H),ys,[bgr(s[1])[ch] for s in stops])[:,None]
    return g
skyfade=np.clip((yy-150)/260,0,1)*np.clip((WL+20-yy)/90,0,1)
sunhole=1-.85*np.clip(1-(np.hypot(xx-705,yy-600)-95)/40,0,1)
washes.append(Wash(poly([(40,230),(1040,200),(1050,WL),(30,WL)]),None,.3,2.4,(200,420),.62,.3,soft=skyfade*sunhole,
    grad=grad([(0,'7fa9d6'),(520,'a9c4e2'),(760,'f2c4b0'),(960,'f7b98a'),(1920,'f7d9a0')])))
m=np.zeros((H,W),np.uint8); cv2.circle(m,(705,600),88,255,-1,cv2.LINE_AA)
washes.append(Wash(m,bgr('f08a3c'),1.9,1.0,(680,570),.85,.45,warp=False))
washes.append(Wash(ridge(0,[(30,1010),(190,850),(330,940),(520,760),(700,930),(860,860),(1050,990)],WL,1),bgr('8d8fc0'),2.6,1.5,(520,790),.72,.6))
washes.append(Wash(ridge(0,[(30,1000),(150,960),(300,1090),(450,1150),(640,1175),(700,1190)],WL,2),bgr('4f8b93'),3.6,1.3,(120,980),.8,.6))
washes.append(Wash(ridge(0,[(520,1185),(660,1090),(800,1030),(930,975),(1055,940)],WL,3),bgr('3f7a6e'),4.2,1.3,(1020,960),.82,.6))
water=poly([(30,WL-10),(1050,WL-12),(1045,1640),(830,1665),(500,1640),(200,1675),(35,1645)])
wsoft=np.clip((1690-yy)/200,0,1)
# leave a light path under the sun
wsoft=wsoft*(1-.8*np.exp(-((xx-705)/(55+np.clip(yy-WL,0,500)*.16))**2)*ss(.45,.55,cv2.resize(noise(H//9+1,W//50+2,2,5,1),(W,H))))
washes.append(Wash(water,None,4.9,1.8,(150,1250),.62,.4,soft=wsoft.astype(np.float32),
    grad=grad([(0,'f3b592'),(WL,'e9b7a8'),(1330,'8fb3d8'),(1920,'5f8fc0')])))
def reflect(src,color,t0,strength,seed):
    m=cv2.warpAffine(src,np.float32([[1,0,0],[0,-.62,WL*1.62]]),(W,H))
    m=cv2.remap(m,xx+((noise(H,W,14,seed+5,2)-.5)*26).astype(np.float32),yy,cv2.INTER_LINEAR); m[:WL+8]=0
    n=cv2.resize(noise(H//8+1,W//40+2,3,seed,2),(W,H),interpolation=cv2.INTER_LINEAR)
    br=1-.85*ss(.54,.64,n)
    s=np.clip((WL+330-yy)/300,0,1)*cv2.GaussianBlur(br.astype(np.float32),(0,0),1.5)
    return Wash(m,bgr(color),t0,1.2,(540,WL+10),strength,.15,soft=s)
washes.append(reflect(ridge(0,[(30,1010),(190,850),(330,940),(520,760),(700,930),(860,860),(1050,990)],WL,1),'8d8fc0',5.8,.55,21))
washes.append(reflect(ridge(0,[(30,1000),(150,960),(300,1090),(450,1150),(640,1175),(700,1190)],WL,2),'3f7a6e',6.2,.75,22))
washes.append(reflect(ridge(0,[(520,1185),(660,1090),(800,1030),(930,975),(1055,940)],WL,3),'336157',6.4,.75,23))
def pine(x,base_y,h,seed):
    r=np.random.default_rng(seed); m=np.zeros((H,W),np.uint8)
    cv2.line(m,(x,base_y),(x,base_y-h),255,7,cv2.LINE_AA)
    for i in range(26):
        u=i/26; y=base_y-h*.12-h*.88*u; w=h*.24*(1-u)+6
        for s in (-1,1):
            ww=w*r.uniform(.7,1.2)
            cv2.fillPoly(m,[np.array([(x,y-h*.05),(x+s*ww,y+h*.035+r.uniform(-6,6)),(x,y+h*.015)],np.int32)],255,cv2.LINE_AA)
    return m
k=0
for x,h,by,c,t0 in [(930,330,1192,'2c5447',6.9),(1000,450,1205,'1f4238',7.2),(860,230,1188,'3b6a57',7.5),(105,150,1190,'2c5447',7.7),(160,100,1188,'3b6a57',7.9)]:
    p=pine(x,by,h,40+k); k+=1
    washes.append(Wash(p,bgr(c),t0,.8,(x,by),.95,.3,warp=False))
m=np.zeros((H,W),np.uint8)
cv2.fillPoly(m,[np.array([(330,1330),(520,1327),(485,1362),(375,1364)],np.int32)],255,cv2.LINE_AA)
washes.append(Wash(m,bgr('6b3a2a'),8.0,.6,(330,1340),.95,.5,warp=False))
m=np.zeros((H,W),np.uint8); cv2.line(m,(425,1326),(425,1205),255,5,cv2.LINE_AA)
cv2.fillPoly(m,[np.array([(432,1210),(505,1312),(432,1316)],np.int32)],255,cv2.LINE_AA)
washes.append(Wash(m,bgr('c5563f'),8.4,.6,(425,1320),.8,.4,warp=False))
m=np.zeros((H,W),np.uint8)
for dx_,w_,y_ in [(0,190,1372),(20,120,1388),(-10,80,1404),(10,45,1420)]:
    cv2.line(m,(425+dx_-w_//2,y_),(425+dx_+w_//2,y_),255,6,cv2.LINE_AA)
washes.append(Wash(m,bgr('6b4a55'),8.7,.5,(425,1370),.7,.1,warp=True))
washes.sort(key=lambda w:w.t0)
canvas=base.copy()
title=text_layer('비 갠 뒤, 호수',PEN,120,(72,58,52),540,340)
def frame(t):
    for w in washes:
        if not w.baked and t>=w.t0+w.dur: w.draw(canvas,1.0); w.baked=True
    img=canvas.copy()
    for w in washes:
        if not w.baked and t>w.t0: w.draw(img,float((t-w.t0)/w.dur))
    a=ss(8.6,10,t)
    if a>0:
        sl=img[WL+4:1680]; h=sl.shape[0]; d=np.linspace(0,1,h,dtype=np.float32)
        yg,xg=np.mgrid[0:h,0:W].astype(np.float32)
        off=(np.sin(yg/7.5-t*3.2)*4.5+np.sin(yg/19+xg/90+t*1.7)*3)*a*(.3+d[:,None])
        sl[:]=cv2.remap(sl,xg+off.astype(np.float32),yg,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    for i,(bx,by,s,t0) in enumerate([(230,520,26,8.6),(300,480,19,8.9),(170,470,15,9.2)]):
        al=ss(t0,t0+.6,t)
        if al>0:
            x=bx+(t-t0)*38; y=by-(t-t0)*9+np.sin(t*2+i)*5; f=np.sin((t*2.2+i*.37)*2*np.pi)*s*.35
            ov=img.copy()
            for sgn in (-1,1):
                pts=np.array([(x,y),(x+sgn*s*.55,y-s*.35-f*.4),(x+sgn*s*1.25,y-f)],np.float32)
                cv2.polylines(ov,[(pts*16).astype(np.int32)],False,(70,55,60),4,cv2.LINE_AA,4)
            cv2.addWeighted(ov,al*.85,img,1-al*.85,0,img)
    put_text(img,title,float(ss(9.6,11.2,t)))
    return img
au=Audio(DUR,1)
au.pad(0,DUR,[50,57,62,66],.035)
for w in washes:
    au.noise(w.t0,min(w.dur,1.6),.045,900,5000,env=lambda x,d=min(w.dur,1.6):np.sin(np.pi*np.clip(x/d,0,1))**2,pan=(w.x0+w.x1)/W-1)
for i,(w,n) in enumerate(zip(washes,[62,69,74,66,71,73,69,66,64,76,78,74,81,78,83,86])):
    au.pluck(w.t0+.05,n,.2,pan=(w.x0+w.x1)/W-1)
for t,n in [(9.6,74),(9.95,78),(10.3,81),(10.9,86)]: au.pluck(t,n,.22,3)
run('1_watercolor',DUR,frame,au)
