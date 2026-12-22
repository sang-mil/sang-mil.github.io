from common import *
import math
A=cv2.LINE_AA
def C(s): return (int(s[4:6],16),int(s[2:4],16),int(s[0:2],16))
def I(p): return (np.array(p,np.float64)*16).astype(np.int32)
def poly(img,p,c): cv2.fillPoly(img,[I(p)],c,A,4)
def line(img,p,c,w,closed=False): cv2.polylines(img,[I(p)],closed,c,w,A,4)
def circ(img,x,y,r,c,w=-1):
    if r>=1: cv2.circle(img,(int(x*16),int(y*16)),int(r*16),c,w,A,4)
def back(u):
    u=min(1,max(0,u)); c=1.9; return 1+(c+1)*(u-1)**3+c*(u-1)**2
def s_(a,b,x): return float(ss(a,b,x))
TC={}
def txt(img,s,size,x,y,c,font=GAE,a=1.0,rv=1.0):
    k=(s,size,x,y,c,font)
    if k not in TC: TC[k]=text_layer(s,font,size,c,x,y)
    put_text(img,TC[k],rv,a)
def music(au,DUR,notes,step,start=.3,g=.13,dur=1.4,chord=(48,55,64)):
    au.pad(0,DUR,list(chord),.035)
    i=0; t=start
    while t<DUR-1:
        au.pluck(t,notes[i%len(notes)],g,dur,pan=math.sin(i)*.4); i+=1; t+=step
# ---------- flat infographic: the water cycle ----------
def infographic():
    DUR=13.0
    def frame(t):
        img=np.zeros((H,W,3),np.uint8); img[:]=C('2a2d6e')
        for i in range(70): circ(img,(i*197)%W,(i*331)%800,1.5+(i%3),C('5a5fb0'))
        # sun
        r=115*back((t-.4)/.6)
        for k in range(12):
            a=k/12*6.283+t*.4; line(img,[(230+math.cos(a)*r*1.25,650+math.sin(a)*r*1.25),(230+math.cos(a)*r*1.55,650+math.sin(a)*r*1.55)],C('ffd23f'),14)
        circ(img,230,650,r,C('ffd23f')); circ(img,230,650,r*.72,C('ffe27a'))
        # land and sea
        poly(img,[(520,1500),(640,1120),(760,900),(880,1100),(960,1010),(1080,1150),(1080,1500)],C('3fae7a'))
        poly(img,[(705,998),(760,900),(822,1003),(790,985),(765,1010),(735,984)],C('ffffff'))
        sea=[(x,1330+math.sin(x/70+t*2.4)*14) for x in range(-20,700,20)]
        poly(img,sea+[(690,1920),(-20,1920)],C('2f8fd8'))
        poly(img,[(680,1330),(760,1420),(1100,1470),(1100,1920),(660,1920)],C('2b7a5c'))
        for k in range(5):
            y=1400+k*85; line(img,[(x,y+math.sin(x/45+t*2+k)*8) for x in range(40+k*30,560-k*20,16)],C('6fc0f0'),7)
        # river
        riv=[(800,1010),(770,1100),(815,1180),(740,1260),(650,1345)]
        if t>8.6:
            line(img,riv[:max(2,int(2+s_(8.6,9.6,t)*3))],C('5fb8f5'),22)
        # vapour
        if t>2:
            for i in range(21):
                u=(t*.42+i/21)%1; x=90+(i*71)%430+math.sin(u*9+i)*18; y=1310-u*560
                circ(img,x,y,(10+(i%3)*4)*math.sin(math.pi*u)*s_(2,3,t),C('bfe6ff'))
        # cloud
        k=back((t-4.2)/.8); cx=250+s_(5.5,8,t)*520; cy=640
        dark=s_(6.8,7.6,t)
        cc=tuple(int(a*(1-dark)+b*dark) for a,b in zip(C('ffffff'),C('aab4d8')))
        for dx,dy,rr in [(-110,20,75),(-30,-30,105),(75,-5,90),(140,35,62),(20,35,95)]:
            circ(img,cx+dx*k,cy+dy*k,rr*k,cc)
        if t>7.6:
            for i in range(34):
                u=(t*1.5+i*.137)%1; x=cx-150+(i*47)%310; y=cy+110+u*300
                line(img,[(x,y),(x-6,y+26)],C('8fd0ff'),8)
        txt(img,'물은 어디로 갈까?',96,540,260,C('ffffff'),a=s_(.2,.8,t))
        for t0,t1,s,c in [(2.2,4.3,'① 햇빛에 증발','ffd23f'),(4.3,7.4,'② 구름이 된다','bfe6ff'),(7.4,9.4,'③ 비로 내린다','8fd0ff'),(9.4,99,'④ 강을 따라 바다로','7ee0a8')]:
            if t0<=t<t1:
                y=int(380+(1-back((t-t0)/.4))*30)
                cv2.rectangle(img,(230,y-52),(850,y+52),C('1c1e4f'),-1); txt(img,s,70,540,y,C(c))
        return img
    au=Audio(DUR,15); music(au,DUR,[72,76,79,76,74,77,81,77],.45)
    for t in (2.2,4.3,7.4,9.4): au.pluck(t,88,.22,1.6)
    au.noise(7.6,5,.08,1500,8000)
    run('15_infographic',DUR,frame,au)
