from common import *
DUR=12.0
rng=np.random.default_rng(3)
def C(h): return np.array([int(h[4:6],16),int(h[2:4],16),int(h[0:2],16)],np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
HOR=1150
ref=np.zeros((H,W,3),np.float32)
def vgrad(mask,stops):
    ys=[s[0] for s in stops]
    for ch in range(3):
        col=np.interp(np.arange(H),ys,[C(s[1])[ch] for s in stops]).astype(np.float32)
        ref[...,ch][mask]=np.broadcast_to(col[:,None],(H,W))[mask]
vgrad(yy<HOR,[(0,'101a45'),(500,'1f3f86'),(850,'3d74ad'),(HOR,'93b9b5')])
vgrad(yy>=HOR,[(HOR,'4e7f93'),(1400,'1f4470'),(1920,'0c1a3d')])
MOON=(250,400)
# flow field (angle) : drifting curls in the sky, flat bands on the sea
pot=noise(H,W,420,31,3)*900+noise(H,W,170,32,2)*170
for cx,cy,R,sg in [(690,520,250,1),(380,800,180,-1),(940,240,150,-1),(MOON[0],MOON[1],190,1)]:
    pot+=sg*R*1.7*np.exp(-((xx-cx)**2+(yy-cy)**2)/(2*(R*.62)**2))
pot+=yy*.55
gy,gx=np.gradient(cv2.GaussianBlur(pot,(0,0),12))
ux,uy=-gy,gx
# orient mostly rightward
n=np.hypot(ux,uy)+1e-6; ux/=n; uy/=n
sea=yy>=HOR
ux[sea]=1; uy[sea]=(np.sin(xx/70+yy/13)*.09)[sea]
# swirl highlights and moon
band=noise(H,W,120,33,3)
streak=np.clip(np.sin(pot/26+band*5)*1.6-.6,0,1)*(yy<HOR-60)
ref+=streak[...,None]*(C('a9d0d8')-ref)*.55
d=np.hypot(xx-MOON[0],yy-MOON[1])
glow=np.exp(-((np.clip(d-70,0,None))/95.0)**2)*(.85+.3*np.sin(d/17))
ref+=np.clip(glow,0,1)[...,None]*(C('f6d77a')-ref)
ref[d<78]=C('fbeeb0')
def fill(pts,col,ang=None,jit=10):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(pts,np.int32)],255)
    m=m>0; ref[m]=C(col)+(noise(H,W,22,len(col)+int(pts[0][0]),2)[m][:,None]-.5)*jit*2
    if ang is not None: ux[m]=np.cos(ang); uy[m]=np.sin(ang)
# far hills
fill([(0,1085),(170,1000),(330,1055),(520,1110),(700,1150),(0,1150)],'1b3458',.25)
# headland with village
fill([(380,1175),(520,1100),(680,1050),(800,990),(930,960),(1080,905),(1080,1215),(760,1205),(520,1190)],'17303a',-.25,14)
fill([(380,1175),(520,1190),(760,1205),(1080,1215),(1080,1260),(700,1232)],'2a2b3f',0)
windows=[]
for x,y,w,h,wc in [(520,1125,58,44,'c9c2b5'),(590,1095,66,52,'b9674f'),(668,1070,54,48,'d8cfbd'),(735,1100,70,50,'5f7f9a'),(640,1145,74,46,'cbb89a'),(815,1040,62,54,'d4c6ae'),(875,1085,76,56,'a9553f'),(955,1030,66,58,'c7bfb0'),(960,1120,82,58,'56748c'),(790,1140,64,44,'d2c4a5')]:
    fill([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],wc,1.57,8)
    fill([(x-9,y+3),(x+w/2,y-28),(x+w+9,y+3)],['8c3b33','2f4f6e','6b3a44'][x%3],-.4,8)
    windows.append((x+int(w*.28),y+int(h*.3)))
    if w>60: windows.append((x+int(w*.64),y+int(h*.3)))
