#!/usr/bin/env python3
"""37 스프라이트 스태킹 · 38 뜨개 · 40 분필 · 41 핀스크린 · 52 밤기차 창밖.  python3 craft.py <이름> [--stills 3,6]"""
from kit import *
# ---------- sprite stacking ----------
def stack():
    DUR=13.0; w,h=180,320
    def vox(D,Hh,Ww): return np.zeros((Hh,D,Ww,4),np.uint8)
    def bx(v,z0,z1,y0,y1,x0,x1,c): v[z0:z1,y0:y1,x0:x1]=(*C(c),255)
    def truck():
        v=vox(14,13,26)
        for x in (4,18):
            for y in (0,12): bx(v,0,4,y,y+2,x,x+4,'20202c')
        bx(v,2,4,1,13,1,25,'3a3a4c'); bx(v,4,8,1,13,0,17,'d9594c'); bx(v,5,8,2,12,1,16,'8a5a3a')
        bx(v,4,8,1,13,17,26,'e8705c'); bx(v,8,11,1,13,17,24,'bfe8ff'); bx(v,8,11,3,11,18,23,'e8705c'); bx(v,11,12,1,13,17,24,'f28a70')
        bx(v,5,6,2,4,25,26,'fff2a8'); bx(v,5,6,10,12,25,26,'fff2a8')
        for i,(y,x) in enumerate([(3,3),(3,8),(7,5),(7,11),(9,2),(3,12)]): bx(v,8,11 if i%2 else 10,y,y+4,x,x+4,['ffb84a','7ac46a','ffb84a','e85a7a'][i%4])
        return v
    def house(c='f2dcb4',r='b8503f'):
        v=vox(20,24,22); bx(v,0,12,2,18,2,20,c); bx(v,3,12,3,17,3,19,c)
        for x in (5,13): bx(v,5,9,17,18,x,x+4,'ffd76a'); bx(v,5,9,2,3,x,x+4,'ffd76a')
        bx(v,0,7,17,19,9,12,'7a4a32'); bx(v,5,9,7,11,19,20,'ffd76a'); bx(v,5,9,7,11,2,3,'ffd76a')
        for k in range(9): bx(v,12+k,13+k,1+k,19-k,1,21,r if k%2 else 'c9614d')
        bx(v,14,23,4,7,15,18,'8a4438'); return v
    def tree(seed):
        r=np.random.default_rng(seed); v=vox(15,22,15); bx(v,0,7,6,9,6,9,'7a5236'); yy,xx=np.mgrid[:15,:15]-7
        for z in range(6,22):
            R=6.8*math.sin(math.pi*min(1,(z-5)/17*.93+.05))**.7; m=np.hypot(yy,xx)+r.random((15,15))*1.6<R
            v[z][m]=(*C('4f9d5a' if z<13 else '6cbb62' if z<18 else '9ad672'),255)
        return v
    def lamp():
        v=vox(5,18,5); bx(v,0,14,2,3,2,3,'3a3a4c'); bx(v,14,17,1,4,1,4,'ffe9a0'); bx(v,17,18,1,4,1,4,'3a3a4c'); return v
    def draw(img,v,x,y,ang,sc=1,gap=1.0,n=None,sq=.72):
        Z,D,Wd,_=v.shape; R=int(math.hypot(D,Wd)/2*sc)+2; ca,sa=math.cos(ang)*sc,math.sin(ang)*sc
        M=np.array([[ca,-sa,R-ca*(Wd-1)/2+sa*(D-1)/2],[sa*sq,ca*sq,R-(sa*(Wd-1)/2+ca*(D-1)/2)*sq]])
        for z in range(Z if n is None else min(Z,n)):
            if not v[z,...,3].any(): continue
            for sub in range(max(1,int(sc)) if gap<=1.01 else 1):
                L=cv2.warpAffine(v[z],M,(2*R,2*R),flags=cv2.INTER_NEAREST)
                yy=int(round(y-z*gap*sc-sub))-R; xx=int(round(x))-R
                a0,b0=max(0,yy),max(0,xx); a1,b1=min(h,yy+2*R),min(w,xx+2*R)
                if a1<=a0 or b1<=b0: continue
                P=L[a0-yy:a1-yy,b0-xx:b1-xx]; m=P[...,3]>0; k=.72+.34*z/Z+(.06 if sub else 0)
                img[a0:a1,b0:b1][m]=np.clip(P[...,:3][m]*k,0,255)
    T=truck(); objs=[(house(),-26,-18,.3),(house('cfe0ea','4a6f9c'),30,-22,-.5),(tree(1),4,-34,0),(tree(2),-48,8,0),(tree(3),46,10,0),(tree(4),-8,36,0),(tree(5),30,34,0),(tree(6),-34,34,0),(lamp(),0,-8,0),(lamp(),14,20,0)]
    def frame(t):
        img=np.zeros((h,w,3),np.uint8); img[:]=C('5ec4c8')
        for i in range(60):
            x=(i*37+int(t*5))%w; y=(i*71)%h; img[y,x:x+3+(i%4)]=C('8fe0dc')
        if t<6:
            img[:]=C('27304f')
            for i in range(0,h,16): img[i]=C('303b60')
            for i in range(0,w,15): img[:,i]=C('303b60')
            n=int(max(0,t-.4)*4.6)+1; gap=1+3.2*(1-s_(3.7,4.5,t)); yb=218-(1-s_(3.7,4.5,t))*-25
            cv2.ellipse(img,(90,int(yb)+2),(52,30),0,0,360,C('1b2140'),-1)
            draw(img,T,90,yb,t*1.0+.4,3,gap,n)
        else:
            u=back((t-6)/.7); a=t*.42; ca,sa=math.cos(a),math.sin(a); R=int(74*u)
            for k,c in enumerate(['2f8f9a','8a6a48','a98258','e8d49a']): cv2.ellipse(img,(90,192-k*4+8),(R+(4 if k==0 else 0),int(R*.72)+(4 if k==0 else 0)),0,0,360,C(c),-1)
            cv2.ellipse(img,(90,184),(int(R*.93),int(R*.67)),0,0,360,C('8ccc6a'),-1)
            cv2.ellipse(img,(90,184),(int(R*.70),int(R*.504)),0,0,360,C('d8c49a'),6)
            L=[]
            for i,(v,x,y,r) in enumerate(objs):
                k=back((t-6.3-i*.13)/.45)
                if k>0: 
                    if 3<=i<8: x,y=x*1.28,y*1.28
                    if i<2: x,y=x*.8,y*.8
                    L.append((x*sa+y*ca,x*ca-y*sa,v,a+r,k))
            q=-t*1.15; x,y=52*math.cos(q),52*math.sin(q); L.append((x*sa+y*ca,x*ca-y*sa,T,a+q-math.pi/2,.62*back((t-7.4)/.4) if t>7.4 else 0))
            for d,sx,v,ang,k in sorted(L,key=lambda e:e[0]):
                if k<=0: continue
                X,Y=90+sx,184+d*.72; cv2.ellipse(img,(int(X),int(Y)+1),(int(v.shape[2]*.42*k),int(v.shape[1]*.3*k)),0,0,360,C('5f9a54'),-1)
                draw(img,v,X,Y,ang,k)
        big=cv2.resize(img,(W,H),interpolation=cv2.INTER_NEAREST)
        if t<6: txt(big,'납작한 그림 13장을',96,540,330,C('ffffff'),a=s_(.4,1,t)); txt(big,'쌓으면 트럭이 된다',96,540,450,C('ffd76a'),a=s_(3.7,4.4,t))
        else: txt(big,'그림을 쌓아 만든 마을',104,540,360,C('ffffff'),rv=s_(8.6,9.8,t))
        return big
    au=Audio(DUR,37); au.pad(0,DUR,[48,55,64],.03)
    for i in range(13): au.pluck(.5+i*.22,60+[0,2,4,5,7,9,11,12,14,16,17,19,21][i],.16,.7)
    au.noise(3.8,.8,.12,300,2500,env=lambda x:(x/.7)**2*(x<.7)); au.pluck(4.5,48,.35,1.2)
    for i in range(10): au.pluck(6.3+i*.13,[72,76,79,84,88][i%5],.12,.7,pan=math.sin(i)*.5)
    for i in range(22): au.pluck(7.8+i*.22,[72,76,79,76,74,77,81,77][i%8],.11,.8,pan=math.sin(i)*.3)
    run('37-spritestack',DUR,frame,au)
