from common import *
DUR=15.0
A=cv2.LINE_AA
def C(h): return (int(h[4:6],16),int(h[2:4],16),int(h[0:2],16))
INK=C('2b2a33'); BLUE=C('4c86c6'); YEL=C('f2b533'); GRN=C('4f9d69'); RED=C('d9604c')
pap=paper((240,246,250),9,8)
for y in range(60,H,48):
    for x in range(36,W,48): cv2.circle(pap,(x,y),2,(200,206,210),-1,A)
def ell(cx,cy,rx,ry,n=60): return [(cx+rx*np.cos(a),cy+ry*np.sin(a)) for a in np.linspace(-1.7,4.7,n)]
def rect(x,y,w,h): return [(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)]
def rough(pts,seed,amp=3.0):
    r=np.random.default_rng(seed); p=np.array(pts,float); out=[]
    for a,b in zip(p[:-1],p[1:]):
        d=b-a; L=np.linalg.norm(d); n=max(2,int(L/16)); u=np.linspace(0,1,n)[:,None]
        nrm=np.array([-d[1],d[0]])/(L+1e-6)
        bow=r.normal(0,amp*.9)*np.sin(np.pi*u)
        seg=a+d*u+nrm*bow+r.normal(0,amp,2)*(1-u)+r.normal(0,amp,2)*u
        out.append(seg)
    return np.vstack(out)