# lighthouse on the point
LX,LY=452,905
fill([(430,1172),(440,940),(466,940),(478,1172)],'ece3d0',1.57,6)
for a,b in [(985,1025),(1070,1112)]: fill([(436,a),(470,a),(473,b),(434,b)],'b24a3a',0,6)
fill([(434,942),(437,915),(470,915),(473,942)],'25263a',0)
fill([(440,915),(453,884),(467,915)],'8c3b33',-.5)
fill([(350,1185),(420,1150),(500,1168),(540,1198),(330,1202)],'22283c',0)
# reflections of village and moon
src=ref.copy()
refl=src[np.clip((2*HOR+50-yy).astype(int),0,H-1),np.clip((xx+np.sin(yy/11)*9).astype(int),0,W-1)]
rm=sea&(yy>1232)&(yy<1520)&(xx>330)
k=(np.clip(1-(yy-1232)/290,0,1)*.45*(np.sin(yy/8+band*9)>-.2))[...,None]
ref=np.where(rm[...,None],ref*(1-k)+refl*k,ref).astype(np.float32)
mpath=np.exp(-((xx-MOON[0]-np.sin(yy/23)*14)/(35+np.clip(yy-HOR,0,None)*.19))**2)*sea*(np.sin(yy/6.5+band*16)>.1)
ref+=(mpath*.92)[...,None]*(C('f3d680')-ref)
ref=np.clip(ref,0,255)
under=cv2.GaussianBlur(ref,(0,0),5).astype(np.uint8)
def strokes(step,length,width,mask=None,seed=0):
    r=np.random.default_rng(seed)
    gy_,gx_=np.mgrid[0:H:step,0:W:step]
    x=(gx_+r.uniform(0,step,gx_.shape)).ravel(); y=(gy_+r.uniform(0,step,gy_.shape)).ravel()
    x=np.clip(x,0,W-1); y=np.clip(y,0,H-1); xi,yi=x.astype(int),y.astype(int)
    keep=np.ones(len(x),bool) if mask is None else mask[yi,xi]
    x,y,xi,yi=x[keep],y[keep],xi[keep],yi[keep]; n=len(x)
    col=ref[yi,xi]*r.uniform(.86,1.16,(n,1))+r.normal(0,7,(n,3))
    dx,dy=ux[yi,xi],uy[yi,xi]
    L=length*r.uniform(.6,1.4,n); wd=width*r.uniform(.7,1.3,n)
    return dict(x=x,y=y,dx=dx,dy=dy,L=L,w=wd,c=col,ph=r.random(n),od=r.random(n),xi=xi,yi=yi)
