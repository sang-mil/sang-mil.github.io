#!/usr/bin/env python3
"""43 큐비즘 · 44 바우하우스 · 45 아르누보 · 46 이중노출 · 47 한 줄 그림.  python3 artists.py <이름> [--stills 3,6]"""
from kit import *
# ---------- cubism ----------
def cubism():
    DUR=12.0; r=np.random.default_rng(43)
    b=grad([(0,'8d7a5c'),(.45,'c2a673'),(.62,'7c6a50'),(1,'4a3b30')])
    poly(b,[(60,0),(470,0),(470,760),(60,760)],C('7f98a3')); poly(b,[(100,0),(250,0),(250,720),(100,720)],C('c9d3cc')); poly(b,[(285,0),(430,0),(430,720),(285,720)],C('a9bcbf'))   # 창
    poly(b,[(640,0),(1080,0),(1080,900),(760,860)],C('6d4a38'))
    poly(b,[(0,1230),(1080,1130),(1080,1920),(0,1920)],C('b98a52')); poly(b,[(60,1330),(1000,1210),(1080,1500),(180,1700)],C('ece2cb')); 
    for k in range(6): line(b,[(110+k*170,1330-k*21),(200+k*170,1690-k*34)],C('b0453a'),12)
    # 기타
    g=lambda x,y:(560+(x*.90+y*.43),1010+(-x*.43+y*.90)); G=lambda P:[g(*p) for p in P]
    body=spline([(0,-260),(-150,-240),(-195,-130),(-130,-10),(-235,130),(-215,300),(0,385),(215,300),(235,130),(130,-10),(195,-130),(150,-240)],14,True)
    poly(b,G(body*1.06),C('3d2519')); poly(b,G(body),C('c9762f')); poly(b,G(body*.9),C('dd9445')); 
    poly(b,G([(-34,-820),(34,-820),(40,-120),(-40,-120)]),C('3a2620')); poly(b,G([(-62,-990),(62,-990),(46,-810),(-46,-810)]),C('54362a'))
    for k in range(9): line(b,G([(-36,-760+k*70),(36,-760+k*70)]),C('d8c49a'),6)
    c=g(0,20); circ(b,*c,92,C('5a3322')); circ(b,*c,74,C('1c1414')); poly(b,G([(-90,225),(90,225),(90,262),(-90,262)]),C('3a2620'))
    for k in range(6): line(b,G([(-27+k*11,-880),(-30+k*12,242)]),C('f3ead2'),4)
    # 병, 잔, 사과, 악보
    B=[(150,1450),(150,900),(205,810),(205,640),(275,640),(275,810),(330,900),(330,1450)]; poly(b,B,C('2f5a50')); poly(b,[(172,1430),(172,910),(214,830),(222,1430)],C('6b9a80')); poly(b,[(150,1080),(330,1080),(330,1290),(150,1290)],C('ece0bf')); poly(b,[(198,625),(282,625),(282,670),(198,670)],C('b0453a'))
    for x,y,c1,c2 in [(800,1420,'b8402f','e2775a'),(915,1450,'d19a35','f0c768'),(860,1510,'7f8f3a','b8c264')]: circ(b,x,y,78,C(c1)); circ(b,x-20,y-22,42,C(c2)); line(b,[(x,y-70),(x+14,y-108)],C('3a2620'),9)
    poly(b,[(420,1480),(690,1430),(740,1690),(470,1740)],C('f4edda'))
    for k in range(5): line(b,[(450+k*8,1510+k*42),(695+k*8,1465+k*42)],C('4a4038'),4)
    for k in range(7): circ(b,480+k*32,1530+((k*37)%90),11,C('2a2220'))
    # 조각: 화면을 직선으로 계속 자른다
    polys=[np.array([(0,0),(W,0),(W,H),(0,H)],float)]
    def split(p,n,o):
        d=(p-o)@n; a,bb=[],[]
        for i in range(len(p)):
            j=(i+1)%len(p)
            if d[i]>=0: a.append(p[i])
            if d[i]<=0: bb.append(p[i])
            if d[i]*d[j]<0: q=p[i]+(p[j]-p[i])*d[i]/(d[i]-d[j]); a.append(q); bb.append(q)
        return [np.array(x) for x in(a,bb) if len(x)>2]
    ar=lambda p:abs(np.dot(p[:,0],np.roll(p[:,1],1))-np.dot(p[:,1],np.roll(p[:,0],1)))/2
    for k in range(52):
        w_=[ar(p)*(1.9 if np.hypot(*(p.mean(0)-[560,980]))<480 else 1) for p in polys]; i=int(np.argmax(w_)); p=polys.pop(i); e=p[np.argmax(np.hypot(*(np.roll(p,-1,0)-p).T))]-p[(np.argmax(np.hypot(*(np.roll(p,-1,0)-p).T))+1)%len(p)]
        a=math.atan2(e[1],e[0])+r.normal(0,.55); polys+=split(p,np.array([math.cos(a),math.sin(a)]),p.mean(0)+r.normal(0,14,2))
    F_=[]
    for p in polys:
        c=p.mean(0); x0,y0=np.maximum(0,np.floor(p.min(0)).astype(int)-2); x1=min(W,int(p[:,0].max())+3); y1=min(H,int(p[:,1].max())+3); m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillPoly(m,[I(p-[x0,y0])],255,A,4)
        a=r.uniform(0,6.28); yy,xx=np.mgrid[y0:y1,x0:x1]; q=(xx-c[0])*math.cos(a)+(yy-c[1])*math.sin(a); q=(q-q[m>0].min())/(np.ptp(q[m>0])+1); near=np.hypot(*(c-[560,980]))/1000
        F_.append(dict(p=p,c=c,box=(x0,y0,x1,y1),m=(m/255.)[...,None].astype(np.float32),sh=(.58+.68*q)[...,None].astype(np.float32),rot=r.normal(0,17),sc=r.uniform(.8,1.28),tr=r.normal(0,72,2),ph=r.uniform(0,6.28),t0=.7+near*1.9+r.uniform(0,.5),tint=np.array(C(['c9a566','7c8e92','a8683c','5f6f63'][int(r.integers(4))]),np.float32)))
    weave=(1+(noise(H,W,2,8,1)-.5)*.16+(noise(H,W,14,9,2)-.5)*.16)[...,None]
    yy,xx=np.mgrid[:H,:W]; weave=(weave*(1+.03*np.sin(xx*1.1)+.03*np.sin(yy*1.1))[...,None]).astype(np.float32)
    def frame(t):
        img=b.astype(np.float32).copy()
        for f in F_:
            k=back((t-f['t0'])/.9)
            if t<f['t0']: continue
            x0,y0,x1,y1=f['box']; w_=1+.28*math.sin(t*.8+f['ph']); M=cv2.getRotationMatrix2D(tuple(map(float,f['c'])),f['rot']*k*w_,1+(f['sc']-1)*k); M[:,2]+=f['tr']*k*w_; M[:,2]-=[x0,y0]
            P=cv2.warpAffine(b,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
            P=(P*(1-.16*k)+f['tint']*.16*k)*(1+(f['sh']-1)*k); R=img[y0:y1,x0:x1]; R[:]=R*(1-f['m'])+P*f['m']
        img=np.clip(img*weave,0,255).astype(np.uint8)
        for f in F_:
            if t>f['t0']: line(img,f['p'],C('2a1f1a'),1+3*s_(f['t0'],f['t0']+.6,t),True)
        if t>7.6:
            u=back((t-7.6)/.5); poly(img,[(540-430*u,300),(540+410*u,270),(540+430*u,440),(540-410*u,470)],C('ece2cb')); line(img,[(540-430*u,300),(540+410*u,270),(540+430*u,440),(540-410*u,470)],C('2a1f1a'),4,True)
            txt(img,'한 번에 여러 쪽에서 본 기타',62,540,370,C('2a1f1a'),MJB,rv=s_(8,9.2,t))
        return img
    au=Audio(DUR,43)
    for i,(n) in enumerate([45,57,60,64,69,64,60,57,43,55,59,62,67,62,59,55,41,53,57,60,65,60,57,53,40,52,56,59,64,68,71,76]): au.pluck(.3+i*.33,n,.24,2.4,pan=math.sin(i)*.3)
    for f in F_[::3]: au.noise(f['t0'],.05,.10,1500,6000,env=lambda x:np.exp(-x*90),pan=(f['c'][0]-540)/700)
    run('43-cubism',DUR,frame,au)
# ---------- bauhaus ----------
def bauhaus():
    DUR=12.0; cr,rd,bl,ye,bk=[C(x) for x in('efe6d2','d8392b','1f4f9c','f0b323','1c1b1a')]; g=noise(H,W,3,1,2)[...,None]; grain=(1+(g-.5)*.13).astype(np.float32); r=np.random.default_rng(19)
    def tile(img,x,y,s,kind,a,c,d):
        cv2.rectangle(img,(int(x),int(y)),(int(x+s),int(y+s)),d,-1); cx,cy=x+s/2,y+s/2; R=lambda px,py:(cx+px*math.cos(a)-py*math.sin(a),cy+px*math.sin(a)+py*math.cos(a)); h=s/2; q=math.degrees(a)
        roi=img[int(y):int(y+s),int(x):int(x+s)]; o=roi.copy(); img2=np.zeros_like(roi); 
        def P(pts,cc): poly(o,[(X-int(x),Y-int(y)) for X,Y in [R(*p) for p in pts]],cc)
        if kind==0: P([(-h,-h)]+[(-h+s*math.cos(k),-h+s*math.sin(k)) for k in np.linspace(0,math.pi/2,40)],c)
        elif kind==1: P([(h*math.cos(k),h*math.sin(k)) for k in np.linspace(0,math.pi,50)],c); P([(h*.45*math.cos(k),h*.45*math.sin(k)) for k in np.linspace(0,-math.pi,40)],c)
        elif kind==2: P([(-h,-h),(h,-h),(-h,h)],c)
        elif kind==3:
            for k in range(4): P([(-h,-h+k*s/4),(h,-h+k*s/4),(h,-h+k*s/4+s/8),(-h,-h+k*s/4+s/8)],c)
        elif kind==4: circ(o,h,h,h*.82,c); circ(o,h,h,h*.42,d)
        roi[:]=o
    pal=[(rd,cr),(bl,cr),(ye,bk),(bk,cr),(cr,rd),(ye,bl),(rd,ye),(cr,bl)]; S=360; T=[(c,q,int(r.integers(5)),pal[int(r.integers(8))],int(r.integers(4)),r.random()) for q in range(-1,6) for c in range(3)]
    def ease(x): f=x-math.floor(x); return math.floor(x)+s_(.15,.75,f)
    def frame(t):
        img=np.zeros((H,W,3),np.uint8); img[:]=cr
        if t<5.8:
            for i,(c,q,k,(a,b),r0,p) in enumerate(T):
                y=q*S+60; 
                ap=back((t-.1-i*.05)/.35); 
                if ap<=0: continue
                beat=ease(t*1.5-.5*((c+q)%2)) if t>1.2 else 0; ang=(r0+beat*(1 if (c+q)%2 else -1))*math.pi/2; s=S*min(1,ap); y0=max(0,y)
                canvas=np.zeros((S,S,3),np.uint8); canvas[:]=cr; tile(canvas,0,0,S-1,k,ang,a,b); o=int((S-s)/2); m=int(s)
                if m<S: small=np.zeros_like(canvas); small[:]=cr; small[o:o+m,o:o+m]=cv2.resize(canvas,(m,m),interpolation=cv2.INTER_AREA); canvas=small
                yy0,yy1=max(0,y),min(H,y+S); img[yy0:yy1,c*S:c*S+S]=canvas[yy0-y:yy1-y]
            w=s_(5.2,5.8,t)
            if w>0: circ(img,540,960,1200*w,cr)
        else:
            u=t-5.8; b=lambda d,l=.55:back((u-d)/l); th=-.42
            D=lambda x,y:(540+x*math.cos(th)-y*math.sin(th),930+x*math.sin(th)+y*math.cos(th))
            def bar(x,y,w,h,c,k): w*=max(0,k); poly(img,[D(x,y),(D(x+w,y)),D(x+w,y+h),D(x,y+h)],c)
            circ(img,650,690,330*b(0),rd); 
            bar(-700,110,1300,90,bk,b(.3)); bar(-560,235,900,34,bl,b(.45)); bar(-480,300,620,18,bk,b(.55)); bar(-120,-420,90,520,bl,b(.4))
            k=b(.7); poly(img,[D(-430*k,100),D(-90*k,100),D(-260*k,100-330*k)],ye)
            roll=s_(1.5,3.1,u); X=-560+roll*980; hop=0; x,y=D(X,110-88); 
            if u>1.2: 
                circ(img,x,y,88*b(1.2,.3),bk); a=X/88+th; circ(img,x+math.cos(a)*44,y+math.sin(a)*44,24*b(1.2,.3),cr)
            for i in range(5): circ(img,150,430+i*74,26*b(.9+i*.07),bk if i%2 else rd)
            for i in range(7): line(img,[(880,1080+i*34),(880+150*max(0,b(1+i*.05)),1080+i*34)],bk,10)
            q=b(1.1); ell(img,820,1330,150*q,150*q,0,bl,-1,90,270); ell(img,820,1330,150*q,150*q,0,ye,-1,-90,90)
            for k_,(s,c) in enumerate((('원',rd),('삼각',bk),('사각',bl))):
                z=b(1.7+k_*.45,.35)
                if z>0: txt(img,s,190,[170,480,850][k_],1660+int((1-z)*60),c,BHS,min(1,z))
            line(img,[(60,1530),(60+960*s_(1.5,2.3,u),1530)],bk,16)
        return np.clip(img*grain,0,255).astype(np.uint8)
    au=Audio(DUR,44)
    for i in range(int(11/.1667)):
        t=.25+i*.16667*1; k=i%8
        if k in(0,4): au.pluck(t,36,.5,.35); au.noise(t,.05,.12,80,400,env=lambda x:np.exp(-x*60))
        if k in(2,6): au.noise(t,.08,.13,2500,9000,env=lambda x:np.exp(-x*50))
        if k in(0,3,6): au.pluck(t,[60,63,67,70,72,67,63,58][(i//3)%8],.17,.5,pan=math.sin(i)*.5)
    for i,n in enumerate((60,67,72)): au.pluck(7.5+i*.45,n,.35,1.5); au.pluck(7.5+i*.45,n+4,.25,1.5)
    run('44-bauhaus',DUR,frame,au)
# ---------- art nouveau ----------
def nouveau():
    DUR=13.0; ink=C('2c1f1a'); gold=C('d9a94e'); gold2=C('f3d58a')
    bgd=grad([(0,'e9d9b0'),(1,'d9bd86')]).astype(np.float32); bgd=np.clip(bgd+((noise(H,W,4,2,2)-.5)*16+(noise(H,W,240,3,3)-.5)*26)[...,None],0,255).astype(np.uint8)
    # 안쪽 아치
    arch=np.array([(130,1500),(130,760)]+[(540+410*math.cos(a),760+430*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,60)]+[(950,1500)])
    inner=bgd.copy(); sk=grad([(0,'123c46'),(.35,'1f6668'),(.62,'5a9a86'),(.8,'d9c78a'),(1,'e8b27a')]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[I(arch)],255,A,4); mk=(m/255.)[...,None]; inner=(inner*(1-mk)+sk*mk).astype(np.uint8)
    def ribbon(img,p,w0,w1,c,u=1,edge=5):
        """굵기가 변하는 곡선(채찍선)"""
        q=cut(p,u)
        if len(q)<3: return
        d=np.gradient(q,axis=0); n=np.stack([-d[:,1],d[:,0]],1)/(np.hypot(*d.T)[:,None]+1e-6); s=np.linspace(0,1,len(q)); w=(w0*(1-s)+w1*s)*np.clip((1-s)*8,0,1)**.5; w=w[:,None]/2
        P=np.r_[q+n*w,(q-n*w)[::-1]]; 
        if edge: line(img,P,ink,edge*2,True)
        poly(img,P,c)
    # 공작 꼬리깃: 목 아래에서 부채처럼
    r=np.random.default_rng(45); fe=[]
    for ring,(R,n,off) in enumerate([(640,13,0),(500,12,.5),(365,10,0),(245,8,.5)]):
        for k in range(n):
            a=math.pi+ (k+off+.5)/(n+ (off*1.0))*math.pi; a=min(2*math.pi-.05,max(math.pi+.05,a)); o=(540,1190); e=(540+R*.62*math.cos(a),1190+R*math.sin(a)*1.03); md=(540+R*.34*math.cos(a)+30*math.sin(a),1190+R*.5*math.sin(a)-20); fe.append((ring,spline([o,md,e],16),a,k))
    vines=[(spline([(540,1870),(330,1800),(180,1700),(70,1480),(95,1180),(60,900),(100,640),(60,420),(140,240),(300,150),(400,200),(360,290),(290,260)],18),26),(spline([(95,1180),(180,1080),(170,960),(110,960),(120,1030)],14),14),(spline([(70,1480),(170,1540),(260,1500),(250,1420),(190,1430)],14),14)]
    leaves=[(82,1330,-1.9,95),(75,1050,-1.2,80),(78,770,-1.9,85),(75,520,-1.2,75),(200,1735,-2.6,95),(170,195,-.7,70),(255,165,.2,60)]
    lil=[(290,262,2.2,1.0,4.6),(190,1430,-2.2,.7,4.0),(120,1032,1.9,.55,3.8)]
    mir=lambda p:np.array(p)*[-1,1]+[1080,0]
    halo=np.zeros((1,)); 
    def lily(img,x,y,a,s,k,mr):
        if k<=0: return
        c0=[C('f6c9c0'),C('fbe6da'),C('e88f86')]
        for q,(da,L,w,c) in enumerate([(-.95,105,44,0),(.95,105,44,0),(-.5,130,46,0),(.5,130,46,0),(0,140,52,1)]):
            aa=a+da*k; L*=s*k; w*=s*k; d=np.array([math.cos(aa),math.sin(aa)]); n=np.array([-d[1],d[0]]); o=np.array([x,y],float); p=spline([o,o+d*L*.35+n*w*.6,o+d*L*.75+n*w*.5,o+d*L+n*math.copysign(8,da+.01),o+d*L*.75-n*w*.5,o+d*L*.35-n*w*.6],8,True)
            if mr: p=mir(p)
            line(img,p,ink,8,True); poly(img,p,c0[c]); e=np.array([o,o+d*L*.7]); e=mir(e) if mr else e; line(img,e,c0[2],3)
        for da in(-.3,0,.3):
            d=np.array([math.cos(a+da),math.sin(a+da)]); e=np.array([(x,y),np.array([x,y])+d*95*s*k]); e=mir(e) if mr else e; line(img,e,gold,4); circ(img,*e[1],7*s,ink); circ(img,*e[1],5*s,gold2)
    def frame(t):
        img=inner.copy()
        # 후광
        k=back((t-.4)/1.2); hx,hy=540,745
        if k>0:
            circ(img,hx,hy,330*k,ink); circ(img,hx,hy,324*k,gold); circ(img,hx,hy,268*k,ink); circ(img,hx,hy,262*k,C('f0dca4')); circ(img,hx,hy,205*k,C('e9c376'))
            for i in range(24):
                a=i/24*6.283+t*.12; circ(img,hx+296*k*math.cos(a),hy+296*k*math.sin(a),17*k,ink); circ(img,hx+296*k*math.cos(a),hy+296*k*math.sin(a),13*k,C('a8443a' if i%2 else '1f6668'))
            for i in range(48):
                a=i/48*6.283-t*.06; line(img,[(hx+208*k*math.cos(a),hy+208*k*math.sin(a)),(hx+260*k*math.cos(a),hy+260*k*math.sin(a))],C('c98f3e'),4)
        for ring,p,a,j in fe:
            t0=1.6+ring*.55+abs(a-1.5*math.pi)*.28; u=s_(t0,t0+1.1,t)
            if u<=0: continue
            sw=math.sin(t*1.5+a*2)*.012*(1+.5*(3-ring)); q=p-[540,1190]; q=np.stack([q[:,0]*math.cos(sw)-q[:,1]*math.sin(sw),q[:,0]*math.sin(sw)+q[:,1]*math.cos(sw)],1)+[540,1190]; q=cut(q,u); e=q[-1]; d=q[-1]-q[max(0,len(q)-4)]; aa=math.atan2(d[1],d[0]) if np.hypot(*d)>0 else a
            nn=np.array([-math.sin(aa),math.cos(aa)]); dd=np.array([math.cos(aa),math.sin(aa)])
            for z in range(4,len(q),2):       # 깃가지
                f=z/len(q); L=(20+34*f)*u; T_=q[z]-q[z-2]; T_=T_/(np.hypot(*T_)+1e-6); N=np.array([-T_[1],T_[0]])
                for sd in(-1,1): line(img,[q[z],q[z]+(T_*.8+N*sd)*L*.72],C('2f7f5f' if z%4 else '4fa070'),5)
            line(img,q,ink,9); line(img,q,gold,4)
            s=(1.0-ring*.12)*back((u-.55)/.45) if u>.55 else 0
            if s>0:
                for (rx,ry,c) in [(66,48,'2c1f1a'),(61,43,'3f8f62'),(50,35,'d9a94e'),(38,27,'1f8a94'),(24,18,'16274f')]: ell(img,e[0]-dd[0]*(66-rx)*.35*s,e[1]-dd[1]*(66-rx)*.35*s,rx*s,ry*s,math.degrees(aa),C(c))
                h=e+dd*8*s; circ(img,h[0],h[1],6*s,C('6fc4d8'))
        # 몸
        k=s_(1.0,2.4,t)
        if k>0:
            nb=math.sin(t*1.1)*6; body=spline([(540,1420),(440,1330),(425,1180),(480,1040),(500,930),(480+nb,840),(500+nb,775),(550+nb,752),(596+nb,785),(590+nb,850),(588,940),(620,1050),(660,1180),(640,1330)],12,True); lim=1420-(1420-740)*k
            ov=img.copy(); line(ov,body,ink,14,True); poly(ov,body,C('1b4f8f')); 
            bm=np.zeros((H,W),np.uint8); poly(bm,body,255); o2=ov.copy()
            for yq in range(900,1400,46):
                hw=30+max(0,(yq-900))*.26
                for x in np.arange(540-hw,540+hw,36): ell(ov,x+(18 if (yq//46)%2 else 0),yq,20,16,0,C('5fb0c8'),4,20,160)
            ov[bm==0]=o2[bm==0]
            poly(ov,[(594+nb,790),(660+nb,812),(596+nb,826)],ink); poly(ov,[(594+nb,796),(648+nb,812),(594+nb,820)],gold)
            circ(ov,556+nb,792,17,C('f7efdc')); circ(ov,560+nb,792,9 if int(t*30)%95>4 else 1,ink); line(ov,spline([(520+nb,776),(556+nb,764),(590+nb,778)],8),C('f7efdc'),7)
            for i in range(5): a=-1.57+(i-2)*.26+math.sin(t*2+i)*.03; e=(548+nb+105*math.cos(a),752+105*math.sin(a)); line(ov,[(548+nb,752),e],ink,6); circ(ov,*e,15,ink); circ(ov,*e,11,C('1f8a94')); circ(ov,*e,5,gold2)
            y=max(0,int(lim)); img[y:]=ov[y:]
        # 테두리와 덩굴
        u=s_(0,1.6,t); a2=cut(arch,u); line(img,a2,ink,30); line(img,a2,gold,20); line(img,a2,gold2,5)
        img[1500:]=np.where(mk[1500:]>0,bgd[1500:],img[1500:]).astype(np.uint8)
        if u>.95: line(img,[(100,1505),(980,1505)],ink,30); line(img,[(100,1505),(980,1505)],gold,20); line(img,[(100,1503),(980,1503)],gold2,5)
        for (x0,y0,x1,y1,w_) in [(26,26,1054,1894,12),(50,50,1030,1870,4)]: cv2.rectangle(img,(x0,y0),(x1,y1),ink,w_)
        for i,(p,w_) in enumerate(vines):
            uu=s_(.6,4.2,t) if i==0 else s_(2+i*.35,3.2+i*.35,t)
            for mr in(0,1): ribbon(img,mir(p) if mr else p,w_,5,C('5f7f4a'),uu,4)
        for x,y,a,L in leaves:
            k=back((t-1.2-(1900-y)/650)/.5)
            if k<=0: continue
            for mr in(0,1):
                d=np.array([math.cos(a),math.sin(a)]); n=np.array([-d[1],d[0]]); o=np.array([x,y],float); p=spline([o,o+d*L*k*.4+n*L*.26*k,o+d*L*k,o+d*L*k*.4-n*L*.2*k],10,True); q=np.array([o,o+d*L*k*.8])
                if mr: p,q=mir(p),mir(q)
                line(img,p,ink,8,True); poly(img,p,C('8aa35c')); line(img,q,C('4f6a3c'),4)
        for x,y,a,s,t0 in lil:
            for mr in(0,1): lily(img,x,y,a,s*1.0,back((t-t0)/.7),mr)
        if t>7:
            txt(img,'공작의 정원',120,540,1650,ink,MJB,rv=s_(7,8.6,t))
        return img
    au=Audio(DUR,45); 
    for i in range(35):
        n=[62,66,69,74,69,66,59,62,66,71,66,62,55,59,62,67,62,59,57,61,64,69,64,61][i%24]; au.pluck(.3+i*.34,n,.15 if i%3 else .24,2.2,pan=math.sin(i)*.3)
    for i,n in enumerate([78,81,86,85,83,81,78,76,78,74]): au.pluck(2.3+i*1.02,n,.15,3)
    au.pad(0,DUR,[50,57,62],.03)
    run('45-artnouveau',DUR,frame,au)
# ---------- double exposure ----------
def exposure():
    DUR=13.0; r=np.random.default_rng(46); w,h=W,H
    head=spline([(470,560),(610,520),(730,590),(782,700),(790,770),(806,812),(852,905),(866,938),(842,958),(806,966),(812,992),(826,1012),(812,1032),(818,1056),(800,1084),(792,1120),(784,1168),(742,1200),(668,1204),(640,1250),(640,1340),(700,1440),(860,1530),(980,1640),(1040,1960),(60,1960),(90,1650),(230,1500),(330,1390),(360,1250),(320,1120),(270,1000),(256,850),(300,700),(370,610)],12,True)
    m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[I(head)],255,A,4); m=cv2.GaussianBlur(m,(0,0),1.2).astype(np.float32)/255
    paper_=np.clip(np.array(C('efece6'),np.float32)+((noise(H,W,3,1,2)-.5)*9+(noise(H,W,320,2,3)-.5)*22)[...,None],0,255)
    def pines(b,n,s0,s1,seed):
        q=np.random.default_rng(seed); L=np.zeros((h,w+400),np.uint8); xs=np.arange(w+400); g=b+22*np.sin(xs/130+seed)+14*np.sin(xs/47+seed*2); cv2.fillPoly(L,[np.r_[np.stack([xs,g],1),[(w+400,h),(0,h)]].astype(np.int32)],255)
        for x in np.sort(q.uniform(0,w+400,n)):
            s=q.uniform(s0,s1); y=g[min(w+399,int(x))]+10; cv2.line(L,(int(x),int(y)),(int(x),int(y-s)),255,max(2,int(s/40)))
            k=0
            while k<s*.86:
                hw=(k/s)*s*.23*(.75+.5*q.random()); yy=y-s+k; cv2.fillPoly(L,[np.array([(x,yy-s*.05),(x-hw,yy+s*.07),(x,yy+s*.03),(x+hw,yy+s*.07)],np.int32)],255,A); k+=s*.055
        return L.astype(np.float32)/255
    Ls=[(pines(1010,46,90,170,1),'9fb4bd',10),(pines(1170,34,170,300,2),'5f7f8a',20),(pines(1370,26,280,460,3),'2f4f58',34),(pines(1640,18,420,640,4),'14282e',52)]
    day=grad([(0,'f7d9b8'),(.35,'f3b48c'),(.55,'e9c7b0'),(1,'cfd8d8')]).astype(np.float32); nig=grad([(0,'0d1b3a'),(.35,'1f3a63'),(.6,'4a6a8a'),(1,'6f8a98')]).astype(np.float32)
    fog=noise(h,w*2,240,7,4); stars=[(r.uniform(0,w),r.uniform(400,1050),r.uniform(1,3.2),r.uniform(0,6)) for _ in range(150)]
    # 머리 위로 자라는 나무
    top=np.zeros((h,w),np.uint8)
    for x,s in [(330,210),(385,300),(440,240),(500,360),(560,270),(615,330),(670,230),(715,180)]:
        y=640+abs(x-520)*.25; k=0; cv2.line(top,(x,int(y+50)),(x,int(y-s)),255,6)
        while k<s*.9: hw=k*.24*(.8+.4*r.random()); yy=y-s+k; cv2.fillPoly(top,[np.array([(x,yy-s*.05),(x-hw,yy+s*.07),(x,yy+s*.03),(x+hw,yy+s*.07)],np.int32)],255,A); k+=s*.06
    top=top.astype(np.float32)/255
    yy=np.arange(h,dtype=np.float32)[:,None]
    def frame(t):
        n=s_(6.6,8.8,t); sc=day*(1-n)+nig*n; sy=1060-s_(0.5,6.5,t)*330+s_(6,8,t)*520; 
        g=np.zeros((h,w),np.float32); x0,x1=0,w; d=np.hypot(np.arange(w)[None,:]-600,yy-sy); sc=sc+(np.exp(-d/190)*(1-n))[...,None]*np.array([60,110,150],np.float32); sc=np.where(d[...,None]<78,np.array(C('fff3d4'),np.float32)*(1-n)+sc*n,sc)
        if n>0:
            z=np.zeros((h,w),np.float32)
            for x,y,q,p in stars: cv2.circle(z,(int(x),int(y)),int(q),float(.5+.5*math.sin(t*2.5+p)),-1,A)
            cv2.circle(z,(610,800),62,1.,-1,A); cv2.circle(z,(582,782),56,0.,-1,A); sc=sc+z[...,None]*220*n
        for i,(L,c,v) in enumerate(Ls):
            o=int(t*v)%400 if v*t<400 else 399; l=L[:,o:o+w][...,None]; cc=np.array(C(c),np.float32)*(1-n*.45); sc=sc*(1-l)+cc*l
            f=np.clip((fog[:,int(t*22+i*200)%w:][:,:w]-.42)*2.4,0,1)*np.exp(-((yy-(1090+i*185))/120)**2)*.62; f=f[...,None]; sc=sc*(1-f)+(np.array(C('f4efe8'),np.float32)*(1-n)+np.array(C('8fa6b8'),np.float32)*n)*f
        a=m*s_(.2,1.8,t); edge=np.clip((1960-yy)/420,0,1)**.8; a=a*edge
        gr=s_(1.6,3.8,t); ta=top*np.clip((yy-(700-gr*460))/30,0,1)*(1-m)
        col=np.array(C('24424a'),np.float32)*(1-n*.4); img=paper_*(1-n*.10)
        img=img*(1-ta[...,None])+col*ta[...,None]; img=img*(1-a[...,None])+np.minimum(255,sc)*a[...,None]
        # 새 떼가 머리에서 날아 나온다
        im=np.clip(img,0,255).astype(np.uint8)
        for k in range(17):
            u=(t-3.6-k*.11)/5.5
            if 0<u<1: x=560+u*520+math.sin(k*2.1)*90; y=900-u*620+math.cos(k*1.7)*100; f=math.sin(t*11+k)*14; s=1.25-.4*u; line(im,[(x-26*s,y-f*s),(x-8*s,y-2),(x,y+3),(x+8*s,y-2),(x+26*s,y-f*s)],C('1c2a30'),5)
        if t>8.8: txt(im,'머릿속에 숲이 산다',112,540,165,C('24363c'),MJB,s_(8.8,10,t))
        return im
    au=Audio(DUR,46); au.pad(0,7.5,[53,57,60,64],.06); au.pad(6,7,[50,53,57,60],.06)
    for i,n in enumerate([72,76,79,0,77,76,72,0,74,69,0,72,0,65,69,72]): 
        if n: au.pluck(1+i*.72,n,.15,3.2,pan=math.sin(i)*.4)
    au.noise(0,DUR,.035,200,1100,env=lambda x:.6+.4*np.sin(x*.9))
    for i in range(26): au.noise(3.7+i*.12,.06,.05,900,3500,env=lambda x:np.sin(np.pi*np.clip(x/.06,0,1)),pan=min(.8,i/26))
    run('46-doubleexposure',DUR,frame,au)
# ---------- one line ----------
def oneline():
    DUR=15.0; seg=[]
    def go(p,n=16): seg.append(spline(p,n))
    def arc(cx,cy,rx,ry,a0,a1,n=60): seg.append(np.array([(cx+rx*math.cos(a),cy+ry*math.sin(a)) for a in np.linspace(a0,a1,n)]))
    def st(*p):
        for a,b in zip(p,p[1:]): seg.append(np.array([np.array(a)+(np.array(b)-a)*u for u in np.linspace(0,1,12)],float))
    pi=math.pi
    # 1줄: 산, 해, 집 (왼→오)
    go([(-60,640),(60,632),(130,600)]); st((130,600),(270,400),(330,480),(420,345),(560,600)); 
    go([(560,600),(590,628),(640,632)]); st((640,632),(700,632),(700,470),(650,470),(800,340),(950,470),(900,470),(900,632),(835,632),(835,540),(775,540),(775,632),(900,632)); go([(900,632),(985,640),(1030,720),(1020,850),(980,905)])
    # 2줄: 나무, 고양이 (오→왼)
    go([(980,905),(955,1010),(950,1150),(930,1190),(890,1190),(872,1150),(868,1040)]); go([(868,1040),(800,1060),(745,1000),(770,930),(742,850),(810,800),(870,760),(945,780),(990,830),(1010,900),(985,980),(925,1020),(868,1000),(860,940)]); go([(860,940),(858,1060),(862,1150),(840,1192),(760,1200),(680,1196)])
    go([(680,1196),(600,1200),(545,1196),(600,1130),(608,1050),(560,985),(520,960)]); go([(520,960),(545,905),(530,850)]); st((530,850),(536,778),(490,818)); go([(490,818),(455,808),(420,818)]); st((420,818),(376,778),(380,850)); go([(380,850),(360,905),(395,955),(440,968),(395,1010),(362,1090),(365,1196)]); go([(365,1196),(420,1200),(425,1120),(432,1196),(470,1200),(330,1204),(240,1200),(170,1150),(180,1070),(240,1060),(245,1110),(205,1120)]); go([(205,1120),(120,1190),(60,1240),(40,1340),(50,1480),(80,1560)])
    # 3줄: 자전거, 커피 (왼→오)
    go([(80,1560),(95,1610),(130,1640)]); arc(200,1560,112,112,2.2,2.2+2*pi+.0,70); st((130,1650),(200,1560),(262,1400),(440,1400),(345,1560),(200,1560),(345,1560),(262,1400),(248,1352),(215,1352),(290,1352),(248,1352),(262,1400),(440,1400),(422,1330),(480,1318),(422,1330),(440,1400),(490,1560)); arc(490,1560,112,112,-1.87,-1.87+2*pi,70); go([(457,1453),(520,1445),(590,1500),(610,1610),(650,1672),(700,1676)])
    go([(700,1676),(870,1680),(1010,1660),(960,1640),(900,1650)]); go([(900,1650),(930,1590),(945,1490),(948,1440)]); go([(948,1440),(1010,1430),(1035,1490),(1000,1550),(940,1560)]); go([(940,1560),(948,1490),(948,1440),(840,1462),(725,1440),(735,1540),(770,1640),(840,1656),(900,1650)]); 
    go([(900,1650),(840,1656),(770,1640),(735,1540),(725,1440),(840,1420),(850,1390),(820,1340),(855,1290)]); go([(855,1290),(800,1245),(768,1205),(778,1172),(812,1165),(848,1190),(855,1207),(862,1190),(898,1165),(932,1172),(942,1205),(910,1245),(855,1290)])
    n2=next(i for i,q in enumerate(seg) if np.allclose(q[0],(80,1560))); seg[n2:]=[q+[0,80] for q in seg[n2:]]; seg.insert(n2,np.array([(80,1560),(80,1640)],float))
    P=np.concatenate(seg); keep=np.r_[True,np.hypot(*np.diff(P,axis=0).T)>.4]; P=P[keep]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    pp=paper((226,238,246),7,9); ink=C('1d2433'); rd=C('d8452f'); s0=.4; T_=10.6
    cur=lambda u:np.array([np.interp(u*d[-1],d,P[:,k]) for k in(0,1)])
    cam=[None]; 
    def frame(t):
        u=float(np.clip((t-s0)/T_,0,1)); u=u*.92+.08*s_(0,1,u); q=cut(P,u); tip=q[-1]
        out=s_(10.6,12.0,t); z=2.15*(1-out)+1*out; tg=np.array([tip[0]+0,tip[1]]); cam[0]=tg if cam[0] is None else cam[0]*.93+tg*.07
        c=cam[0]*(1-out)+np.array([540,960])*out; c=np.array([np.clip(c[0],540/z,W-540/z),np.clip(c[1],960/z,H-960/z)]); f=lambda p:(np.asarray(p)-c)*z+[540,960]
        M=np.array([[z,0,540-c[0]*z],[0,z,960-c[1]*z]]); img=cv2.warpAffine(pp,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        line(img,f(q),ink,7.5*z**.8); L=d[-1]*u; hs=d[-1]-560
        if L>hs: h_=P[(d>hs)&(d<=L)]; line(img,f(h_),rd,8.5*z**.8)
        if t<11 and u<1:
            x,y=f(tip); a=-.9+math.sin(t*9)*.05; dr=np.array([math.cos(a),math.sin(a)]); n=np.array([-dr[1],dr[0]]); o=np.array([x,y])
            poly(img,[o,o+dr*46+n*17,o+dr*46-n*17],C('e8c79a')); poly(img,[o,o+dr*17+n*6.5,o+dr*17-n*6.5],ink); poly(img,[o+dr*46+n*17,o+dr*380+n*17,o+dr*380-n*17,o+dr*46-n*17],C('f0b323')); poly(img,[o+dr*46+n*5,o+dr*380+n*5,o+dr*380-n*17,o+dr*46-n*17],C('d8952a')); poly(img,[o+dr*380+n*17,o+dr*430+n*17,o+dr*430-n*17,o+dr*380-n*17],C('e07a6a'))
        if t>11.8: txt(img,'한 번도 떼지 않고, 하루',112,540,215,ink,PEN,rv=s_(11.8,13.2,t))
        return img
    au=Audio(DUR,47); mel=[60,64,67,72,71,67,64,67,69,72,76,74,72,69,67,64,65,69,72,77,76,72,69,67,65,64,62,67,71,74,72,76]
    for i in range(32): au.pluck(.5+i*.32,mel[i],.2,1.6,pan=math.sin(i/2)*.4)
    au.noise(.4,10.2,.028,1500,5000,env=lambda x:.6+.4*np.sin(x*14)*np.sin(x*5.3))
    for i,n in enumerate([60,64,67,72,76,79,84]): au.pluck(11+i*.1,n,.2,3)
    run('47-oneline',DUR,frame,au)
if __name__=='__main__':
    n=sys.argv.pop(1); {'cubism':cubism,'bauhaus':bauhaus,'nouveau':nouveau,'exposure':exposure,'oneline':oneline}[n]()
