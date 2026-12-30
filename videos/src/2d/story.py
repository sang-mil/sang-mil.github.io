#!/usr/bin/env python3
"""50 Vox식 종이 다큐 · 51 한 장면 여러 화풍.  python3 story.py <이름> [--stills 3,6]"""
from kit import *
from craft import knit_maps
# ---------- vox ----------
def vox():
    DUR=20.0; r=np.random.default_rng(50); BW,BH=2700,3300
    # 큰 책상판
    bd=np.zeros((BH,BW,3),np.float32); bd[:]=C('c9a06a'); n=cv2.resize(noise(BH//2,BW//2,4,1,3),(BW,BH)); n2=cv2.resize(noise(BH//4,BW//4,90,2,3),(BW,BH)); bd=np.clip(bd+((n-.5)*70+(n2-.5)*44)[...,None],0,255).astype(np.uint8)
    def halft(c,h,w,dark=.62,sp=9):
        yy,xx=np.mgrid[:h,:w]; a=(xx+yy)/sp*math.pi; b_=(xx-yy)/sp*math.pi; q=(np.cos(a)*np.cos(b_)+1)/2; return q
    class Sp:
        def __init__(s,w,h,draw,x,y,t0,rot=0,torn=9,sc=1,kind='pop',bg='f6f1e4'):
            pad=26; s.w,s.h=w+2*pad,h+2*pad; im=np.zeros((s.h,s.w,3),np.uint8); im[:]=C(bg); m=np.zeros((s.h,s.w),np.uint8); draw(im,m,pad)
            if torn: m=cv2.dilate(m,np.ones((3,3),np.uint8),iterations=torn); ns=cv2.resize(noise(s.h//2+1,s.w//2+1,9,int(r.integers(999)),3),(s.w,s.h)); d=cv2.distanceTransform(m,cv2.DIST_L2,3); m=((d+(ns-.5)*torn*1.6)>torn*.55).astype(np.uint8)*255; m=cv2.GaussianBlur(m,(0,0),1)
            g=noise(s.h,s.w,3,int(r.integers(999)),2); im=np.clip(im*(1+(g[...,None]-.5)*.22),0,255).astype(np.uint8)
            sh=np.zeros_like(m); sh[10:,8:]=m[:-10,:-8]; sh=cv2.GaussianBlur(sh,(0,0),7); s.im,s.m,s.sm=im,m,sh; s.x,s.y,s.t0,s.rot,s.sc,s.kind=x,y,t0,rot,sc,kind; s.mv=None
        def put(s,img,cam,t):
            u=t-s.t0
            if u<0: return
            k=back(u/.42) if s.kind=='pop' else 1; x,y=s.x,s.y; 
            if s.mv: dx,dy=s.mv(t); x+=dx; y+=dy
            if s.kind=='drop': e=1-s_(0,.35,u); y-=e*900
            cx,cy,z,a=cam; ang=math.radians(s.rot+(1-min(1,k))*18)+a; q=s.sc*k*z; ca,sa=math.cos(ang)*q,math.sin(ang)*q
            X,Y=x-cx,y-cy; sx=540+(X*math.cos(a)-Y*math.sin(a))*z; sy=960+(X*math.sin(a)+Y*math.cos(a))*z; R_=abs(q)*math.hypot(s.w,s.h)/2+4
            x0,y0,x1,y1=int(max(0,sx-R_)),int(max(0,sy-R_)),int(min(W,sx+R_)),int(min(H,sy+R_))
            if x1<=x0 or y1<=y0: return
            M=np.array([[ca,-sa,sx-x0-ca*s.w/2+sa*s.h/2],[sa,ca,sy-y0-sa*s.w/2-ca*s.h/2]]); sz=(x1-x0,y1-y0); fl=cv2.INTER_AREA if q<.7 else cv2.INTER_LINEAR
            R=img[y0:y1,x0:x1].astype(np.float32); sh=cv2.warpAffine(s.sm,M,sz)[...,None]/255.*.42; m=cv2.warpAffine(s.m,M,sz)[...,None]/255.; P=cv2.warpAffine(s.im,M,sz,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            img[y0:y1,x0:x1]=(R*(1-sh)*(1-m)+P*m).astype(np.uint8)
    def bus(c,num,full):
        def d(im,m,p):
            w,h=520,250; B=np.array([(20,30),(50,10),(470,10),(500,34),(506,215),(14,215)],float)+p; poly(m,B,255); circ(m,120+p,212+p,36,255); circ(m,400+p,212+p,36,255); poly(im,B,C(c)); q=halft(c,*im.shape[:2]); yy=np.linspace(0,1,im.shape[0])[:,None]; im[(q<yy*.62-.06)&(m>0)]=[int(v*.72) for v in C(c)]
            cv2.rectangle(im,(34+p,40+p),(486+p,118+p),C('26303c'),-1)
            for i in range(6):
                x=44+i*74+p; cv2.rectangle(im,(x,46+p),(x+62,112+p),C('cfdde0'),-1)
                for j in range(full if i<5 else 1):
                    if (i*3+j*2)%5<full: circ(im,x+16+j*22,82+p,12,C('5a4a48')); cv2.rectangle(im,(x+4+j*22,94+p),(x+28+j*22,112+p),C(['7a5a50','4f6470','8a6a4a'][(i+j)%3]),-1)
            cv2.rectangle(im,(14+p,140+p),(506+p,150+p),C('f6f1e4'),-1); cv2.rectangle(im,(388+p,44+p),(458+p,206+p),C('39424c'),2)
            for x in(120,400): circ(im,x+p,212+p,36,C('20242a')); circ(im,x+p,212+p,16,C('aeb4b8'))
            put_text(im,text_layer(num,BHS,60,C('f6f1e4'),215+p,183+p))
        return 520,250,d
    def person(i):
        def d(im,m,p):
            c=['c2553f','3f6d7d','d9a441','5b7a52','7a5a86','3a3f4a'][i%6]; b=np.array([(18,96),(40,78),(80,78),(102,96),(98,205),(84,205),(82,300),(64,300),(60,215),(56,300),(38,300),(36,205),(22,205)],float)+p; poly(m,b,255); circ(m,60+p,42+p,30,255); im[:]=C('b9b4aa'); poly(im,b,C(c)); poly(im,np.array([(36,200),(84,200),(82,300),(64,300),(60,215),(56,300),(38,300)],float)+p,C('3b3f49')); circ(im,60+p,42+p,30,C('d9b492')); ell(im,60+p,32+p,31,24,0,C(['2c2523','4a3428','6b6660'][i%3]),-1,180,360); q=halft(c,*im.shape[:2],sp=7); xx=np.linspace(0,1,im.shape[1])[None]; k=(q<xx*.6-.1)&(m>0); im[k]=(im[k]*.68).astype(np.uint8)
            cv2.rectangle(im,(74+p,120+p),(88+p,144+p),C('f6f1e4'),-1)
        return 120,305,d
    def label(s,size,bg,fg,font=BHS,padx=44,pady=30):
        L=text_layer(s,font,size,C(fg),0,0,14); h,w=L[0].shape; 
        def d(im,m,p): cv2.rectangle(m,(p,p),(p+w+2*padx,p+h+2*pady),255,-1); cv2.rectangle(im,(0,0),(im.shape[1],im.shape[0]),C(bg),-1); put_text(im,(L[0],p+padx,p+pady,C(fg)))
        return w+2*padx,h+2*pady,d
    def mapp(w,h,seed):
        def d(im,m,p):
            cv2.rectangle(m,(p,p),(p+w,p+h),255,-1); im[:]=C('e9e2cc'); q=np.random.default_rng(seed)
            poly(im,spline([(-20,h*.62),(w*.3,h*.55),(w*.6,h*.7),(w+80,h*.6),(w+80,h*.74),(w*.6,h*.85),(w*.3,h*.7),(-20,h*.76)],12,True),C('a9cbd2'))
            for i in range(14): x=q.uniform(0,w); line(im,[(x,-10),(x+q.uniform(-120,120),h+60)],C('ffffff'),int(q.choice([6,10,16])))
            for i in range(16): y=q.uniform(0,h); line(im,[(-10,y),(w+60,y+q.uniform(-110,110))],C('ffffff'),int(q.choice([6,10,16])))
            for i in range(5): x,y=q.uniform(60,w-60),q.uniform(60,h-60); ell(im,x,y,q.uniform(40,90),q.uniform(30,60),q.uniform(0,90),C('bcd3a2'))
            for x in range(p+w//3,w,w//3): im[:,x:x+3]=(im[:,x:x+3]*.86).astype(np.uint8)
        return w,h,d
    def stop():
        def d(im,m,p):
            for t_ in(m,im):
                c=(lambda s:255) if t_ is m else C
                cv2.rectangle(t_,(66+p,110+p),(80+p,420+p),c('4a525c'),-1); circ(t_,73+p,70+p,68,c('2f6fb0')); cv2.rectangle(t_,(30+p,405+p),(116+p,425+p),c('4a525c'),-1)
            cv2.rectangle(im,(38+p,48+p),(108+p,88+p),C('f6f1e4'),-1); cv2.rectangle(im,(46+p,54+p),(100+p,70+p),C('2f6fb0'),-1); circ(im,54+p,90+p,8,C('f6f1e4')); circ(im,92+p,90+p,8,C('f6f1e4'))
        return 146,430,d
    def road(w):
        def d(im,m,p):
            cv2.rectangle(m,(p,p),(p+w,p+110),255,-1); im[:]=C('4b4f57')
            for x in range(p+10,w,110): cv2.rectangle(im,(x,p+50),(x+60,p+60),C('f0e6c8'),-1)
        return w,110,d
    def clock():
        def d(im,m,p): circ(m,130+p,130+p,130,255); im[:]=C('f6f1e4'); circ(im,130+p,130+p,122,C('26303c'),10); [line(im,[(130+p+96*math.cos(a),130+p+96*math.sin(a)),(130+p+110*math.cos(a),130+p+110*math.sin(a))],C('26303c'),7) for a in np.arange(12)*math.pi/6]
        return 260,260,d
    sp=[]
    A_=lambda sz,*a,**k:(sp.append(Sp(*sz,*a,**k)),sp[-1])[1]
    # A. 제목 (중심 720,820)
    A_(mapp(1000,1300,3),720,820,.0,-3,kind='x'); A_(road(1000),720,1130,.2,-3)
    for i,(c,nn) in enumerate((('c2553f','7'),('2f6fb0','7'),('3f8a5a','7'))): q=A_(bus(c,nn,2),720,990-i*0,.7+i*.35,-3,sc=.62); q.mv=(lambda i:lambda t:((-330+i*330)*1.0+ (1-s_(.7+i*.35,1.9+i*.35,t))*-900,(-330+i*330)*-.052))(i)
    A_(label('안 오던 버스는 왜',76,'f0c23c','20242a'),650,440,.5,-5); A_(label('한꺼번에 올까',122,'20242a','f6f1e4'),740,610,1.0,2)
    # B. 앞차 지연 (중심 1950,760)
    A_(mapp(1050,1150,8),1960,760,3.6,2,kind='x'); A_(road(1100),1960,1080,3.7,2); q=A_(bus('c2553f','7',2),1990,930,4.2,2); q.mv=lambda t:((1-s_(4.2,5.2,t))*-900,(1-s_(4.2,5.2,t))*-30)
    A_(stop(),2380,860,4.0,2,sc=.95); A_(label('1. 앞차가 조금 늦는다',74,'f0c23c','20242a'),1900,400,4.3,-2); ck=A_(clock(),1640,640,4.7,-6)
    # C. 기다리는 사람 (중심 1960,2050)
    A_(mapp(1080,1200,12),1960,2060,7.6,-2,kind='x'); A_(road(1100),1960,2400,7.7,-2); A_(stop(),1540,2200,7.8,-2,sc=.95)
    for i in range(11): A_(person(i),1680+(i%6)*104+(i//6)*48,2110+(i//6)*120-(i%6)*3,8.2+i*.2,float(r.uniform(-5,5)))
    A_(label('2. 그새 손님이 쌓인다',74,'f0c23c','20242a'),1960,1650,8.0,2); A_(label('타는 데 더 오래 걸림',56,'f6f1e4','c2553f'),2030,1800,10.0,-3)
    # D. 증거판 (중심 720,2330)
    A_(mapp(1080,1300,21),720,2330,12.0,1.5,kind='x'); A_(label('3. 뒤차는 태울 사람이 없다',64,'f0c23c','20242a'),720,1830,12.2,-1.5)
    A_(road(1060),720,2370,12.1,1); 
    q=A_(bus('c2553f','7',3),950,2225,12.4,1,sc=.78); q2=A_(bus('2f6fb0','7',0),390,2215,12.7,1,sc=.78); q2.mv=lambda t:(-60+s_(13.2,15.4,t)*200,s_(13.2,15.4,t)*3)
    A_(label('느려짐',58,'c2553f','f6f1e4'),1000,2560,13.0,4); A_(label('빨라짐',58,'2f6fb0','f6f1e4'),400,2550,13.3,-4); A_(label('그래서 붙어 다닌다',84,'20242a','f6f1e4'),720,2760,14.6,-2)
    pins_=[(1010,535,1.6),(1640,640,5.6),(2270,1605,8.6),(2280,1735,10.6),(1085,1765,12.8),(1110,2530,14.0),(1010,2690,15.2)]
    KEY=[(0,(720,820,1.0,.02)),(3.2,(720,800,1.08,.0)),(4.2,(1960,760,1.0,-.03)),(7.2,(1975,780,1.07,-.01)),(8.1,(1960,2030,1.0,.03)),(11.5,(1985,2040,1.08,.01)),(12.5,(720,2300,.98,-.015)),(16.0,(720,2320,1.03,.0)),(17.2,(1340,1620,.42,.0)),(20,(1340,1620,.40,0))]
    def cam(t):
        for (a,p),(b,q_) in zip(KEY,KEY[1:]):
            if a<=t<=b: u=s_(a,b,t); hop=.26*math.sin(math.pi*u) if b-a<1.3 and a<14 else 0; c=[x*(1-u)+y*u for x,y in zip(p,q_)]; c[2]*=1-hop; return c
        return KEY[-1][1]
    yy,xx=np.mgrid[:H,:W].astype(np.float32); vig=1-.34*(((xx-540)/760)**2+((yy-960)/1250)**2)[...,None]
    def world(t):
        c=cam(t); cx,cy,z,a=c; ca,sa=math.cos(a)*z,math.sin(a)*z; M=np.array([[ca,-sa,540-ca*cx+sa*cy],[sa,ca,960-sa*cx-ca*cy]]); img=cv2.warpAffine(bd,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        for s in sp: s.put(img,c,t)
        S=lambda x,y:tuple(M@[x,y,1])
        if t>4.7:
            o=S(1640,640); a1=-1.57+s_(4.9,7,t)*2.2; k=back((t-4.7)/.4)*z
            line(img,[o,(o[0]+82*k*math.cos(a1),o[1]+82*k*math.sin(a1))],C('c2553f'),9*z); line(img,[o,(o[0]+56*k*math.cos(-2.6),o[1]+56*k*math.sin(-2.6))],C('26303c'),11*z); circ(img,*o,12*z,C('26303c'))
        for i,(p,q_) in enumerate(zip(pins_,pins_[1:])):
            u=s_(q_[2]-.7,q_[2],t)
            if u>0:
                A0,B0=np.array(p[:2],float),np.array(q_[:2],float); e=A0+(B0-A0)*u; P=[S(*(A0+(e-A0)*v+np.array([0,30*math.sin(math.pi*v)]))) for v in np.linspace(0,1,16)]; line(img,[(x+5*z,y+8*z) for x,y in P],tuple(int(v*.55) for v in C('b98a52')),7*z); line(img,P,C('d0302a'),7*z)
        for x,y,t0 in pins_:
            if t>t0: X,Y=S(x,y-0); k=back((t-t0)/.25)*z; circ(img,X+5*k,Y+7*k,18*k,C('6a4a30')); circ(img,X,Y,18*k,C('d0302a')); circ(img,X-5*k,Y-6*k,6*k,C('ff9a8a'))
        return img
    # TV
    room=grad([(0,'20202a'),(.72,'2c2a36'),(.73,'4a3428'),(1,'2a1c18')]); TX,TY,TW,TH=130,560,820,760
    cv2.rectangle(room,(60,1330),(1020,1390),C('7a5236'),-1); cv2.rectangle(room,(130,1390),(170,1800),C('5a3a28'),-1); cv2.rectangle(room,(910,1390),(950,1800),C('5a3a28'),-1)
    line(room,[(470,480),(330,210)],C('9a9aa4'),9); line(room,[(610,480),(760,170)],C('9a9aa4'),9); circ(room,330,210,13,C('d0d0d8')); circ(room,760,170,13,C('d0d0d8'))
    def rr(im,x0,y0,x1,y1,q,c): cv2.rectangle(im,(x0+q,y0),(x1-q,y1),c,-1); cv2.rectangle(im,(x0,y0+q),(x1,y1-q),c,-1); [circ(im,x,y,q,c) for x in(x0+q,x1-q) for y in(y0+q,y1-q)]
    rr(room,70,470,1010,1335,46,C('8a5a3a')); rr(room,86,486,994,1319,38,C('a8704a')); rr(room,108,520,800,1290,50,C('1c1c20'))
    for y in(620,780): circ(room,900,y,50,C('d9c9a4')); circ(room,900,y,38,C('5a4a3a')); line(room,[(900,y),(900+26,y-26)],C('f0e6c8'),8)
    for k in range(9): cv2.rectangle(room,(840,900+k*36),(960,914+k*36),C('5a3a28'),-1)
    SX,SY,SW,SH=134,546,640,718; sm=np.zeros((SH,SW),np.uint8); rr(sm,0,0,SW-1,SH-1,60,255); sm=cv2.GaussianBlur(sm,(0,0),2)[...,None]/255.
    yn,xn=np.mgrid[:SH,:SW].astype(np.float32); X=(xn/SW-.5)*2; Y=(yn/SH-.5)*2; r2=X*X+Y*Y; mx=((X*(1+.07*r2))/2+.5)*SW; my=((Y*(1+.07*r2))/2+.5)*SH
    def tv(src,t):
        s=cv2.resize(src[340:1552],(SW,SH),interpolation=cv2.INTER_AREA); s=cv2.remap(s,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).astype(np.float32); s=np.stack([np.roll(s[...,0],-3,1),s[...,1],np.roll(s[...,2],3,1)],2)
        s*=(.74+.26*np.cos(yn*math.pi*2/4))[...,None]; s*=(1+.10*np.sin((yn/SH*3-t*1.4)*6.28))[...,None]; s=s*1.18+8; off=s_(18.7,18.95,t)
        if off>0: hh=max(3,int(SH*(1-off))); q=np.zeros_like(s); q[(SH-hh)//2:(SH-hh)//2+hh]=cv2.resize(s,(SW,hh))+120*off; s=q*(1-s_(19,19.3,t))
        s+=(38*np.exp(-((X+.55)**2+(Y+.6)**2)/.10))[...,None]; return np.clip(s,0,255)
    def frame(t):
        w_=world(min(t,18.9))
        if t<16.6: return np.clip(w_*vig,0,255).astype(np.uint8)
        k=s_(16.6,17.7,t); img=room.astype(np.float32).copy(); s=tv(w_,t); R=img[SY:SY+SH,SX:SX+SW]; R[:]=R*(1-sm)+s*sm; glow=np.exp(-(((xx-460)/620)**2+((yy-900)/620)**2))[...,None]*28*(1-s_(18.7,19.1,t)); img=np.clip(img+glow,0,255)
        if k<1:   # 화면 속에서 뒤로 빠져나온다
            z=1/(k+(1-k)*.40); z=1+(W/SW-1)*(1-k)*1.55; cx,cy=SX+SW/2,SY+SH/2; tx,ty=540+(cx-540)*k,960+(cy-960)*k; M=np.array([[z,0,tx-cx*z],[0,z,ty-cy*z]]); img=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); a=s_(0,.25,k); img=img*a+w_*vig*(1-a)
        img=np.clip(img,0,255).astype(np.uint8); txt(img,'버스 몰림 현상',96,540,1640,C('f0c23c'),BHS,rv=s_(17.8,18.5,t)); return img
    au=Audio(DUR,50)
    for i in range(int(18.4/.25)):
        t=.2+i*.25; b_=[45,45,48,43][(i//8)%4]
        if i%4==0: au.pluck(t,b_,.36,.7)
        if i%4==2: au.noise(t,.07,.09,1500,7000,env=lambda x:np.exp(-x*55))
        if i%8 in(0,3,6): au.pluck(t,b_+[24,27,31][(i%8)//3],.13,.8,pan=.3)
    for s in sp: 
        if s.t0>.1: au.noise(s.t0,.09,.11,700,5000,env=lambda x:np.exp(-x*45),pan=float(r.uniform(-.4,.4)))
    for t in(3.3,7.3,11.6): au.noise(t,.8,.10,300,3000,env=lambda x:np.sin(np.pi*np.clip(x/.8,0,1))**2)
    au.noise(18.7,.35,.22,900,9000,env=lambda x:np.exp(-x*12)); au.pluck(18.72,84,.2,.25)
    run('50-voxdoc',DUR,frame,au)
# ---------- same scene, many styles ----------
def styles():
    ST=['flat','pixel','sketch','chalk','knit','halftone','neon','watercolor']; NM=['평면','픽셀','연필','분필','뜨개','망점','네온','수채화']; ON=1.7; T0=.0; DUR=8*ON+4.0
    PAL=dict(sky0='4a6fb8',sky1='f7c59a',sun='fff0c2',sea='2f6f9a',sea2='4f97b8',rock='4b4a5e',tower='fbf3e2',red='d8483c',sail='fffaf0',hull='8a4a34',dark='26304a',grass='6fa05c')
    def scene(t):
        c={k:C(v) for k,v in PAL.items()}; im=np.zeros((H,W,3),np.uint8); im[:1240]=grad([(0,PAL['sky0']),(1,PAL['sky1'])],1240); circ(im,770,820,130,c['sun'])
        for i,(x,y,s) in enumerate([(200,430,1),(800,300,.8),(560,600,.6)]):
            x=(x+t*18)%1400-150
            for dx,dy,q in [(-80,10,46),(-20,-20,66),(50,0,54),(100,18,36)]: circ(im,x+dx*s,y+dy*s,q*s,C('fff6ea'))
        poly(im,[(x,1200+math.sin(x/90+t*2)*10) for x in range(-20,1120,20)]+[(1100,H),(-20,H)],c['sea'])
        for k in range(8):
            y=1275+k*82
            for j in range(4): x=(j*330+k*137+t*(20+k*6))%1400-160; line(im,[(x+q,y+math.sin(q/28+t*2)*7) for q in range(0,170,12)],c['sea2'],10+k)
        poly(im,spline([(-60,1330),(40,1120),(170,1050),(330,1070),(430,1180),(520,1350),(300,1400),(60,1400)],12,True),c['rock']); poly(im,spline([(20,1130),(170,1045),(330,1066),(400,1130),(260,1115),(120,1125)],10,True),c['grass'])
        poly(im,[(165,1075),(195,640),(305,640),(335,1075)],c['tower']); 
        for y0,y1 in((960,1040),(800,880),(680,740)): f=lambda y,s:250+s*(55+(y-640)*30/435); poly(im,[(f(y0,-1),y0),(f(y0,1),y0),(f(y1,1),y1),(f(y1,-1),y1)],c['red'])
        cv2.rectangle(im,(180,615),(320,645),c['dark'],-1); cv2.rectangle(im,(207,540),(293,615),C('ffe58a'),-1); cv2.rectangle(im,(244,540),(256,615),c['dark'],-1); poly(im,[(190,540),(310,540),(250,465)],c['red']); 
        a=t*1.5; w_=math.cos(a)
        if w_>.02:
            ov=im.copy(); poly(ov,[(293,578),(1200,400-60*w_),(1200,740+60*w_)],C('fff0b0')); cv2.addWeighted(ov,.45*w_,im,1-.45*w_,0,im)
        bx,by=700+math.sin(t*.5)*60,1400+math.sin(t*2)*12; q=math.sin(t*2+.7)*.07; R=lambda x,y:(bx+x*math.cos(q)-y*math.sin(q),by+x*math.sin(q)+y*math.cos(q))
        poly(im,[R(*p) for p in [(-190,20),(200,20),(140,110),(-130,110)]],c['hull']); poly(im,[R(*p) for p in [(-190,20),(200,20),(190,44),(-180,44)]],C('f0c060')); line(im,[R(0,20),R(0,-420)],c['dark'],14)
        poly(im,spline([R(14,-410),R(110,-210),R(180,-20),R(100,-26),R(14,-20)],8,True) if 0 else [R(14,-410),R(80,-260),R(140,-130),R(185,-20),R(14,-20)],c['sail']); poly(im,[R(-14,-350),R(-14,-20),R(-140,-20),R(-80,-170)],c['red']); poly(im,[R(0,-420),R(70,-445),R(0,-470)],C('f0c060')); circ(im,*R(-70,-2),24,C('f0c49a')); poly(im,[R(-98,-10),R(-42,-10),R(-70,-46)],c['dark'])
        for k in range(3): x=(300+k*230+t*70)%1300-100; y=470+k*70+math.sin(t*2+k)*16; f=math.sin(t*8+k)*18; line(im,[(x-42,y-f),(x-12,y-4),(x,y+4),(x+12,y-4),(x+42,y-f)],c['dark'],8)
        return im
    bay=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16-.5; fine=noise(H,W,3,1,2); mid=noise(H,W,10,2,3); big=noise(H,W,120,3,3); grain=np.clip((fine*.65+mid*.35-.38)*5,0,1)[...,None]
    pal=np.array([C(x) for x in '1c2340 33518a 4a6fb8 7f8fc0 c9a0a8 f7c59a fff0c2 fffaf0 2f6f9a 4f97b8 4b4a5e d8483c 8a4a34 f0c060 6fa05c 26304a'.split()],float)
    yy,xx=np.mgrid[:H,:W].astype(np.float32); kr,kc,ks=knit_maps(18,15,5); wob=[(xx+(noise(H,W,50,80+s,2)-.5)*9,yy+(noise(H,W,50,90+s,2)-.5)*9) for s in range(3)]; wc=(xx+(noise(H,W,26,70,3)-.5)*30,yy+(noise(H,W,26,71,3)-.5)*30)
    hat=[(np.sin((xx*math.cos(a)+yy*math.sin(a))*2*math.pi/11+(mid-.5)*2.2)*.5+.5) for a in(.8,-.75,.1)]
    def edges(im,w_=3,lo=25,hi=70): 
        e=np.maximum.reduce([cv2.Canny(im[...,k],lo,hi) for k in range(3)]); return cv2.GaussianBlur(cv2.dilate(e,np.ones((w_,w_),np.uint8)),(0,0),1).astype(np.float32)/255
    def sty(n,im,t):
        if n=='flat': return im
        if n=='pixel':
            s=cv2.resize(im,(108,192),interpolation=cv2.INTER_AREA).astype(float)+np.tile(bay,(48,27))[...,None]*34; i=((s[:,:,None]-pal)**2*[1,1.4,1.2]).sum(-1).argmin(-1); return cv2.resize(pal[i].astype(np.uint8),(W,H),interpolation=cv2.INTER_NEAREST)
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; w_=wob[int(t*8)%3]
        if n=='sketch':
            e=cv2.remap(edges(im,3),*w_,cv2.INTER_LINEAR); d=np.zeros((H,W),np.float32)
            for h_,th in zip(hat,(.72,.52,.36)): d=np.maximum(d,np.clip((th-g)*3.2,0,.75)*(h_>.5))
            a=np.clip(e*1.1+cv2.GaussianBlur(d,(0,0),.8)*.8,0,1)*(.55+.45*grain[...,0]); p=np.array(C('f5f0e4'),np.float32)-((fine-.5)*14)[...,None]; return np.clip(p*(1-a[...,None])+np.array(C('3a3a42'),np.float32)*a[...,None],0,255).astype(np.uint8)
        if n=='chalk':
            q=cv2.remap(im,*w_,cv2.INTER_LINEAR).astype(np.float32); e=cv2.remap(edges(im,5),*w_,cv2.INTER_LINEAR)[...,None]; st=np.clip(.35+.65*np.sin((yy+xx*.12)*.26+(mid-.5)*9)+.35,0,1)[...,None]; b_=np.array(C('26302e'),np.float32)+((big-.5)*26)[...,None]; a=grain*st*np.clip(g[...,None]*1.7+.28,0,.96); o=b_*(1-a)+np.minimum(255,q*1.25+22)*a; e=e*grain; return np.clip(o*(1-e)+np.array(C('fbf6e8'),np.float32)*e,0,255).astype(np.uint8)
        if n=='knit':
            nr,nc=int(kr.max())+1,int(kc.max())+1; s=cv2.resize(im,(nc,nr),interpolation=cv2.INTER_AREA).astype(float); i=((s[:,:,None]-pal)**2).sum(-1).argmin(-1); return np.clip(pal[i][kr,kc]*ks,0,255).astype(np.uint8)
        if n=='halftone':
            o=np.zeros((H,W,3),np.float32); o[:]=C('f3ead6'); q=cv2.GaussianBlur(im,(0,0),4).astype(np.float32)/255
            for ch,a,c in((0,.26,'f2c230'),(1,1.31,'dd3f6a'),(2,.78,'1f86b8')):   # B,G,R 가 모자란 만큼 Y,M,C 망점
                u=(xx*math.cos(a)+yy*math.sin(a))/15; v=(-xx*math.sin(a)+yy*math.cos(a))/15; d=np.hypot(u-np.floor(u)-.5,v-np.floor(v)-.5); rr_=np.sqrt(np.clip(1-q[...,ch],0,1)/math.pi)*1.12; m=np.clip((rr_-d)*15,0,1)[...,None]; o=o*(1-m)+o*np.array(C(c),np.float32)/255*m
            e=edges(im,5)[...,None]*.85; return np.clip(o*(1-e)+np.array(C('22222c'),np.float32)*e,0,255).astype(np.uint8)
        if n=='neon':
            e=edges(im,3); hsv=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),7),cv2.COLOR_BGR2HSV); hsv[...,1]=np.clip(hsv[...,1].astype(int)*2+120,0,255); hsv[...,2]=255; c=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR).astype(np.float32); fl=.92+.08*math.sin(t*40)
            L=c*e[...,None]; s=cv2.resize(L,(W//4,H//4),interpolation=cv2.INTER_AREA); gl=cv2.resize(cv2.GaussianBlur(s,(0,0),4)*1.9+cv2.GaussianBlur(s,(0,0),14)*2.2,(W,H)); return np.clip(np.array(C('0c0a1e'),np.float32)+im*.05+gl*fl+L*.8+(e**2)[...,None]*110,0,255).astype(np.uint8)
        q=cv2.remap(im,*wc,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); s=cv2.bilateralFilter(cv2.resize(q,(W//2,H//2)),9,60,9); q=cv2.resize(s,(W,H)).astype(np.float32)/255; e=cv2.GaussianBlur(edges((q*255).astype(np.uint8),5),(0,0),4)[...,None]
        q=1-(1-q)*(.62+.75*big+.25*(mid-.5))[...,None]*(1+.5*e); m=np.clip((np.minimum.reduce([xx,W-xx,yy,H-yy])-46+(big-.5)*150)/16,0,1)[...,None]; p=np.array(C('fbf7ec'),np.float32)*(1+(fine-.5)*.10)[...,None]; return np.clip(p*(q*m+1-m),0,255).astype(np.uint8)
    def lab(im,i):
        L=text_layer(NM[i],BHS,72,C('ffffff'),540,1735); h_,w_=L[0].shape; cv2.rectangle(im,(L[1]-26,L[2]-12),(L[1]+w_+26,L[2]+h_+12),C('1c1c22'),-1); put_text(im,L)
    def frame(t):
        im=scene(t)
        if t<8*ON:
            i=int(t/ON); o=sty(ST[i],im,t).copy(); u=t-i*ON; lab(o,i)
            if i<7 and u>ON-.34:
                n=sty(ST[i+1],im,t).copy(); lab(n,i+1); x=int(-120+(u-(ON-.34))/.34*(W+240)); m=(xx+(yy-960)*.16)<x; o[m]=n[m]; line(o,[(x+154,0),(x-154,H)],C('ffffff'),12)
            return o
        k=t-8*ON; G=np.zeros((H,W,3),np.uint8); G[:]=C('1c1c22'); w_,h_=250,444
        for i in range(8):
            z=back((k-.1*i)/.45)
            if z<=0: continue
            s=cv2.resize(sty(ST[i],im,t),(w_,h_),interpolation=cv2.INTER_AREA); c,r_=i%4,i//4; y=int(620+r_*(h_+36)+(1-z)*200); x=16+c*(w_+16); G[y:y+h_,x:x+w_]=s
        txt(G,'같은 바다, 여덟 가지 그림',84,540,450,C('ffffff'),BHS,rv=s_(1.1,2.1,k)); return G
    au=Audio(DUR,51); root=[48,45,41,43]
    for i in range(int((DUR-1)/.2125)):
        t=i*.2125; b_=root[(i//8)%4]
        if i%4==0: au.pluck(t,b_-12,.35,.6)
        if i%2==1: au.noise(t,.04,.05,4000,10000,env=lambda x:np.exp(-x*70))
        au.pluck(t,b_+[12,16,19,24,28,24,19,16][i%8]+(-1 if b_==45 and i%8 in(1,4,7) else 0),.13,.8,pan=math.sin(i)*.4)
    for i in range(1,8): au.noise(i*ON-.34,.36,.16,900,7000,env=lambda x:np.sin(np.pi*np.clip(x/.36,0,1)))
    run('51-samescene',DUR,frame,au)
if __name__=='__main__':
    n=sys.argv.pop(1); {'vox':vox,'styles':styles}[n]()
