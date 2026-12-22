from common import *
DUR=14.0
def C(h): return (int(h[4:6],16),int(h[2:4],16),int(h[0:2],16))
rng=np.random.default_rng(5)
A=cv2.LINE_AA
items=[]  # (group, polygon or polyline, fill, closed, width)
def P(pts,fill=None,closed=True,w=4,g=0): items.append((g,np.array(pts,np.float32),C(fill) if fill else None,closed,w))
def R(x,y,w,h,fill=None,lw=4,g=0): P([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],fill,True,lw,g)
def circ(x,y,r,fill=None,w=4,g=0,n=40): P([(x+r*np.cos(a),y+r*np.sin(a)) for a in np.linspace(-1.6,4.7,n)],fill,True,w,g)
GY=1440
# 0: far buildings
for x,y,w,c in [(-20,520,210,'26305a'),(190,640,170,'2f3a66'),(760,560,180,'2c3560'),(940,450,170,'232c52')]:
    R(x,y,w,GY-y,c,3,0)
    for j in range(int((760-y+300)//110)):
        for i in range(2):
            R(x+30+i*(w-100),y+40+j*110,42,54,'39436f',2,0)
# 1: shop
R(170,800,740,640,'8a4b3c',5,1)
P([(140,800),(940,800),(900,715),(180,715)],'3b2b36',True,5,1)
for i in range(1,11): P([(180+i*65.5,715),(140+i*72.7,800)],None,False,2,1)
R(300,590,480,115,'f3e3c3',5,1)
for i in range(9):
    x=170+i*82.2
    P([(x,860),(x+82.2,860),(x+82.2,935),(x+62,958),(x+41,964),(x+20,958),(x,935)],'c4453a' if i%2==0 else 'f1e6d0',True,4,1)
R(215,1000,440,300,'ffd88a',5,1)
for x in (362,508): P([(x,1000),(x,1300)],None,False,4,1)
R(200,1300,470,34,'5a342c',4,1)
# bowls & jars in window
for x in (270,400,560):
    P([(x-38,1262),(x+38,1262),(x+24,1298),(x-24,1298)],'f4efe6',True,4,1)
R(700,1000,170,440,'5b3027',5,1); R(722,1025,126,200,'ffc870',4,1)
circ(720,1260,9,'e8b84a',3,1,14)
P([(740,1090),(830,1090)],None,False,3,1)
# 2: lanterns, lamp, props
for x in (235,845):
    P([(x,865),(x,975)],None,False,3,2)
    P([(x-30,975),(x+30,975),(x+46,1005),(x+46,1060),(x+30,1090),(x-30,1090),(x-46,1060),(x-46,1005)],'e8552f',True,4,2)
    for k in (-18,18): P([(x+k,977),(x+k*1.3,1032),(x+k,1088)],None,False,2,2)
    R(x-16,1090,32,14,'2b2430',3,2)
P([(1000,GY),(1000,700),(985,665),(940,655),(905,668)],None,False,11,2)
P([(880,668),(930,668),(945,705),(866,705)],'ffe9a8',True,4,2)
R(40,1130,150,310,'3f7f86',5,2); R(58,1150,114,160,'cfeee8',4,2)
for r_ in range(3):
    for c_ in range(3): R(68+c_*34,1162+r_*50,22,36,['d9574a','e8b84a','4a78b5'][(r_+c_)%3],3,2)
R(70,1350,90,34,'24333c',3,2)
# 3: ground & bicycle
P([(-10,GY),(1090,GY)],None,False,6,3)
for x in (690,900):
    circ(x,1380,62,None,6,3,44)
    for a in np.linspace(0,np.pi,4)[:-1]: P([(x-60*np.cos(a),1380-60*np.sin(a)),(x+60*np.cos(a),1380+60*np.sin(a))],None,False,2,3)
P([(690,1380),(755,1300),(850,1300),(792,1382),(690,1380)],None,False,7,3)
P([(755,1300),(792,1382),(738,1270)],None,False,7,3)
P([(715,1268),(765,1268)],None,False,9,3)
P([(900,1380),(850,1300),(835,1255),(872,1248)],None,False,7,3)
# wobble
def resample(p,closed,seed,amp):
    if closed: p=np.vstack([p,p[:1]])
    out=[]
    r=np.random.default_rng(seed)
    for a,b in zip(p[:-1],p[1:]):
        L=np.linalg.norm(b-a); n=max(2,int(L/14))
        u=np.linspace(0,1,n,endpoint=False)[:,None]
        out.append(a+(b-a)*u)
    out=np.vstack(out+[p[-1:]])
    k=r.normal(0,1,(len(out),2))
    k=cv2.GaussianBlur(k,(1,9),2)
    return out+k*amp*2
strokes=[]
occ=np.zeros((H,W),np.uint8)
for poly in ([(170,800),(910,800),(910,1440),(170,1440)],[(140,800),(940,800),(900,715),(180,715)],[(300,590),(780,590),(780,715),(300,715)]):
    cv2.fillPoly(occ,[np.array(poly,np.int32)],255)
def visible(q):
    v=occ[np.clip(q[:,1].astype(int),0,H-1),np.clip(q[:,0].astype(int),0,W-1)]==0
    out=[]; cur=[]
    for p,ok in zip(q,v):
        if ok: cur.append(p)
        else:
            if len(cur)>1: out.append(np.array(cur))
            cur=[]
    if len(cur)>1: out.append(np.array(cur))
    return out
for i,(g,p,f,cl,w) in enumerate(items):
    for k in range(2):
        q=resample(p,cl,i*7+k,1.6 if k==0 else 2.6)
        for seg in (visible(q) if g==0 else [q]):
            strokes.append((g,seg,w if k==0 else max(1,w//2),k))
# time windows per group, proportional to length
win={0:(0.3,1.6),1:(1.5,4.2),2:(4.0,5.4),3:(5.2,6.2)}
sched=[]
for g,(a,b) in win.items():
    ls=[len(s[1]) for s in strokes if s[0]==g and s[3]==0]; tot=sum(ls); acc=0
    for s in strokes:
        if s[0]!=g: continue
        d=(b-a)*len(s[1])/tot
        if s[3]==0: st=a+(b-a)*acc/tot; acc+=len(s[1]); last=st
        sched.append((s,last,max(.08,d)))
pap=paper((224,235,240),4,12)
def pencil_layer(img,q,n,w):
    cv2.polylines(img,[(q[:n]*4).astype(np.int32)],False,(62,56,56),w,A,2)
done=pap.copy(); baked=set()
def draw_pencil(img,p):
    x,y=p
    def pt(a,b): return (int(x+a),int(y+b))
    cv2.fillPoly(img,[np.array([pt(0,0),pt(30,-14),pt(14,-30)])],(150,190,225),A)
    cv2.fillPoly(img,[np.array([pt(30,-14),pt(175,-159),pt(159,-175),pt(14,-30)])],(60,180,240),A)
    cv2.fillPoly(img,[np.array([pt(159,-175),pt(175,-159),pt(197,-181),pt(181,-197)])],(130,120,220),A)
    cv2.fillPoly(img,[np.array([pt(0,0),pt(11,-5),pt(5,-11)])],(50,45,45),A)
# colour version
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
sky=np.zeros((H,W,3),np.float32)
for ch in range(3):
    sky[...,ch]=np.interp(np.arange(H),[0,800,1440,1441,1920],[C('0e1330')[ch],C('3a3566')[ch],C('6b4a72')[ch],C('2a2840')[ch],C('11121f')[ch]])[:,None]
tex=(noise(H,W,6,40,3)-.5)*34+(noise(H,W,90,41,3)-.5)*24
col=np.clip(sky+tex[...,None]*.5,0,255).astype(np.uint8)
for g,p,f,cl,w in items:
    q=resample(p,cl,int(p.sum())%991,1.2)
    if f is not None:
        m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[q.astype(np.int32)],255,A)
        ys,xs=np.nonzero(m); sl=(ys,xs); a=m[sl][:,None]/255.
        col[sl]=np.clip(col[sl]*(1-a)+(np.array(f)+tex[sl][:,None])*a,0,255).astype(np.uint8)
    cv2.polylines(col,[(q*4).astype(np.int32)],False,(34,24,30),w,A,2)
sign=text_layer('밤 국수',GAE,92,(40,44,140),540,647)
put_text(col,sign)
pencil_sign=text_layer('밤 국수',GAE,92,(62,56,56),540,647)
# light
def light(cx,cy,rx,ry,color):
    g=np.exp(-(((xx[::4,::4]-cx)/rx)**2+((yy[::4,::4]-cy)/ry)**2))
    return (g[...,None]*np.array(color,np.float32)).astype(np.float32)
L_win=light(435,1150,330,260,(14,55,90))+light(785,1120,150,200,(10,45,80))
L_lan=light(235,1035,120,120,(10,60,190))+light(845,1035,120,120,(10,60,190))
L_lamp=light(905,720,140,120,(60,170,210))+light(905,1440,260,70,(30,100,140))
win_far=[p for g,p,f,cl,w in items if g==0 and len(p)==4 and p[1,0]-p[0,0]==42 and occ[int(p[:,1].mean()),min(W-1,max(0,int(p[:,0].mean())))]==0]
lit=rng.permutation(len(win_far))[:int(len(win_far)*.55)]
drops=rng.random((520,3))
dist=np.hypot(xx-905,yy-690).astype(np.float32)+(noise(H,W,80,50,3)-.5).astype(np.float32)*260
caption=text_layer('낙서가 골목이 되는 밤',PEN,104,(215,232,250),540,300)
def frame(t):
    global done
    img=done.copy(); tip=None
    for i,(s,st,d) in enumerate(sched):
        if i in baked or t<st: continue
        u=min(1,(t-st)/d); q=s[1]; n=max(2,int(len(q)*u))
        if u>=1: pencil_layer(done,q,len(q),s[2]); baked.add(i)
        pencil_layer(img,q,n,s[2])
        if u<1 and s[3]==0: tip=q[n-1]
    put_text(img,pencil_sign,float(ss(3.2,4.2,t)))
    if tip is not None: draw_pencil(img,tip)
    if t>6.6:
        r=ss(6.6,9.0,t)*2300
        live=col.copy()
        for j,k in enumerate(lit):
            on=8.2+j*.13
            if t>on:
                p=win_far[k]; flick=1 if t>on+.15 or int(t*30)%2 else .4
                cv2.fillConvexPoly(live,p.astype(np.int32)+np.array([[3,3],[-3,3],[-3,-3],[3,-3]]),(int(110*flick),int(205*flick),int(250*flick)),A)
        a=ss(8.0,8.8,t); fl=.92+.08*np.sin(t*7)*np.sin(t*3.1)
        lamp=a*(0 if 9.0<t<9.08 or 9.16<t<9.22 else 1)
        g=(L_win*a*fl+L_lan*a*(.9+.1*np.sin(t*2.4))+L_lamp*lamp)
        g=cv2.resize(g,(W,H)); live=cv2.add(live,np.clip(g*.42,0,255).astype(np.uint8))
        # steam
        sm=np.zeros((H//4,W//4),np.float32)
        for x in (270,400,560):
            for k in range(7):
                u=(t*.45+k/7+x*.013)%1
                cv2.circle(sm,(int((x+np.sin(u*7+k+t)*18*u)/4),int((1255-u*170)/4)),int(3+u*5),float((1-u)*u*2.2),-1)
        sm=cv2.GaussianBlur(sm,(0,0),3.5)
        smf=np.clip(cv2.resize(sm,(W,H))*a,0,.75)[1040:1300,200:660,None]
        roi=live[1040:1300,200:660]; roi[:]=(roi*(1-smf)+235*smf).astype(np.uint8)
        # puddle reflection
        src=live[GY-420:GY-4][::-1]
        h=1720-GY-4
        gx_,gy_=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(h,dtype=np.float32)*1.45)
        gx_+=(np.sin(gy_/9-t*4)*5+np.sin(gy_/23+t*2.3)*4).astype(np.float32)
        ref=cv2.remap(src,gx_,gy_.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        fade=np.linspace(.6,.05,h,dtype=np.float32)[:,None,None]
        roi=live[GY+4:GY+4+h]; roi[:]=(roi*(1-fade)+cv2.GaussianBlur(ref,(1,7),2)*fade).astype(np.uint8)
        # rain
        rl=live.copy(); ra=ss(7.8,8.8,t)
        for x0,y0,sp in drops:
            y=(y0*2100+t*(1500+sp*700))%2100-100; x=(x0*1300-y*.18)%1150-40
            cv2.line(rl,(int(x),int(y)),(int(x-8),int(y+38+sp*20)),(235,215,200),2,A)
        cv2.addWeighted(rl,.38*ra,live,1-.38*ra,0,live)
        for k in range(22):
            u=(t*1.6+drops[k,0])%1; x=int(drops[k,1]*1080); y=int(GY+30+drops[k,2]*240)
            if ra>0: cv2.ellipse(live,(x,y),(int(4+u*30),int(1+u*8)),0,0,360,[int(c) for c in np.clip(live[y,x]+(1-u)*90*ra,0,255)],2,A)
        m=np.clip((r-dist)/60,0,1)[...,None]
        img=live if r>=2299 else (img*(1-m)+live*m).astype(np.uint8)
    put_text(img,caption,float(ss(10.2,11.8,t)))
    return img
au=Audio(DUR,3)
for s,st,d in sched:
    if s[3]==0 and s[0]<=3 and au.r.random()<.55:
        au.noise(st,max(.07,min(d,.3)),.05,1800,7000,env=lambda x,d=max(.07,min(d,.3)):np.sin(np.pi*np.clip(x/d,0,1)),pan=s[1][0,0]/540-1)
au.pad(6.6,7.4,[45,52,55,60,64],.045)
for i,n in enumerate([69,72,76,79,81]): au.pluck(6.7+i*.16,n,.2,2.5,pan=(i-2)*.2)
for i,n in enumerate([76,72,69,74,72,67,69,76]): au.pluck(8.6+i*.62,n,.15,2.2,pan=np.sin(i)*.4)
au.noise(7.8,DUR-7.8,.09,800,9000,env=lambda x:np.minimum(1,x/1.5))
for t_ in (9.0,9.16): au.noise(t_,.08,.12,1000,3000,env=lambda x:np.exp(-x*60))
run('3_sketch',DUR,frame,au)