solid=np.zeros((H,W),bool)
solid_m=np.zeros((H,W),np.uint8)
cv2.fillPoly(solid_m,[np.array([(380,1175),(520,1100),(800,985),(1080,900),(1080,1235),(520,1195)],np.int32)],255)
cv2.fillPoly(solid_m,[np.array([(425,1180),(437,915),(453,880),(470,915),(483,1180)],np.int32)],255)
solid=solid_m>0
base_s=strokes(19,46,11,~solid,1)
fine=strokes(9,14,6,solid,2)
# speed: full in the sky, calmer on the sea, still on buildings
base_s['v']=np.where(base_s['y']<HOR,.5,.25)
fine['v']=np.zeros(len(fine['x']))+.0
def paint(img,S,t,grow,beam):
    ph=(S['ph']+t*S['v']) %1
    travel=(ph-.5)*S['L']*1.1*(S['v']>0)
    cx=S['x']+S['dx']*travel; cy=S['y']+S['dy']*travel
    size=(.35+.65*np.sin(np.pi*ph)) if S['v'].any() else np.full(len(ph),.9)
    hx=S['dx']*S['L']*size/2; hy=S['dy']*S['L']*size/2
    col=S['c'].copy()
    # lighthouse beam
    if beam is not None:
        ang=np.arctan2(cy-LY,cx-LX); da=np.abs((ang-beam+np.pi)%(2*np.pi)-np.pi)
        dist=np.hypot(cx-LX,cy-LY)
        k=(np.clip(1-da/.13,0,1)*np.clip(1-dist/900,0,1)*(cy<HOR))[:,None]*.85
        col=col+k*(C('fff0b8')-col)
    tw=.93+.12*np.sin(t*3+S['ph']*40)
    col=np.clip(col*tw[:,None],0,255)
    hi=np.clip(col*1.2+10,0,255); lo=col*.72
    order=np.argsort(S['od'])
    if grow<1: order=order[S['od'][order]*.5+(S['y'][order]/H)*.5<grow]
    P=np.stack([cx-hx,cy-hy,cx+hx,cy+hy],1)
    P4=(P*4).astype(np.int32).tolist()
    w=np.maximum(2,(S['w']*(.6+.4*size))).astype(int).tolist()
    cl,hl,ll=col.tolist(),hi.tolist(),lo.tolist()
    line=cv2.line; A=cv2.LINE_AA
    for i in order.tolist():
        x1,y1,x2,y2=P4[i]; wi=w[i]
        line(img,(x1+6,y1+10),(x2+6,y2+10),ll[i],wi,A,2)
        line(img,(x1,y1),(x2,y2),cl[i],wi,A,2)
        line(img,(x1,y1-wi),(x2,y2-wi),hl[i],max(1,wi//4),A,2)
canvas_n=noise(H,W,3,5,2)
weave=((canvas_n-.5)*16+np.sin(xx*1.6)*np.sin(yy*1.6)*3).astype(np.int16)
vig=(1-.35*np.clip((np.hypot((xx-540)/760,(yy-960)/1250)-.55),0,1))
blank=paper((200,218,228),8,10)
title=text_layer('밤이 흐르는 마을',MJ,78,(215,240,255),540,1440)
def frame(t):
    grow=ss(0,3.2,t)*1.15
    if grow<1:
        img=blank.copy()
        m=ss(-.08,0,grow-.1-yy/H*.8-(canvas_n-.5)*.3)[...,None]
        img=(img*(1-m)+under*m).astype(np.uint8)
    else: img=under.copy()
    beam=-np.pi*.5+np.sin((t-3)*.9)*1.35 if t>3 else None
    paint(img,base_s,t,grow,beam)
    paint(img,fine,t,grow*1.0 if grow<1 else 1,None)
    if t>2.4:
        a=ss(2.4,3.4,t)
        g=np.zeros((H//4,W//4,3),np.float32)
        for i,(x,y) in enumerate(windows):
            f=(.75+.25*np.sin(t*5+i*1.9))*ss(2.4+i*.09,2.7+i*.09,t)
            if f<=0: continue
            cv2.rectangle(img,(x,y),(x+13,y+17),(int(90*f+40),int(215*f+30),int(255*f)),-1)
            cv2.circle(g,((x+6)//4,(y+8)//4),5,(30*f,120*f,190*f),-1)
        cv2.circle(g,(LX//4,(LY+23)//4),9,(120*a,220*a,255*a),-1)
        cv2.circle(g,(MOON[0]//4,MOON[1]//4),30,(30*a,70*a,80*a),-1)
        g=cv2.GaussianBlur(g,(0,0),6)*(1+.1*np.sin(t*2.3))
        img=cv2.add(img,cv2.resize(g,(W,H)).astype(np.uint8))
        cv2.circle(img,(LX+1,928),9,(190,245,255),-1,cv2.LINE_AA)
    img=np.clip((img.astype(np.int16)+weave[...,None])*vig[...,None],0,255).astype(np.uint8)
    put_text(img,title,float(ss(8,9.6,t)))
    return img
au=Audio(DUR,2)
for i,ch in enumerate([[45,52,57,60],[41,48,53,57],[43,50,55,59],[45,52,57,64]]):
    au.pad(i*3,3.8 if i<3 else 3,ch,.06)
    for j,n in enumerate([ch[1]+12,ch[2]+12,ch[3]+12,ch[2]+24,ch[3]+12,ch[2]+12]):
        au.pluck(i*3+j*.5,n,.13,2.5,pan=np.sin(i*2+j)*.5)
au.noise(0,DUR,.05,100,700,env=lambda t:(.55+.45*np.sin(t*1.4))*np.minimum(1,t/1.5))
run('2_painting',DUR,frame,au)