# ---------- map route (stylised, not a real map) ----------
def maproute():
    DUR=12.0
    base=paper((180,214,230),31,10)
    cv2.rectangle(base,(0,0),(W,H),C('a9cbd6'),-1)
    rng=np.random.default_rng(2)
    def blob(cx,cy,rx,ry,col,seed):
        r=np.random.default_rng(seed); n=200; a=np.linspace(0,6.283,n)
        k=1+sum(r.uniform(.02,.09)/m*3*np.sin(m*a+r.uniform(0,6)) for m in (3,5,8,13))
        p=np.stack([cx+np.cos(a)*rx*k,cy+np.sin(a)*ry*k],1)
        for d in (26,13): line(base,p+(0,0),C('c4dde3' if d==26 else 'd8ebee'),d,True)
        poly(base,p,C(col)); line(base,p,C('6b5a45'),4,True)
    blob(510,900,400,560,'eadfbf',5); blob(830,1590,120,90,'eadfbf',8); blob(150,1650,80,60,'eadfbf',9)
    for i in range(70):
        x,y=int(rng.integers(230,800)),int(rng.integers(500,1300))
        line(base,[(x-20,y+12),(x,y-16),(x+20,y+12)],C('a8936c'),4)
    pts=np.array([(300,520),(430,640),(380,790),(560,880),(700,820),(720,1010),(560,1120),(480,1290),(640,1380),(830,1590)],float)
    def spline(P,n=60):
        out=[]; Q=np.vstack([P[0],P,P[-1]])
        for i in range(1,len(Q)-2):
            p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
            for u in np.linspace(0,1,n,endpoint=False):
                out.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
        return np.array(out)
    route=spline(pts)
    stops=[(0,'출발: 작은 마을'),(3,'고개 넘기'),(6,'강가에서 쉬기'),(9,'도착: 섬')]
    def frame(t):
        img=base.copy()
        u=s_(1.0,9.5,t); n=max(2,int(u*(len(route)-1)))
        for i in range(0,n-12,24): line(img,route[i:i+14],C('c2412d'),12)
        head=route[n]
        for j,(k,name) in enumerate(stops):
            idx=min(k*60,len(route)-1)
            if n>=idx-2 and t>.6:
                t_hit=1.0 if k==0 else None
                p=route[idx]
                circ(img,p[0],p[1],22,C('ffffff')); circ(img,p[0],p[1],13,C('c2412d'))
                bx=int(p[0]+(190 if p[0]<540 else -190)); by=int(p[1]-55)
                bx=max(200,min(840,bx))
                cv2.rectangle(img,(bx-165,by-40),(bx+165,by+40),C('fffaf0'),-1); cv2.rectangle(img,(bx-165,by-40),(bx+165,by+40),C('6b5a45'),3)
                txt(img,name,48,bx,by,C('3a2e22'))
        if u<1:
            x,y=head; b=abs(math.sin(t*9))*10
            poly(img,[(x,y-8-b),(x-30,y-62-b),(x+30,y-62-b)],C('1f5f8b')); circ(img,x,y-70-b,32,C('1f5f8b')); circ(img,x,y-70-b,13,C('ffffff'))
        txt(img,'지도 위의 하루 여행',86,540,270,C('3a2e22'),a=s_(.2,.9,t))
        # camera follows, then pulls back
        z=1.35-.35*s_(8.6,10.2,t); fx=head[0]*(1-s_(8.6,10.2,t))+540*s_(8.6,10.2,t); fy=head[1]*(1-s_(8.6,10.2,t))+960*s_(8.6,10.2,t)
        z=1+(z-1)*s_(.6,1.6,t)
        fx=min(max(fx,540/z),W-540/z); fy=min(max(fy,960/z),H-960/z)
        M=np.float32([[z,0,540-fx*z],[0,z,960-fy*z]])
        out=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR)
        cv2.rectangle(out,(0,190),(W,350),C('f4ead2'),-1)
        txt(out,'지도 위의 하루 여행',86,540,270,C('3a2e22'),a=s_(.2,.9,t))
        return out
    au=Audio(DUR,16); music(au,DUR,[67,71,74,71,69,72,76,72],.42)
    for t in (1.0,3.9,6.7,9.5): au.pluck(t,86,.25,2)
    run('16_map',DUR,frame,au)