# ---------- knit ----------
CW,RP=20,17
def knit_maps(cw=CW,rp=RP,seed=3):
    yy,xx=np.mgrid[:H,:W].astype(np.float32); col=(xx//cw).astype(np.int32); lx=(xx%cw)/cw-.5
    s=rp*1.5; q=(yy+s*2*np.abs(lx)*.9)/rp; row=np.floor(q).astype(np.int32); u=q-row
    leg=np.abs(lx)*2
    hgt=np.clip(np.sin(np.pi*np.clip(leg,0.02,.98)),0,1)**.55*np.clip(np.sin(np.pi*(u*.86+.07)),0,1)**.6
    tw=np.sin((u*2.2+leg*1.6)*np.pi*2.2)*.09
    light=.38+.72*hgt+tw*hgt+(.10*(u<.45)-.05)*hgt
    r=np.random.default_rng(seed); fib=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),1.1)*.16
    return row,col,(light+fib*hgt)[...,None]
def knit():
    DUR=12.0; row,col,sh=knit_maps(); nr,nc=int(row.max())+1,int(col.max())+1
    bgc=['1f2f55','c8414b','f3ead8','e9b44c','4f8f7a','8b5a3c']
    def low(t):
        g=np.zeros((nr,nc,3),np.uint8); g[:]=C('24365f')
        for r0 in (3,nr-15):       # 페어아일 띠
            for k in range(12):
                for x in range(nc):
                    m=(x%9)-4; c=None
                    if k in(0,11): c='f3ead8' if x%2 else 'c8414b'
                    elif k in(1,10): c='c8414b'
                    elif abs(m)+abs(k-5.5)<=4: c='f3ead8'
                    elif abs(m)+abs(k-5.5)<=5: c='e9b44c'
                    else: c='c8414b'
                    g[r0+k,x]=C(c)
        cv2.circle(g,(42,34),6,C('f7e6b0'),-1); cv2.circle(g,(45,32),5,C('24365f'),-1)
        yb=nr-16; cv2.ellipse(g,(12,yb+8),(34,20),0,180,360,C('dfe8ee'),-1); cv2.ellipse(g,(46,yb+8),(28,14),0,180,360,C('f6f5ee'),-1); g[yb-6:yb+1]=C('f6f5ee')
        for x,y,s in [(6,yb-10,9),(47,yb-7,11)]:
            for k in range(s*2): hw=(k%6)//2+k//5; g[max(0,y-s*2+k),max(0,x-hw):x+hw+1]=C('4f8f7a' if k%6<5 else '3b7263')
            g[y:y+3,x:x+2]=C('8b5a3c')
        live=t>6
        for i in range(46):
            x=int((i*17+math.sin(t*.9+i)*1.5*live)%nc); y=int((i*29+(t*7*live))%(nr-34))+16
            if y<yb-4 and tuple(g[y,x])==C('24365f'): g[y,x]=C('f3ead8')
        # 양
        j=abs(math.sin((t-6.3)*3.2))*9 if 6.3<t<10.3 else 0; x,y=26,int(yb-13-j)
        ld=0 if j<2 else 2
        for dx in(-6,-3,4,7): g[y+6:y+12-ld//2,x+dx:x+dx+2]=C('3b3340')
        for dx,dy,r in [(-6,0,5),(0,-2,6),(6,0,5),(-3,3,5),(4,3,5)]: cv2.circle(g,(x+dx,y+dy),r,C('fbf6ea'),-1)
        cv2.ellipse(g,(x+12,y-4),(4,5),0,0,360,C('3b3340'),-1); g[y-10:y-8,x+10:x+15]=C('fbf6ea'); g[y-6:y-4,x+6:x+9]=C('3b3340')
        bl=int(t*30)%80<5; 
        if not bl: g[y-5,x+13]=C('ffffff'); g[y-5,x+11]=C('ffffff')
        g[y-2,x+14]=C('e88a90')
        if t>8.2:
            k=int((t-8.2)*7)
            for hx,hy in [(0,0),(1,0),(3,0),(4,0),(-1,1),(0,1),(1,1),(2,1),(3,1),(4,1),(5,1),(0,2),(1,2),(2,2),(3,2),(4,2),(1,3),(2,3),(3,3),(2,4)]:
                Y=y-20-min(k,7)+hy; g[Y,x+hx]=C('e8505e')
        return g
    table=grad([(0,'c79a68'),(1,'a97a4c')]).astype(np.float32); gr=cv2.resize(noise(60,W,18,4,3),(W,H))-.5; table=np.clip(table*(1+gr[...,None]*.5),0,255).astype(np.uint8)
    tl=text_layer('한 코씩, 겨울',GAE,132,C('fff6df'),540,365)
    def frame(t):
        done=s_(.2,5.6,t)*(nr+1) if t<5.6 else nr+9
        g=low(t); img=g[np.clip(row,0,nr-1),col]
        if t>8.4: img=img.copy(); put_text(img,tl,s_(8.4,9.6,t))
        img=np.clip(img*sh,0,255).astype(np.uint8)
        if done<nr+4:
            top=nr-done; m=row<top
            shd=np.clip((row-top)/3+1.0,0,1); y0=int(top*RP)-8
            tb=table.copy(); cv2.line(tb,(0,y0+20),(W,y0+20),C('7a5230'),26); img[m]=cv2.GaussianBlur(tb,(0,0),5)[m] if y0>0 else tb[m]
            fx=(t*2.4)%1; X=int((fx if int(t*2.4)%2 else 1-fx)*W)
            if y0>-60:
                for x in range(8,W,CW): ell(img,x+2,y0-2,7,17,0,mix(C('24365f'),C('ffffff'),.25),5)
                for dy,c in ((3,'6b4526'),(0,'e3b77d')): line(img,[(-20,y0-8+dy),(W+20,y0+2+dy)],C(c),20)
                line(img,[(-20,y0-12),(W+20,y0-3)],C('fbe0b4'),4)
                line(img,[(X-260,y0-190),(X+34,y0+22)],C('8a5c34'),20); line(img,[(X-262,y0-194),(X+30,y0+16)],C('e3b77d'),14); circ(img,X-268,y0-198,24,C('c8414b'))
                line(img,spline([(X+20,y0+8),(X+140,y0-70),(X+120,y0-240),(X+330,y0-420),(X+260,y0-800)]),C('c8414b'),9)
        return img
    au=Audio(DUR,38); music(au,DUR,[67,0,71,74,0,71,69,0,72,76,0,72],.32,.4,.12,1.8,(43,50,59))
    for i in range(44): au.noise(.25+i*.12,.035,.13,2500,6500,env=lambda x:np.exp(-x*120),pan=math.sin(i)*.6)
    for i in range(4): au.pluck(6.3+(i+1)*.98-.05,43,.2,.4)
    run('38-knit',DUR,frame,au)
# ---------- chalk ----------
def chalk():
    DUR=13.0; r=np.random.default_rng(40)
    base=np.zeros((H,W,3),np.float32); base[:]=C('23262e'); fine=noise(H,W,3,1,2); mid=noise(H,W,9,2,3); base+=((mid-.5)*14+(noise(H,W,260,3,2)-.5)*18)[...,None]
    grain=np.clip((fine*.65+mid*.35-.40)*5.2,0,1); S=[]
    def st(t,p,c,w,a=.8): S.append((t,np.array(p,float),C(c),w,a))
    sky=['3f3a78','5a478f','8a559c','c0628f','e87a7a','f79a62','ffc06a','ffdc8c']
    n=0
    for b in range(26):               # 하늘: 가로로 문지른 결
        y=70+b*40; c=sky[min(7,int(b/26*8))]
        for k in range(9):
            x=r.uniform(-80,900); L=r.uniform(260,520); yy=y+r.uniform(-26,26); st(.3+b*.085+k*.012,[(x,yy),(x+L*.5,yy+r.uniform(-12,12)),(x+L,yy+r.uniform(-8,8))],c if r.random()<.75 else sky[min(7,int(b/26*8)+1)],int(r.uniform(20,40)),.62)
    for k in range(34):               # 해
        a=k*.42; R=6+k*3.7; st(2.6+k*.02,[(600+math.cos(a+q)*R,1000+math.sin(a+q)*R) for q in np.linspace(0,1.6,8)],'fff1b8',24,.9)
    for b in range(13):
        for k in range(9):
            y=1140+b*34+r.uniform(-12,12); x=r.uniform(-60,1000); L=r.uniform(140,360); st(3.3+b*.07+k*.01,[(x,y),(x+L/2,y+r.uniform(-7,7)),(x+L,y)],['3d4f8c','4a6aa0','355a8a','6f6aa8'][int(r.integers(4))],int(r.uniform(16,30)),.7)
    for k in range(40):
        y=1135+k*10; hw=30+k*4*r.uniform(.4,1); x=600+r.uniform(-20,20); st(4.2+k*.018,[(x-hw,y),(x+hw,y+r.uniform(-4,4))],'ffc98a',11,.85)
    hill=lambda x:1560-120*math.exp(-((x-160)/330)**2)-40*math.sin(x/260)
    for k in range(330):
        x=r.uniform(-40,1100); y=hill(x)+r.uniform(0,1)**.8*(1960-hill(x)); L=r.uniform(50,110); st(5.0+k*.0045,[(x,y+L*.5),(x+r.uniform(-14,14),y),(x+r.uniform(-30,30),y-L*.35)],['3c7a62','56976a','86b56c','2f6358'][int(r.integers(4))],int(r.uniform(14,28)),1.15)
    for k in range(60):
        x=r.uniform(20,1060); y=hill(x)+r.uniform(60,340); st(6.2+k*.012,[(x,y),(x+3,y+3)],['f7a8b8','ffe08a','ffffff'][k%3],int(r.uniform(9,18)),1)
    # 언덕 위 아이와 연줄
    kx,ky=215,1395
    st(6.9,[(kx,ky),(kx,ky+62)],'10131a',34,1.6); st(6.95,[(kx-9,ky+60),(kx-14,ky+112)],'10131a',13,1.6); st(6.98,[(kx+9,ky+60),(kx+16,ky+112)],'10131a',13,1.6)
    st(7.0,[(kx-2,ky-34),(kx+4,ky-34)],'10131a',46,1.6); st(7.05,[(kx+8,ky+12),(kx+52,ky-22)],'10131a',12,1.6); st(7.1,[(kx-26,ky-44),(kx+34,ky-44)],'d9534f',13,1.2); st(7.12,[(kx-14,ky-56),(kx+18,ky-56)],'d9534f',22,1.2)
    S.sort(key=lambda s:s[0]); cv=base.copy(); i=[0]
    def apply(img,p,c,w,a,g=grain):
        x0,y0=np.floor(p.min(0)-w-3).astype(int); x1,y1=np.ceil(p.max(0)+w+3).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
        if x1<=x0 or y1<=y0: return
        m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.polylines(m,[I(p-[x0,y0])],False,255,int(w),A,4)
        k=np.clip(cv2.GaussianBlur(m,(0,0),1.6).astype(np.float32)/255*np.clip(g[y0:y1,x0:x1]*a+max(0,a-1),0,1),0,1)[...,None]; R=img[y0:y1,x0:x1]; R[:]=R*(1-k)+np.array(c,np.float32)*k
    yy,xx=np.mgrid[:H,:W].astype(np.float32); maps=[]
    for s in range(3): maps.append((xx+(noise(H,W,60,50+s,2)-.5)*7,yy+(noise(H,W,60,60+s,2)-.5)*7))
    tl=text_layer('놓치지 마, 오늘의 노을',PEN,128,C('fff8ea'),540,300)
    def frame(t):
        while i[0]<len(S) and S[i[0]][0]<=t: _,p,c,w,a=S[i[0]]; apply(cv,p,c,w,a); i[0]+=1
        im=cv.copy()
        if t>7.2:                        # 연
            u=s_(7.2,9.2,t); X=267+u*430+math.sin(t*1.7)*40; Y=1370-u*760+math.sin(t*2.3)*34; an=math.sin(t*1.7+1)*.25
            line_=spline([(267,1372),((267+X)/2+50,(1372+Y)/2+90),(X,Y)],14); apply(im,line_,C('fff8ea'),4,1.4)
            R=lambda x,y:(X+x*math.cos(an)-y*math.sin(an),Y+x*math.sin(an)+y*math.cos(an))
            for q in np.linspace(-1,1,9): apply(im,np.array([R(q*50,-78*(1-abs(q))),R(q*50,96*(1-abs(q)))]),C('ff6b5e' if q<0 else 'ffd35a'),17,1.25)
            apply(im,np.array([R(0,-80),R(0,98)]),C('fff8ea'),5,1.5)
            apply(im,np.array([R(math.sin(k*.8-t*6)*16,98+k*13) for k in range(14)]),C('ffb0c0'),8,1.4)
        if t>5:
            for k in range(26): 
                y=1150+k*16; hw=(20+k*3)*(.5+.5*math.sin(t*3+k*1.9)); apply(im,np.array([(600-hw,y),(600+hw,y)]),C('fff0c0'),7,.9)
            for k in range(4):
                bx_,by=(200+k*70+t*34)%1200-50,820+k*31+math.sin(t+k)*12; f=math.sin(t*7+k)*13; apply(im,np.array([(bx_-28,by-f),(bx_,by),(bx_+28,by-f)]),C('2b2440'),7,1.5)
        mx,my=maps[int(t*7)%3]; im=cv2.remap(np.clip(im,0,255).astype(np.uint8),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        if t>9.2:
            m,x,y,c=tl; g=grain[y:y+m.shape[0],x:x+m.shape[1]]; put_text(im,((m*np.clip(g*1.5+.25,0,1)).astype(np.uint8),x,y,c),s_(9.2,10.8,t))
        return im
    au=Audio(DUR,40); music(au,DUR,[64,67,71,0,69,67,0,62,64,0,59,0],.42,1,.13,2.2,(40,47,55,59))
    for k in range(50):
        t0=.3+k*.135; au.noise(t0,.13,.10 if k<48 else .05,1800,6500,env=lambda x:np.sin(np.pi*np.clip(x/.13,0,1)),pan=math.sin(k)*.5)
    au.noise(6,7,.03,200,900,env=lambda x:.5+.5*np.sin(x*1.6))
    run('40-chalk',DUR,frame,au)
# ---------- pinscreen ----------
def pins():
    DUR=13.0; gx,gy=108,192; sp=10
    P=[(c*sp+(sp/2 if r%2 else 0)+2,r*sp+5) for r in range(gy) for c in range(gx)]; P=np.array(P,float)
    jit=np.random.default_rng(4).normal(0,.7,P.shape); P=P+jit; ix=np.clip((P[:,0]/sp).astype(int),0,gx-1); iy=np.clip((P[:,1]/sp).astype(int),0,gy-1)
    k=4; w,h=gx*k,gy*k; n1=noise(h,w*3,60,5,4)
    def B(): return np.full((h,w),.80,np.float32)
    def moon(t):
        g=B(); yy,xx=np.mgrid[:h,:w]; d=np.hypot(xx-216,yy-330); g[:]=.93-.45*np.exp(-np.clip(d-120,0,None)/95); cv2.circle(g,(216,330),120,.04,-1)
        for x,y,r,c in [(180,300,26,.16),(250,350,34,.15),(215,400,18,.18),(255,270,15,.14)]: cv2.circle(g,(x,y),r,c,-1)
        off=int(t*30)%w; c=n1[:,off:off+w]; m=np.clip((c-.52)*7,0,1)*np.clip((yy-300)/160,0,1); return g*(1-m*.75)+.55*m*.75
    def eye(t):
        g=B(); yy,xx=np.mgrid[:h,:w].astype(np.float32); g[:]=.42+.18*np.cos((yy-380)/120); op=1-.94*max(0,1-abs(t-6.1)/.22)
        u=np.clip((xx-216)/185,-1,1); lid=112*op*(1-u*u); up=yy>384-lid; dn=yy<384+lid*.72; m=(up&dn&(abs(xx-216)<185)); g[m]=.06+.12*np.abs(u[m])
        lx=216+math.sin((t-4.6)*2.2)*26; d=np.hypot(xx-lx,yy-376); ir=m&(d<82); g[ir]=.52+.2*np.sin(np.arctan2(yy-376,xx-lx)[ir]*26)*(d[ir]/82); g[m&(d<38)]=.98; g[m&(d>76)&(d<84)]=.9; g[m&(np.hypot(xx-lx+22,yy-350)<14)]=.0
        e=np.abs(yy-(384-lid))<7; g[e&(abs(xx-216)<185)]=.97
        for q in np.linspace(-1,1,17): x=216+q*170; y=384-112*op*(1-(q*170/185)**2); cv2.line(g,(int(x),int(y)),(int(x+q*46),int(y-44*op+10*(1-op)*3)),.97,5)
        cv2.polylines(g,[np.array([(216+q*205,250+40*q*q-10*math.sin(q*2)) for q in np.linspace(-1,1,30)],np.int32)],False,.93,26); return g
    def bird(t):
        yy,xx=np.mgrid[:h,:w]; g=(.10+.42*yy/h).astype(np.float32)
        for i,(bx,by,s) in enumerate([(216,330,1.0),(90,520,.42),(340,560,.36),(320,170,.34)]):
            f=math.sin(t*6.5+i*1.3); X=bx+math.sin(t+i)*8; Y=by-f*12*s
            for sd in(-1,1):
                p=spline([(X,Y-14*s),(X+sd*80*s,Y-(40+85*f)*s),(X+sd*195*s,Y-(8+150*f)*s),(X+sd*150*s,Y+(26-70*f)*s),(X+sd*90*s,Y+(38-26*f)*s),(X,Y+34*s)],10); cv2.fillPoly(g,[p.astype(np.int32)],.93)
            cv2.ellipse(g,(int(X),int(Y+6*s)),(int(24*s),int(66*s)),0,0,360,.99,-1); cv2.circle(g,(int(X),int(Y-62*s)),int(18*s),.99,-1)
            cv2.fillPoly(g,[np.array([(X-26*s,Y+110*s),(X+26*s,Y+110*s),(X,Y+40*s)],np.int32)],.99)
        return g
    def tone(t):
        if t<3.3: a=moon(t); b=None
        elif t<4.4: a,b,u=moon(t),eye(t),s_(3.3,4.4,t)
        elif t<7.2: a=eye(t); b=None
        elif t<8.3: a,b,u=eye(t),bird(t),s_(7.2,8.3,t)
        else: a=bird(t); b=None
        if b is None: g=a
        else:
            yy=np.linspace(0,1,h)[:,None]; q=np.clip((u*1.5-yy*.5)*1,0,1); g=a*(1-q)+b*q+.35*np.sin(np.pi*q)*np.sin(yy*50-t*9)*.6
        return np.clip(cv2.GaussianBlur(g.astype(np.float32),(0,0),2.2),0,1)
    bgp=np.clip(np.array(C('f4f1ea'),np.float32)+(noise(H,W,3,9,2)[...,None]-.5)*10,0,255).astype(np.uint8)
    dr=np.array([.80,.60])
    def frame(t):
        g=tone(t)*s_(0,1.2,t); v=cv2.resize(g,(gx,gy),interpolation=cv2.INTER_AREA)[iy,ix]
        img=bgp.copy(); L=(v**1.15)*19
        a=np.round(P*16).astype(np.int32); b=np.round((P+dr*L[:,None])*16).astype(np.int32); thick=1+(v>.22)+(v>.45)*1+(v>.66)*1+(v>.84)*1
        for th in range(1,6):
            m=thick==th
            if m.any(): cv2.polylines(img,list(np.stack([a[m],b[m]],1)),False,{1:(150,152,156),2:(112,114,120),3:(80,82,88),4:(52,52,58),5:(30,30,34)}[th],th,A,4)
        for (x,y) in (P-dr*1.0): cv2.circle(img,(int(x*16),int(y*16)),20,(238,240,244),-1,A,4)
        txt(img,'바늘 2만 개의 그림자',MJT,540,1690,C('1c1c20'),MJB,s_(9.4,10.4,t)) if t>9.4 else None
        return img
    MJT=88
    au=Audio(DUR,41); au.pad(0,DUR,[45,52,57,60],.05)
    for i,n in enumerate([69,72,76,71,74,69,67,72,76,79,77,76,72,69]): au.pluck(.8+i*.8,n,.16,3)
    for c in(3.3,7.2): au.noise(c,1.3,.16,2500,9000,env=lambda x:np.sin(np.pi*np.clip(x/1.3,0,1))*(.5+.5*np.sign(np.sin(x*170))))
    run('41-pinscreen',DUR,frame,au)
# ---------- night train window ----------
def window():
    DUR=16.0; w,h=180,320; r=np.random.default_rng(52); bay=np.tile((np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16,(h//4,w//4))
    X0,X1,Y0,Y1=16,164,52,214; WW,WH=X1-X0,Y1-Y0; LW=600
    def dith(stops,hh,ww):
        o=np.zeros((hh,ww,3),np.uint8); n=len(stops)-1
        for y in range(hh): u=y/(hh-1)*n; i=min(n-1,int(u)); o[y]=np.where((bay[y%h,:ww]<u-i)[:,None],C(stops[i+1]),C(stops[i]))
        return o
    sky1=dith(['0a0d26','121a40','1f2a5a','35407a'],WH,WW); sky2=dith(['0c0a22','1d1440','3a2258','6a3560'],WH,WW)
    def layer(): return np.zeros((WH,LW,4),np.uint8)
    def ridge(b,a,p,c,sn=None):
        L=layer(); xs=np.arange(0,LW+1,p); ys=b-r.uniform(.2,1,len(xs))*a; ys[-1]=ys[0]; top=np.interp(np.arange(LW),xs,ys)+np.round(r.normal(0,.6,LW))
        for x in range(LW):
            y=int(top[x]); L[y:,x]=(*C(c),255)
            if sn: L[y:y+max(0,int((b-a*.4-y)*.7)),x]=(*C(sn),255)
        return L
    far=ridge(100,58,40,'2c3768','aab8dc'); mid=ridge(116,24,24,'1a2348')
    snow=layer(); snow[122:]=(*C('8fa2cc'),255); snow[122:125]=(*C('c4d2ee'),255)
    for i in range(300): snow[124+int(r.integers(38)),int(r.integers(LW))]=(*C('dfe8fa'),255)
    vil=layer()
    for i in range(16):
        x=int(i*37+r.integers(12)); y=122; bw=int(r.integers(12,20)); bh=int(r.integers(7,11)); vil[y-bh:y,x:x+bw]=(*C('23284a'),255)
        for k in range(5): vil[y-bh-k,x-1+k:x+bw+1-k]=(*C('dbe5f7' if k>0 else '7f90ba'),255)
        for q in range(x+2,x+bw-3,5): vil[y-bh+3:y-bh+6,q:q+3]=(*C('ffd46a'),255)
    for i in range(46):
        x=int(r.integers(8,LW-9)); y=int(r.integers(123,130)); s=int(r.integers(9,20))
        for k in range(s): hw=int(k*.4)-(k%4==0); hw=max(0,hw); vil[y-s+k,x-hw:x+hw+1]=(*C('16233a' if k%4 else '9fb2d8'),255)
    city=layer(); cn=layer()
    for L,b,c,mx,n in ((city,128,'241c4a',80,44),(cn,132,'140f30',56,34)):
        x=0
        while x<LW-6:
            bw=int(r.integers(9,22)); bh=int(r.integers(18,mx)); L[b-bh:b,x:x+bw]=(*C(c),255)
            for yy in range(b-bh+3,b-2,4):
                for xx in range(x+2,min(LW,x+bw-2),3):
                    if r.random()<.42: L[yy:yy+2,xx]=(*C(['ffd46a','ff9f6a','8fd8ff','ffe9b0'][int(r.integers(4))]),255)
            if bh>mx*.75: L[b-bh-5:b-bh,x+bw//2]=(*C('5a4a80'),255); L[b-bh-6,x+bw//2]=(*C('ff5a6a'),255)
            x+=bw+int(r.integers(0,3))
    def put(v,L,off): P=np.take(L,(np.arange(WW)+int(off))%LW,axis=1); m=P[...,3]>0; v[m]=P[...,:3][m]
    st=[(int(r.integers(WW)),int(r.integers(70)),r.random()*6) for _ in range(70)]
    def out(t):
        c=t>9.4; v=(sky2 if c else sky1).copy()
        for x,y,p in st:
            if math.sin(t*2+p)>-.3: v[y,x]=C('fff4d0') if p>3 else C('8fa0d0')
        if not c:
            cv2.circle(v,(112,30),11,C('fff0c4'),-1); cv2.circle(v,(108,27),2,C('e3d09c'),-1); cv2.circle(v,(116,34),1,C('e3d09c'),-1)
            put(v,far,t*5); put(v,mid,t*14); put(v,snow,t*30); put(v,vil,t*34)
            v[134:138]=C('3a4a7a'); v[134]=C('6a7fb4')
            q=(t-3.6)*150                       # 건널목
            if 0<q<330:
                x=int(WW+30-q); on=int(t*4)%2
                if 0<=x<WW: 
                    cv2.line(v,(x,96),(x,150),C('d8dce8'),2); cv2.line(v,(x-7,90),(x+7,102),C('ffe07a'),2); cv2.line(v,(x+7,90),(x-7,102),C('ffe07a'),2)
                    cv2.circle(v,(x-5,109),3,C('ff4a4a' if on else '5a2030'),-1); cv2.circle(v,(x+5,109),3,C('5a2030' if on else 'ff4a4a'),-1)
                if -10<x+26<WW: cv2.rectangle(v,(x+16,124),(x+40,134),C('c8d0e0'),-1); cv2.rectangle(v,(x+20,118),(x+36,124),C('4a5a80'),-1); cv2.circle(v,(x+17,130),2,C('fff4b0'),-1)
        else:
            put(v,city,t*9); put(v,cn,t*20); v[132:]=C('1a1440')
            for y in range(132,WH):                # 강물에 비친 불빛
                src=v[max(0,132-(y-132)*2-1)]; sh=int(math.sin(y*.9+t*3)*2); rr=np.roll(src,sh,0); k=.5 if (y+int(t*6))%3 else .2; v[y]=(v[y]*(1-k)+rr*k)
            for x in range(-int(t*170)%74-74,WW,74): cv2.line(v,(x,-5),(x+74,WH-20),C('0c0922'),3); cv2.line(v,(x+74,-5),(x,WH-20),C('0c0922'),3)
            v[WH-22:WH-18]=C('0c0922')
        px=int(WW+20-(t*210)%420)
        if 0<=px<WW and not c: v[0:WH,px:px+2]=C('0a0d20'); v[20:22,max(0,px-8):px+10]=C('0a0d20')
        n=0 if c else 90
        for i in range(n):
            x=int((i*53-t*(120+i%5*30))%WW); y=int((i*37+t*(26+i%3*10))%WH); v[y,x:x+2+(i%3==0)]=C('ffffff') if i%3==0 else C('b4c4e8')
        return v
    room=np.zeros((h,w,3),np.uint8); room[:]=C('4a2c26')
    for x in range(0,w,12): room[:,x]=C('3c221f')
    room[0:14]=C('2c1a1c'); room[14:16]=C('8a5a3a')
    cv2.rectangle(room,(X0-6,Y0-6),(X1+5,Y1+5),C('8a5a3a'),-1); cv2.rectangle(room,(X0-6,Y0-6),(X1+5,Y1+5),C('b57c4c'),1); cv2.rectangle(room,(X0-2,Y0-2),(X1+1,Y1+1),C('5a3626'),-1)
    for sx in(0,1):                                 # 커튼
        for k in range(17): x=k if not sx else w-1-k; room[18:226+int(3*math.sin(k)),x]=C(['a83a44','8c2c3a','c04c50','7a2434'][k%4])
        y=150; a,b=(0,17) if not sx else (w-17,w); room[y:y+4,a:b]=C('e8b85a')
    room[232:236]=C('d09a62'); room[236:252]=C('a8703f'); room[252:]=C('2e1a1c'); 
    for x in range(5,w,23): room[238:252,x:x+9]=C('b57c4c') if x%2 else C('9a6437')
    cv2.rectangle(room,(24,252),(30,319),C('5a3626'),-1); cv2.rectangle(room,(150,252),(156,319),C('5a3626'),-1)
    def tun(t): return min(s_(7.0,7.3,t),1-s_(9.4,9.7,t))
    def frame(t):
        img=room.copy(); k=tun(t); jy=1 if (t*2.1)%1<.08 or .16<(t*2.1)%1<.22 else 0
        v=out(t)
        if k>0:
            d=np.zeros_like(v); d[:]=C('0a0810')
            for x in range(-int(t*260)%90-90,WW,90): d[30:33,max(0,x):max(0,x+16)]=C('ffb45a'); d[33:35,max(0,x-4):max(0,x+20)]=C('5a3420')
            # 유리에 비친 승객
            q=np.zeros_like(v); ell(q,100,92,17,20,0,C('8a5f50')); cv2.ellipse(q,(100,82),(20,17),0,180,360,C('4a2e30'),-1); q[80:112,80:84]=C('4a2e30'); q[80:112,116:121]=C('4a2e30'); cv2.ellipse(q,(100,162),(38,50),0,180,360,C('5a6a8a'),-1); cv2.rectangle(q,(82,108),(118,119),C('b04a4a'),-1)
            q[93:95,92:95]=C('1a1014'); q[93:95,105:108]=C('1a1014'); q[101,97:103]=C('5a2e2e'); q[84:88,20:34]=C('ffd98a')
            d=np.maximum(d,(q*.62).astype(np.uint8)); v=(v*(1-k)+d*k).astype(np.uint8)
        else:
            v[20:60,30:33]=np.clip(v[20:60,30:33].astype(int)+18,0,255); v[14:80,36:38]=np.clip(v[14:80,36:38].astype(int)+12,0,255)
        img[Y0+jy:Y1+jy,X0:X1]=v; img[Y0+jy:Y0+jy+2,X0:X1]=C('3a2420'); img[Y0:Y1,89:92]=C('8a5a3a'); img[Y0:Y1,89]=C('b57c4c')
        # 탁자: 컵, 책, 귤
        cy=214+jy; cv2.rectangle(img,(118,cy),(136,cy+19),C('f2ead8'),-1); cv2.rectangle(img,(118,cy+7),(136,cy+10),C('c8504a'),-1); cv2.ellipse(img,(138,cy+9),(5,6),0,-90,90,C('f2ead8'),2); cv2.rectangle(img,(120,cy),(134,cy+1),C('5a3426'),-1); img[cy:cy+19,134:137]=C('cfc4b0')
        for q in range(16):
            u=(t*.45+q/16)%1; x=int(127+math.sin(u*9+q*2)*4*u+math.sin(q)*3); y=int(cy-2-u*34)
            if (x+y)%2==0: img[y,x]=np.clip(img[y,x].astype(int)+int(90*(1-u)),0,255); img[y,x+1]=np.clip(img[y,x+1].astype(int)+int(60*(1-u)),0,255)
        cv2.rectangle(img,(38,227+jy),(78,232),C('3a5a8a'),-1); cv2.rectangle(img,(40,223+jy),(76,227+jy),C('efe4cc'),-1); cv2.rectangle(img,(38,220+jy),(78,222+jy),C('4a6fa5'),-1)
        for ox,oy in ((90,227),(100,228),(95,220)): cv2.circle(img,(ox,oy+jy),5,C('f2913a'),-1); img[oy+jy-3,ox-2]=C('ffd08a'); img[oy+jy-5,ox]=C('4f7a3a')
        # 창 밖 빛이 탁자에
        amb=(.80+.10*math.sin(t*1.3)) if k<.5 else .66; warm=np.array([.86,.95,1.05]); M=np.ones((h,w),np.float32)*amb; M[Y0:Y1,X0:X1]=1; img=np.clip(img*M[...,None]*np.where(M[...,None]<1,warm,1),0,255).astype(np.uint8)
        big=cv2.resize(img,(W,H),interpolation=cv2.INTER_NEAREST); txt(big,'도착할 때까지, 창밖만',92,540,1700,C('ffe9c0'),a=s_(11.6,12.8,t)); return big
    au=Audio(DUR,52); mel=[69,0,72,76,74,0,72,0,69,0,67,69,64,0,0,0,69,0,72,76,79,0,76,0,74,72,69,0,72,0,0,0]
    def sq(at,m,g=.05,d=.5):
        n=int(d*SR); x=np.arange(n)/SR; f=440*2**((m-69)/12); y=2*np.abs(2*((f*x)%1)-1)-1; au.put(at,(y*np.exp(-x*4.5)).astype(np.float32),math.sin(m)*.3,g)
    for i in range(62):
        if mel[i%32]: sq(.4+i*.24,mel[i%32],.11,.9)
    for i in range(16): sq(.4+i*.96,[45,41,48,43][i%4],.12,1.2)
    au.noise(0,DUR,.045,60,260,env=lambda x:1+1.6*((x>7.1)&(x<9.5)))
    for i in range(34):
        for d in(0,.09): au.noise(i/2.1+d,.07,.11,120,900,env=lambda x:np.exp(-x*55))
    for i in range(11): 
        t0=3.7+i*.25; g=.07*math.exp(-((t0-4.7)/.7)**2)+.008; f=88 if t0<4.7 else 86; au.pluck(t0,f+(i%2)*0,g,.35,pan=max(-.8,min(.8,(4.7-t0)*.8)))
    au.noise(6.9,.6,.2,80,500,env=lambda x:np.exp(-x*6)); au.noise(9.4,.7,.12,400,4000,env=lambda x:np.exp(-x*6))
    run('52-nighttrain',DUR,frame,au)
if __name__=='__main__':
    n=sys.argv.pop(1); {'stack':stack,'knit':knit,'chalk':chalk,'pins':pins,'window':window}[n]()