class Shape:
    def __init__(s,pts,t0,dur,fill=None,color=INK,w=6,seed=0,gap=20,ang=-.72,amp=3.0):
        s.t0,s.dur,s.color,s.w=t0,dur,color,w
        s.v=[[rough(pts,seed*17+b*101+k,amp) for k in range(2)] for b in range(3)]
        s.h=None
        if fill:
            m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(pts,np.int32)],255)
            c,sn=np.cos(ang),np.sin(ang); P=np.array(pts,float)
            u=P@np.array([c,sn]); v=P@np.array([-sn,c])
            r=np.random.default_rng(seed); segs=[]
            for vv in np.arange(v.min()+gap/2,v.max(),gap):
                us=np.arange(u.min(),u.max(),2.0)
                X=(us*c-vv*sn).astype(int); Y=(us*sn+vv*c).astype(int)
                ins=np.zeros(len(us),bool); ok=(X>=0)&(X<W)&(Y>=0)&(Y<H); ins[ok]=m[Y[ok],X[ok]]>0
                idx=np.flatnonzero(np.diff(np.r_[0,ins.astype(int),0]))
                for i,j in zip(idx[::2],idx[1::2]):
                    if j-i>4: segs.append([(X[i],Y[i]),(X[j-1],Y[j-1])])
            s.h=[[rough(g,seed*31+b*7+k,2.2) for k,g in enumerate(segs)] for b in range(3)]
            s.fc=fill; s.gap=gap
    def draw(s,img,t):
        if t<s.t0: return
        b=int(t*7)%3
        u=min(1,(t-s.t0)/s.dur)
        if s.h:
            f=ss(s.t0+s.dur*.6,s.t0+s.dur+.55,t); segs=s.h[b]; n=int(len(segs)*f)
            if n: cv2.polylines(img,[(q*8).astype(np.int32) for q in segs[:n]],False,s.fc,max(3,int(s.gap*.27)),A,3)
        for k,q in enumerate(s.v[b]):
            n=int(len(q)*min(1,u*(1 if k==0 else .93)))
            if n>1: cv2.polylines(img,[(q[:n]*8).astype(np.int32)],False,s.color,s.w if k==0 else max(2,s.w//2),A,3)
shapes=[]; texts=[]; n_=[0]; SC=[None]
def S(pts,t0,dur,**k):
    if SC[0]:
        ox,oy=SC[0]; pts=[(ox+(x-ox)*.76,oy+(y-oy)*.76) for x,y in pts]
        if 'gap' in k: k['gap']*=.8
    n_[0]+=1; shapes.append(Shape(pts,t0,dur,seed=n_[0],**k))
def T(s,x,y,size,t0,color=INK,font=GAE,dur=.6): texts.append((text_layer(s,font,size,color,x,y),t0,dur))
T('아이디어가 앱이 되기까지',540,262,84,0.2,dur=1.0)
S([(150,322),(930,314)],1.0,.5,color=YEL,w=14)
cards=[(350,'1. 아이디어','“이거 있으면 좋겠다”',YEL),(625,'2. 화면 스케치','종이에 먼저 그린다',BLUE),(900,'3. 코드','작게 만들고 고친다',GRN),(1175,'4. 출시','써 본 사람의 말 듣기',RED)]
for i,(y,title,sub,col) in enumerate(cards):
    t0=1.6+i*2.6
    S(rect(90,y,900,225),t0,.8,w=6)
    T(title,690,y+78,78,t0+.9)
    T(sub,690,y+165,70,t0+1.3,color=C('3f3e4a'),font=PEN)
    cx,cy=250,y+112; a=t0+.4; SC[0]=(cx,cy)
    if i==0:
        S(ell(cx,cy-25,70,70),a,.6,fill=YEL,gap=17,amp=1.4)
        S(rect(cx-32,cy+46,64,42),a+.5,.35,fill=C('9a98a5'),gap=12,ang=0,w=5)
        for k,an in enumerate([-3.14,-2.36,-1.57,-.79,0]):
            S([(cx+94*np.cos(an),cy-25+94*np.sin(an)),(cx+125*np.cos(an),cy-25+125*np.sin(an))],a+1+k*.08,.15,color=YEL,w=8)
    if i==1:
        S(rect(cx-65,cy-110,130,220),a,.6,w=7)
        S(rect(cx-45,cy-80,90,60),a+.5,.35,fill=BLUE,gap=14,w=4)
        for k in range(3): S([(cx-42,cy+10+k*30),(cx+42-k*18,cy+10+k*30)],a+.8+k*.15,.2,w=5)
    if i==2:
        S(rect(cx-105,cy-85,210,170),a,.6,fill=GRN,gap=26,w=6)
        S([(cx-25,cy-35),(cx-68,cy),(cx-25,cy+35)],a+.6,.35,w=10)
        S([(cx+25,cy-35),(cx+68,cy),(cx+25,cy+35)],a+.9,.35,w=10)
        S([(cx+12,cy-50),(cx-12,cy+50)],a+1.2,.25,w=8)
    if i==3:
        S([(cx,cy-115),(cx+38,cy-60),(cx+38,cy+45),(cx-38,cy+45),(cx-38,cy-60),(cx,cy-115)],a,.6,fill=RED,gap=15)
        S([(cx-38,cy),(cx-80,cy+70),(cx-38,cy+45)],a+.5,.25); S([(cx+38,cy),(cx+80,cy+70),(cx+38,cy+45)],a+.6,.25)
        S(ell(cx,cy-35,20,20,30),a+.8,.25,w=5)
        S([(cx-24,cy+58),(cx,cy+115),(cx+24,cy+58)],a+1.1,.3,color=YEL,w=10)
    SC[0]=None
    if i<3:
        S([(540,y+230),(550,y+250),(540,y+268)],t0+2.0,.3,w=7,amp=1.5)
        S([(522,y+250),(540,y+270),(560,y+248)],t0+2.3,.2,w=7,amp=1.5)
T('그리고 다시 1번으로',540,1452,80,12.4,color=RED,font=PEN,dur=.9)
S([(300,1500),(780,1494)],13.2,.4,color=RED,w=8)
def frame(t):
    img=pap.copy()
    for s in shapes: s.draw(img,t)
    for layer,t0,d in texts: put_text(img,layer,float((t-t0)/d))
    return img
au=Audio(DUR,4)
for i,s in enumerate(shapes):
    d=min(s.dur,.5)
    au.noise(s.t0,max(.08,d),.035,1500,6500,env=lambda x,d=max(.08,d):np.sin(np.pi*np.clip(x/d,0,1)),pan=(s.v[0][0][0,0]/540-1))
for i,(ns) in enumerate([(72,76),(74,79),(76,81),(79,84)]):
    t0=1.6+i*2.6
    au.pluck(t0,ns[0],.2); au.pluck(t0+.9,ns[1],.24)
for i in range(24):
    au.pluck(.2+i*.6,[48,55,57,55][i%4],.09,1.2)
au.pad(12.3,2.7,[60,64,67,72],.04); au.pluck(12.4,84,.22,2.5)
run('4_shapes',DUR,frame,au)