# ---------- paper collage ----------
def collage():
    DUR=12.0
    rng=np.random.default_rng(6)
    base=paper((188,208,218),41,26)
    for i in range(14):
        x,y=int(rng.integers(0,1000)),int(rng.integers(0,1850))
        cv2.rectangle(base,(x,y),(x+int(rng.integers(120,320)),y+int(rng.integers(3,7))),C('b5a68c'),-1)
    def torn(pts,seed,amp=7):
        r=np.random.default_rng(seed); out=[]
        for a,b in zip(pts,pts[1:]+pts[:1]):
            a=np.array(a,float); b=np.array(b,float); n=max(2,int(np.linalg.norm(b-a)/14))
            for i in range(n): out.append(a+(b-a)*i/n+r.normal(0,amp,2))
        return np.array(out)
    def piece(pts,col,seed,lines=False):
        p=torn(pts,seed); x0,y0=p.min(0)-30; x1,y1=p.max(0)+30
        w,h=int(x1-x0),int(y1-y0); o=np.array((x0,y0))
        m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[I(p-o)],255,A,4)
        rim=cv2.dilate(m,np.ones((11,11),np.uint8))
        tex=(noise(h,w,3,seed,2)-.5)*40+(noise(h,w,60,seed+1,3)-.5)*30
        c=np.full((h,w,3),(235,242,246),np.float32)
        c[m>0]=np.array(C(col),np.float32); c+=tex[...,None]
        if lines:
            for yy_ in range(30,h,22):
                xe=int(w*(.55+.4*((yy_*7+seed)%10)/10))
                seg=np.zeros((h,w),np.uint8); cv2.line(seg,(36,yy_),(xe,yy_),255,7); c[(seg>0)&(m>0)]=(90,90,100)
        ht=np.zeros((h,w),np.uint8)
        for yy_ in range(0,h,12):
            for xx_ in range((yy_//12%2)*6,w,12): cv2.circle(ht,(xx_,yy_),2,255,-1)
        c[(ht>0)&(m>0)]*=.86
        return (np.clip(c,0,255),rim.astype(np.float32)/255,(x0+w/2,y0+h/2))
    def star(cx,cy,R,n=11):
        return [(cx+math.cos(i*math.pi/n)*(R if i%2==0 else R*.74),cy+math.sin(i*math.pi/n)*(R if i%2==0 else R*.74)) for i in range(n*2)]
    def reg(cx,cy,r,n=26): return [(cx+r*math.cos(i/n*6.283),cy+r*math.sin(i/n*6.283)) for i in range(n)]
    items=[(piece([(70,480),(1010,440),(1030,1330),(60,1360)],'2f6f8f',1),.3,(-900,0),-4),
      (piece(star(770,640,210),'e8b23a',2),1.2,(0,-800),20),
      (piece(reg(770,640,125),'d9533f',3),1.7,(500,0),0),
      (piece([(60,1360),(60,1050),(330,760),(520,1010),(700,880),(1030,1180),(1030,1340)],'39493a',4),2.3,(0,900),0),
      (piece([(330,760),(415,873),(360,865),(330,905),(290,852),(245,850)],'f1ece0',5),2.9,(0,-500),8),
      (piece([(60,1360),(250,1180),(520,1270),(800,1120),(1030,1250),(1030,1400),(60,1420)],'b5563b',6),3.5,(900,0),0),
      (piece([(90,1400),(560,1380),(575,1640),(80,1665)],'e9e2cf',7,True),4.4,(-800,200),-12),
      (piece([(600,1430),(990,1405),(1005,1630),(620,1655)],'d8c7a0',8,True),5.0,(800,200),10),
      (piece([(130,200),(940,185),(955,385),(120,400)],'f1ece0',9),5.8,(0,-600),6)]
    def frame(t):
        q=math.floor(t*12)/12
        img=base.astype(np.float32)
        for i,((c,m,(cx,cy)),t0,off,ang) in enumerate(items):
            u=(q-t0)/.5
            if u<0: continue
            k=1-back(u)
            jit=math.sin(i*7+math.floor(q*6)*2.3)*.5
            M=cv2.getRotationMatrix2D((c.shape[1]/2,c.shape[0]/2),ang*k+jit,1+.08*max(0,1-u))
            M[0,2]+=cx-c.shape[1]/2+off[0]*k; M[1,2]+=cy-c.shape[0]/2+off[1]*k
            mm=cv2.warpAffine(m,M,(W,H)); cc=cv2.warpAffine(c,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
            sh=cv2.warpAffine(mm,np.float32([[1,0,14],[0,1,18]]),(W,H))
            sh=cv2.resize(cv2.GaussianBlur(cv2.resize(sh,(W//4,H//4)),(0,0),3),(W,H))
            img*=(1-.38*sh)[...,None]
            img=img*(1-mm[...,None])+cc*mm[...,None]
        out=np.clip(img,0,255).astype(np.uint8)
        if q>6.4: txt(out,'산을 오려 붙인 날',100,537,292,C('2c2a26'),F+'NanumMyeongjo-Regular.ttf',s_(6.4,6.8,q))
        if q>7.6:
            k=back((q-7.6)/.4); circ(out,890,1300,95*k,C('c2301f'),-1); circ(out,890,1300,80*k,C('f6efe0'),4); txt(out,'1일차',56,890,1300,C('f6efe0'),a=s_(7.6,8,q))
        return out
    au=Audio(DUR,17); music(au,DUR,[62,65,69,65,60,64,67,64],.5,g=.1)
    for _,t0,_,_ in items: au.noise(t0,.35,.14,1200,7000,env=lambda x:np.exp(-x*9)*(1+np.sin(x*170)))
    run('17_collage',DUR,frame,au)
# ---------- maths animation: Fourier epicycles draw a heart ----------
def maths():
    DUR=13.0
    s=np.linspace(0,2*np.pi,256,endpoint=False)
    z=(16*np.sin(s)**3 + 1j*-(13*np.cos(s)-5*np.cos(2*s)-2*np.cos(3*s)-np.cos(4*s)))*24
    F_=np.fft.fft(z)/256; freq=np.fft.fftfreq(256,1/256)
    order=sorted(range(256),key=lambda i:-abs(F_[i]))
    def path(n,p): return sum(F_[i]*np.exp(1j*freq[i]*p) for i in order[:n])
    O=complex(540,900)
    full={n:np.array([(O+path(n,p)) for p in np.linspace(0,2*np.pi,400)]) for n in (1,2,3,5,9,25)}
    def pt(c): return (c.real,c.imag)
    def frame(t):
        img=np.zeros((H,W,3),np.uint8); img[:]=C('10141c')
        for x in range(60,W,120): line(img,[(x,480),(x,1380)],C('1c2433'),2)
        for y in range(540,1400,120): line(img,[(30,y),(1050,y)],C('1c2433'),2)
        stages=[(0,1),(2.0,2),(3.6,3),(5.2,5),(6.8,9),(8.4,25)]
        n=1
        for t0,k in stages:
            if t>=t0: n=k; st=t0
        line(img,[pt(c) for c in full[25]],C('3a4358'),3,True)
        dur=1.6 if n<25 else 3.6
        p=min(1,(t-st)/dur)*2*np.pi
        trail=[pt(O+path(n,a)) for a in np.linspace(0,p,max(2,int(p*64)))]
        line(img,trail,C('ff6b8a') if n==25 else C('5ad1e6'),9)
        c=O
        for i in order[:n]:
            nxt=c+F_[i]*np.exp(1j*freq[i]*p)
            r=abs(F_[i])
            if freq[i]!=0 and r>2:
                circ(img,c.real,c.imag,r,C('52607c'),2); line(img,[pt(c),pt(nxt)],C('f4d35e'),4)
            c=nxt
        circ(img,c.real,c.imag,13,C('ffffff'))
        txt(img,'원만으로 하트 그리기',88,540,280,C('ffffff'),a=s_(0,.6,t))
        txt(img,f'원 {n}개',110,540,1430,C('f4d35e'))
        return img
    au=Audio(DUR,18); au.pad(0,DUR,[50,57,64,66],.05)
    for i,t0 in enumerate([0,2,3.6,5.2,6.8,8.4]): au.pluck(t0+.05,[62,66,69,74,78,81][i],.25,2.5)
    for i,n in enumerate([74,78,81,86,90]): au.pluck(12+i*.1,n,.14,2)
    run('18_maths',DUR,frame,au)
# ---------- black & white minimal ----------
def minimal():
    DUR=13.0
    def frame(t):
        img=np.zeros((H,W,3),np.uint8); img[:]=(242,244,245)
        ink=(22,22,22)
        ground=1240
        line(img,[(90,ground),(990,ground)],ink,6)
        # a dot climbs steps, one per day
        for i in range(8):
            u=back((t-1.2-i*.85)/.35)
            if t>1.2+i*.85:
                h=(i+1)*62*u; cv2.rectangle(img,(110+i*108,int(ground-h)),(110+i*108+108,ground),ink,6)
        k=max(0,min(8,(t-1.5)/.85)); i=int(min(7,k)); f=k-int(k) if k<8 else 1
        x0,y0=(110+(i-1)*108+54,ground-i*62) if i>0 else (60,ground)
        x1,y1=110+i*108+54,ground-(i+1)*62
        if t<1.5: x,y=60,ground
        else:
            e=min(1,f/.55); x=x0+(x1-x0)*e; y=y0+(y1-y0)*e-math.sin(math.pi*e)*120
        sq=1-.25*max(0,math.sin(math.pi*min(1,max(0,(f-.55)/.2)))) if t>1.5 else 1
        cv2.ellipse(img,(int(x),int(y-34*sq)),(int(34/sq),int(34*sq)),0,0,360,ink,-1,A)
        if t>8.6:
            k=s_(8.6,9.4,t); line(img,[(974,ground-496),(974,ground-496-190*k)],ink,6)
            if k>=1: poly(img,[(974,554),(974,644),(880,599)],ink)
        for t0,t1,s in [(.2,3.2,'한 번에 오르는 사람은 없다'),(3.4,6.2,'하루에 한 칸'),(6.4,8.8,'어제보다 한 칸'),(9.2,99,'그게 전부다')]:
            if t0<=t<t1: txt(img,s,76,540,420,ink,F+'NanumMyeongjo-Regular.ttf',s_(t0,t0+.5,t)*(1-s_(t1-.3,t1,t)))
        return img
    au=Audio(DUR,19); au.pad(0,DUR,[45,52,57],.03)
    for i in range(8): au.pluck(1.5+i*.85+.45,[57,60,62,64,67,69,72,76][i],.28,1.8)
    au.pluck(9.3,81,.3,3.5); au.pluck(9.3,69,.22,3.5)
    run('19_minimal',DUR,frame,au)
# ---------- synthwave / VHS ----------
def synthwave():
    DUR=12.0
    rng=np.random.default_rng(3)
    stars=rng.random((140,3))
    def frame(t):
        img=np.zeros((H,W,3),np.uint8)
        g=np.linspace(0,1,1100)[:,None]
        img[:1100]=(np.array(C('0d0628'))*(1-g)+np.array(C('5a1060'))*g)[:,None,:].astype(np.uint8)
        for x,y,p in stars: circ(img,x*W,y*700,1+p*1.8,[int(120+120*abs(math.sin(t*2+p*20)))]*3)
        # striped sun
        sun=np.zeros((H,W),np.uint8); cv2.circle(sun,(540,830),290,255,-1,A)
        for k in range(8):
            y=int(860+k*36+(t*22)%36); cv2.rectangle(sun,(0,y),(W,y+4+k*2),0,-1)
        sun[1100:]=0
        u=np.clip((np.arange(H)-540)/580,0,1)[:,None,None]
        grad=(np.array(C('ffe45e'))*(1-u)+np.array(C('ff2a80'))*u).astype(np.uint8)
        m=sun>0; img[m]=np.broadcast_to(grad,(H,W,3))[m]
        # mountains
        for side in (-1,1):
            pts=[(540+side*x,y) for x,y in [(150,1100),(260,960),(330,1010),(430,860),(540,970),(560,1100)]]
            poly(img,pts,C('14062e')); line(img,pts[:-1],C('28e0ff'),4)
        img[1100:]=C('10042a')
        for k in range(1,22):
            z=(k-(t*2.2)%1); y=1100+820/max(.3,z)*.95
            if y<H: line(img,[(0,y),(W,y)],C('ff3ea5'),max(2,int(7-z*.5)))
        for k in range(-14,15): line(img,[(540+k*22,1100),(540+k*300,H)],C('ff3ea5'),4)
        line(img,[(0,1100),(W,1100)],C('ff9ad0'),5)
        txt(img,'RETRO DRIVE',140,540,330,C('28e0ff'),F+'Gaegu-Bold.ttf',s_(1,2,t))
        txt(img,'2027년, 밤의 도로',72,540,460,C('ffd7ef'),a=s_(2.2,3,t))
        # glow + VHS
        sm=cv2.resize(img,(W//4,H//4),interpolation=cv2.INTER_AREA)
        img=cv2.add(img,cv2.resize((cv2.GaussianBlur(sm,(0,0),6)*.55).astype(np.uint8),(W,H)))
        b,gr,r=cv2.split(img); r=np.roll(r,5,1); b=np.roll(b,-5,1); img=cv2.merge([b,gr,r])
        img[::4]=(img[::4]*.6).astype(np.uint8)
        gy=int((t*520)%2300)-200
        if 0<gy<H-60:
            img[gy:gy+40]=np.roll(img[gy:gy+40],int(18*math.sin(t*40)),1)
        poly(img,[(70,178),(70,222),(106,200)],C('ffffff')); txt(img,'PLAY',50,185,200,C('ffffff'),F+'Gaegu-Bold.ttf')
        return img
    au=Audio(DUR,20)
    bass=[33,33,29,31]
    t=0;i=0
    while t<DUR-.3:
        au.pluck(t,bass[(i//8)%4]+(12 if i%2 else 0),.28,.45); 
        if i%2==0: au.pluck(t,[69,72,76,81][(i//2)%4],.09,.8,pan=.4*math.sin(i))
        if i%4==2: au.noise(t,.18,.16,900,5000,env=lambda x:np.exp(-x*22))
        au.noise(t,.04,.05,6000,12000,env=lambda x:np.exp(-x*90))
        t+=.25;i+=1
    au.pad(0,DUR,[45,52,57,60],.045)
    run('20_synthwave',DUR,frame,au)
# ---------- ukiyo-e flavoured original: sea and a far mountain ----------
def ukiyoe():
    DUR=12.0
    pap=paper((190,219,232),51,13)
    def scallop(img,cx,cy,r,col,rings=4):
        for k in range(rings):
            rr=r*(1-k/rings)
            cv2.ellipse(img,(int(cx),int(cy)),(int(rr),int(rr)),0,180,360,C(col) if k%2==0 else C('e8ead8'),-1,A)
            cv2.ellipse(img,(int(cx),int(cy)),(int(rr),int(rr)),0,180,360,C('17233f'),3,A)
    bg=pap.copy()
    for y in range(0,820):
        u=max(0,1-y/520); bg[y]=(bg[y]*(1-u*.85)+np.array(C('1f3a68'))*u*.85).astype(np.uint8)
    circ(bg,760,640,120,C('d4553f'))
    poly(bg,[(90,1040),(330,720),(385,700),(440,718),(700,1040)],C('33517a'))
    poly(bg,[(261,812),(330,720),(385,700),(440,718),(522,818),(480,800),(455,850),(420,795),(385,845),(345,792),(315,832),(300,800)],C('f4f1e6'))
    line(bg,[(90,1040),(330,720),(385,700),(440,718),(700,1040)],C('17233f'),5)
    def cloud(img,x,y,w):
        for dy,dx,ww in [(0,0,w),(34,60,w*.7),(-30,110,w*.5)]:
            cv2.line(img,(int(x+dx),int(y+dy)),(int(x+dx+ww),int(y+dy)),C('f1e6d2'),38,A)
    rows=[(1070,62,'6f93a8',14,9),(1150,78,'3f7090',20,12),(1250,96,'2c5a84',28,14),(1375,118,'1f4672',36,18),(1530,145,'193a63',42,22),(1720,175,'122d52',40,26)]
    def frame(t):
        img=bg.copy()
        cloud(img,40+t*14,560,260); cloud(img,640-t*10,880,220); cloud(img,-120+t*20,940,200)
        for i,(y,r,col,amp,_) in enumerate(rows):
            off=math.sin(t*1.1+i)*40+(t*(10+i*6)*(1 if i%2 else -1))
            def wave(x): return y+math.sin((x+off)/150+i*2)*amp+math.sin(t*1.7+i)*8
            xs=list(range(-40,W+60,24))
            poly(img,[(x,wave(x)) for x in xs]+[(W+60,H),(-40,H)],C(col))
            step=r*1.55
            for k in range(-2,int(W/step)+3):
                x=k*step+(off%step)
                scallop(img,x,wave(x)+r*.55,r,col)
            if i==3:
                bx=-200+t*105; by=wave(bx)-10; tilt=(wave(bx+80)-wave(bx-80))/160
                M=lambda dx,dy:(bx+dx-dy*tilt,by+dy+dx*tilt)
                hull=[M(-160,-30),M(-100,40),M(110,40),M(190,-55),M(100,-12),M(-100,-10)]
                poly(img,hull,C('8a4a2c')); line(img,hull,C('17233f'),5,True)
                line(img,[M(0,-10),M(0,-210)],C('17233f'),8)
                sail=[M(6,-205),M(110,-175),M(125,-105),M(100,-45),M(6,-40)]
                poly(img,sail,C('efe3c4')); line(img,sail,C('17233f'),5,True)
                for q in range(1,4): line(img,[M(6,-205+q*42),M(118,-180+q*42)],C('a89770'),4)
        a=s_(6.5,7.5,t)
        if a>0:
            cv2.rectangle(img,(90,230),(200,640),C('f1e6d2'),-1); cv2.rectangle(img,(90,230),(200,640),C('17233f'),5)
            txt(img,'먼\n산\n과\n\n물\n결',62,145,435,C('17233f'),F+'NanumMyeongjo-Regular.ttf',a)
            cv2.rectangle(img,(108,660),(182,734),C('b8382a'),-1)
        return img
    au=Audio(DUR,21); au.pad(0,DUR,[45,52,57],.035)
    for i,n in enumerate([69,71,76,69,71,76,77,76,71,69,65,64]): au.pluck(.5+i*.9,n,.23,1.6,pan=math.sin(i)*.3)
    au.noise(0,DUR,.14,200,1800,env=lambda x:(.2+.8*np.sin(x*1.1)**4)*np.minimum(1,x))
    run('21_ukiyoe',DUR,frame,au)
# ---------- 60s psychedelic poster ----------
def psychedelic():
    DUR=11.0
    hw,hh=540,960
    yy,xx=np.mgrid[0:hh,0:hw].astype(np.float32)
    pal=np.array([C(c) for c in ['ff4f79','ff8c1a','ffd21f','19b3a6','6a35c9','ff4f79']],np.float32)
    lut=np.stack([np.interp(np.linspace(0,5,256),np.arange(6),pal[:,k]) for k in range(3)],1)
    lut=lut[(np.arange(256)//26*26)].astype(np.uint8)
    base=text_layer('꿈결',F+'Gaegu-Bold.ttf',390,(0,0,0),540,840)
    mask=np.zeros((H,W),np.uint8); m,x,y,_=base; mask[y:y+m.shape[0],x:x+m.shape[1]]=m
    gy,gx=np.mgrid[0:H,0:W].astype(np.float32)
    def frame(t):
        x=xx-270+np.sin(yy/70+t*1.7)*30; y=yy-430+np.sin(xx/55-t*1.3)*30
        d=np.hypot(x,y*.8); a=np.arctan2(y,x)
        v=(d/190+np.sin(a*6+d/60-t*2)*.22-t*.35)%1
        img=cv2.resize(lut[(v*255).astype(np.uint8)],(W,H),interpolation=cv2.INTER_LINEAR)
        wm=cv2.remap(mask,gx+(np.sin(gy/48+t*3)*26).astype(np.float32),gy+(np.sin(gx/70+t*2.2)*30).astype(np.float32),cv2.INTER_LINEAR)
        for off,col,r in [(22,C('2a0f4a'),31),(0,C('fff2d0'),0)]:
            k=cv2.dilate(wm,np.ones((r,r),np.uint8)) if r else wm
            if off: k=np.roll(np.roll(k,off,0),off,1)
            al=(k.astype(np.float32)/255*s_(1.2,2.4,t))[...,None]
            img=(img*(1-al)+np.array(col,np.float32)*al).astype(np.uint8)
        cv2.rectangle(img,(120,1330),(960,1490),C('2a0f4a'),-1)
        txt(img,'한밤의 음악회',104,540,1410,C('fff2d0'),a=s_(3,4,t))
        return img
    au=Audio(DUR,22); au.pad(0,DUR,[50,57,62,65],.06)
    for i in range(36): au.pluck(.2+i*.29,[62,69,72,74,77,74,72,69][i%8],.14,1.2,pan=math.sin(i*.7))
    for i in range(18): au.noise(.2+i*.58,.1,.07,200,900,env=lambda x:np.exp(-x*30))
    run('22_psychedelic',DUR,frame,au)
# ---------- rubber hose, original tea-kettle character ----------
def rubber():
    DUR=11.0
    pap=paper((200,220,228),61,12)
    ink=(26,26,28); wht=(226,240,244)
    def hose(img,a,b,bend,w=20):
        a=np.array(a,float); b=np.array(b,float); mid=(a+b)/2+np.array(bend)
        p=[(1-u)**2*a+2*u*(1-u)*mid+u*u*b for u in np.linspace(0,1,24)]; line(img,p,ink,w)
    def glove(img,x,y):
        for dx,dy,r in [(-20,-16,19),(4,-26,19),(26,-12,19),(0,4,34)]: circ(img,x+dx,y+dy,r+7,ink)
        for dx,dy,r in [(-20,-16,19),(4,-26,19),(26,-12,19),(0,4,34)]: circ(img,x+dx,y+dy,r,wht)
    def note(img,x,y,s):
        circ(img,x,y,18*s,ink); line(img,[(x+16*s,y),(x+16*s,y-70*s),(x+44*s,y-56*s)],ink,max(2,int(9*s)))
    def frame(t):
        beat=t*2.0; ph=beat%1; b=abs(math.sin(math.pi*beat)); side=1 if int(beat)%2 else -1
        img=pap.copy()
        for k in range(16):
            a=k/16*6.283+t*.15
            poly(img,[(540,960),(540+math.cos(a)*1500,960+math.sin(a)*1500),(540+math.cos(a+.19)*1500,960+math.sin(a+.19)*1500)],(178,200,210))
        cv2.ellipse(img,(540,1420),(360,60),0,0,360,(120,138,148),-1,A)
        sq=1+(.5-b)*.16; cx=540+math.sin(math.pi*beat)*55; cy=1010-b*90
        rx,ry=230/sq,215*sq
        for s in (-1,1):
            hip=(cx+s*90,cy+ry*.8); foot=(540+s*150,1390-(b*110 if s==side else 0))
            hose(img,hip,foot,(s*90*(1-b),-20),26)
            cv2.ellipse(img,(int(foot[0]+s*34),int(foot[1]+8)),(80,42),s*6,0,360,ink,-1,A)
            circ(img,foot[0]+s*60,foot[1]-8,11,wht)
        hose(img,(cx+rx*.85,cy-30),(cx+rx+150,cy-170),(60,40),52)
        cv2.ellipse(img,(int(cx),int(cy)),(int(rx),int(ry)),0,0,360,ink,-1,A)
        cv2.ellipse(img,(int(cx-rx*.45),int(cy-ry*.5)),(int(rx*.17),int(ry*.08)),-35,0,360,wht,-1,A)
        lid=cy-ry-8-(30*max(0,math.sin(beat*math.pi*2)))
        cv2.ellipse(img,(int(cx),int(lid)),(120,44),math.sin(beat*6.283)*7,180,360,ink,-1,A); circ(img,cx,lid-50,30,ink)
        cv2.ellipse(img,(int(cx),int(cy+10)),(int(rx*.76),int(ry*.66)),0,0,360,wht,-1,A)
        blink=1 if (t%3.1)>.14 else .1
        for s in (-1,1):
            ex,ey=cx+s*62,cy-35
            cv2.ellipse(img,(int(ex),int(ey)),(33,int(62*blink)),0,0,360,ink,-1,A)
            if blink==1:
                poly(img,[(ex+4,ey+4),(ex+38,ey-20),(ex+38,ey+20)],wht)
                circ(img,ex-8,ey-28,9,wht)
        circ(img,cx,cy+28,17,ink)
        op=.35+.65*b
        cv2.ellipse(img,(int(cx),int(cy+55)),(96,int(78*op)),0,0,180,ink,-1,A)
        cv2.ellipse(img,(int(cx),int(cy+55+78*op*.62)),(46,int(22*op)),0,0,360,(140,140,150),-1,A)
        line(img,[(cx-110,cy+50),(cx+110,cy+50)],ink,9)
        for s in (-1,1):
            hand=(cx+s*(rx+110),cy+30-(side*s)*140*b)
            hose(img,(cx+s*rx*.9,cy+40),hand,(s*30,90),22); glove(img,*hand)
        for i in range(5):
            u=(t*.45+i/5)%1
            note(img,cx+rx+150+math.sin(u*8+i)*30,cy-200-u*260,.6+u*.6) if i%2 else circ(img,cx+rx+150+u*60,cy-200-u*260,14+u*40,(236,246,250),-1)
        txt(img,'주전자의 아침 체조',96,540,330,ink,a=s_(.2,1,t))
        # film grain, flicker, scratches
        r=np.random.default_rng(int(t*24))
        for i in range(30): circ(img,r.integers(W),r.integers(H),r.integers(1,4),(60,60,66))
        sx=int(r.integers(W)); 
        if r.random()<.5: line(img,[(sx,0),(sx+6,H)],(130,140,148),1)
        d=vig*(.95+.05*r.random())
        return np.clip(img*d,0,255).astype(np.uint8)
    yy,xx=np.mgrid[0:H,0:W]
    vig=(1-.55*np.clip(np.hypot((xx-540)/760,(yy-960)/1200)-.45,0,1))[...,None].astype(np.float32)
    au=Audio(DUR,23)
    mel=[72,76,79,76,81,79,76,72,74,77,81,77,79,76,72,67]
    for i in range(int((DUR-.8)/.25)):
        t=i*.25; au.pluck(t,mel[i%16],.16,.6,pan=.2)
        if i%2==0: au.pluck(t,[36,43,41,43][(i//4)%4],.28,.5)
        if i%4==2: au.noise(t,.1,.14,1500,6000,env=lambda x:np.exp(-x*40))
    au.noise(0,DUR,.02,3000,9000)
    run('23_rubberhose',DUR,frame,au)
if __name__=='__main__':
    name=sys.argv.pop(1); globals()[name]()
