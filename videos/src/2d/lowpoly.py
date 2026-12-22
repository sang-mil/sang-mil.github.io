from common import *
DUR=12.0
def C(s): return np.array((int(s[4:6],16),int(s[2:4],16),int(s[0:2],16)),float)
rng=np.random.default_rng(4)
def tri(a,b,c,col): return [np.array([a,b,c],float),col]
def grid_island():
    rings=[0,.22,.42,.62,.8,1.0]; counts=[1,7,13,18,24,28]
    pts=[]
    for r,n in zip(rings,counts):
        rr=[]
        for i in range(n):
            a=i/n*2*np.pi+rng.uniform(-.08,.08); R=r*3.2*(1+rng.uniform(-.07,.07)*(r>0))
            x,z=R*np.cos(a),R*np.sin(a)
            y=1.5*np.exp(-((x+1.2)**2+(z+.9)**2)/1.1)+1.0*np.exp(-((x+.1)**2+(z+1.9)**2)/.7)+rng.uniform(0,.09)
            if np.hypot(x-1.1,z-1.2)<.95: y=-.04
            rr.append(np.array((x,y,z)))
        pts.append(rr)
    faces=[]
    for k in range(len(rings)-1):
        a,b=pts[k],pts[k+1]; i=j=0; na,nb=len(a),len(b)
        while i<na or j<nb:
            if j<nb and (i>=na or (j+1)/nb<=(i+1)/na): faces.append([a[i%na],b[j%nb],b[(j+1)%nb]]); j+=1
            else: faces.append([a[i%na],b[j%nb],a[(i+1)%na]]); i+=1
    out=[]
    for f in faces:
        c=np.mean(f,0)
        if c[1]>1.05: col=C('f2f4f8')
        elif c[1]>.55: col=C('8d8a86')
        elif np.hypot(c[0]-1.1,c[2]-1.2)<.95: col=C('e6cf94')
        else: col=C(['7bbf5a','6fb350','88c862'][rng.integers(3)])
        out.append([np.array(f),col])
    under=[]; edge=pts[-1]; n=len(edge)
    mid=[np.array((p[0]*.62,-1.3-rng.uniform(0,.5),p[2]*.62)) for p in edge]
    tip=np.array((.1,-3.6,0))
    for i in range(n):
        j=(i+1)%n
        under+= [tri(edge[i],edge[j],mid[i],C('a8714a')*rng.uniform(.85,1.1)),tri(edge[j],mid[j],mid[i],C('8f5d3e')*rng.uniform(.85,1.1)),tri(mid[i],mid[j],tip,C('6e4a3a')*rng.uniform(.8,1.1))]
    return out,under
top,under=grid_island()
def cone(x,y,z,r,h,n,col,rot=0):
    ring=[(x+r*np.cos(i/n*2*np.pi+rot),y,z+r*np.sin(i/n*2*np.pi+rot)) for i in range(n)]
    return [tri(ring[i],(x,y+h,z),ring[(i+1)%n],col) for i in range(n)]
def box(x,y,z,sx,sy,sz,col,rot=0):
    c,s=np.cos(rot),np.sin(rot)
    def P(a,b,d): return np.array((x+a*sx/2*c-d*sz/2*s,y+b*sy,z+a*sx/2*s+d*sz/2*c))
    v={(a,b,d):P(a,b,d) for a in(-1,1) for b in(0,1) for d in(-1,1)}
    q=[[(-1,0,-1),(-1,1,-1),(1,1,-1),(1,0,-1)],[(1,0,1),(1,1,1),(-1,1,1),(-1,0,1)],[(1,0,-1),(1,1,-1),(1,1,1),(1,0,1)],[(-1,0,1),(-1,1,1),(-1,1,-1),(-1,0,-1)],[(-1,1,-1),(-1,1,1),(1,1,1),(1,1,-1)]]
    return [[np.array([v[k] for k in f]),col] for f in q]
objs=[]  # groups with appearance time
for i,(x,z,s) in enumerate([(-2.2,.6,1),(-1.9,1.4,.75),(-2.5,-.2,.8),(.9,-1.5,.9),(1.6,-1.2,1.1),(2.3,-.5,.8),(-.9,2.3,.85),(2.5,.5,.65),(1.5,-2.2,.7),(-.4,.2,.6)]):
    g=cone(x,.2*s,z,.42*s,.7*s,7,C('2f7d4f'),i)+cone(x,.55*s,z,.33*s,.6*s,7,C('3d9460'),i+.4)+box(x,0,z,.11*s,.24*s,.11*s,C('7a5236'))
    objs.append((1.2+i*.16,(x,0,z),g))
house=box(-.9,.02,1.1,.9,.55,.7,C('f4ead8'),.35)
c,s=np.cos(.35),np.sin(.35)
def HP(a,b,d): return (-.9+a*c-d*s,b,1.1+a*s+d*c)
house+=[[np.array([HP(-.55,.55,-.45),HP(.55,.55,-.45),HP(.55,.98,0),HP(-.55,.98,0)]),C('d9604c')],[np.array([HP(-.55,.55,.45),HP(.55,.55,.45),HP(.55,.98,0),HP(-.55,.98,0)]),C('c24f3e')],
  tri(HP(.55,.55,-.45),HP(.55,.55,.45),HP(.55,.98,0),C('efe0c6')),tri(HP(-.55,.55,-.45),HP(-.55,.55,.45),HP(-.55,.98,0),C('efe0c6'))]
door=[[np.array([HP(-.12,.04,.356),HP(.08,.04,.356),HP(.08,.34,.356),HP(-.12,.34,.356)]),C('7a4a32')]]
wins=[[np.array([HP(a,.2,.357),HP(a+.17,.2,.357),HP(a+.17,.38,.357),HP(a,.38,.357)]),C('6fb6d8')] for a in(-.38,.19)]
objs.append((3.0,(-.9,0,1.1),house+door+wins))
mill=cone(.55,0,-.45,.34,1.25,8,C('e9e2d2'))+cone(.55,1.05,-.45,.24,.36,8,C('4a6fa5'))
objs.append((3.5,(.55,0,-.45),mill))
pond=[tri((1.1,.015,1.2),(1.1+.78*np.cos(a),.015,1.2+.78*np.sin(a)),(1.1+.78*np.cos(a+.45),.015,1.2+.78*np.sin(a+.45)),C('55a9d6')*(1+.06*(i%2))) for i,a in enumerate(np.arange(14)/14*2*np.pi)]
def blob(x,y,z,r):
    p=[np.array(v,float) for v in [(1,0,0),(-1,0,0),(0,.62,0),(0,-.45,0),(0,0,.75),(0,0,-.75)]]
    o=np.array((x,y,z))
    return [tri(o+p[a]*r,o+p[b]*r,o+p[c_]*r,C('ffffff')) for a in(0,1) for b in(2,3) for c_ in(4,5)]
YY=np.linspace(0,1,H)[:,None,None]
def bg(u):
    a=C('7fc4ee')*(1-u)+C('33305c')*u; b=C('dff2fb')*(1-u)+C('f59a6a')*u
    return np.broadcast_to((a*(1-YY)+b*YY).astype(np.uint8),(H,W,3)).copy()
stars=rng.random((90,3))
def frame(t):
    dusk=ss(7.2,9.8,t)
    img=bg(dusk)
    for x,y,p in stars:
        if dusk>.6: cv2.circle(img,(int(x*W),int(y*700)),2,[int(150+100*(dusk-.6)*2.5*np.sin(t*3+p*9)**2)]*3,-1,cv2.LINE_AA)
    yaw=.5-t*.13; pitch=.5
    cy,sy=np.cos(yaw),np.sin(yaw); cp,sp=np.cos(pitch),np.sin(pitch)
    M=np.array([[cy,0,-sy],[-sy*sp,cp,-cy*sp],[sy*cp,sp,cy*cp]])
    rise=(1-ss(0,1.6,t))**2*5
    bobv=np.sin(t*1.3)*.08
    light=np.array((-.5,.75,.45)); light/=np.linalg.norm(light)
    sun=C('ffffff')*(1-dusk)+C('ffb27a')*dusk
    amb=C('8a9ab8')*(1-dusk)+C('5a4a86')*dusk
    def proj(P):
        q=(P+(0,bobv-rise,0))@M.T
        f=2020/(13.5-q[:,2])*(1+.07*ss(0,12,t))
        return np.stack([540+q[:,0]*f,1070-q[:,1]*f],1),q[:,2].mean()
    def draw(faces,center=None,sort=True,glow=False,flat=False):
        L=[]
        for P,col in faces:
            n=np.cross(P[1]-P[0],P[2]-P[0]); n/=np.linalg.norm(n)+1e-9
            ref=P.mean(0)-(center if center is not None else np.array((0,-1.2,0)))
            if np.dot(n,ref)<0: n=-n
            s2,z=proj(P)
            k=max(0,np.dot(n,light))
            c_=col*(amb*.62+sun*k*.62)/255
            if glow: c_=col*(1-dusk)+C('ffd36a')*dusk
            L.append((z,s2,np.clip(c_,0,255)))
        if sort: L.sort(key=lambda v:v[0])
        for z,s2,c_ in L:
            cv2.fillConvexPoly(img,(s2*16).astype(np.int32),c_.tolist(),cv2.LINE_AA,4)
    # clouds behind
    clouds=[]
    for i,(rad,hh,ph,sz) in enumerate([(4.6,1.6,0,.8),(4.3,-1.4,2.2,.6),(4.9,2.8,4.1,.65),(4.4,-.3,5.3,.45)]):
        a=ph+t*.17; p=np.array((rad*np.cos(a),hh,rad*np.sin(a)))
        f=blob(*p,sz)+blob(p[0]+sz*.8,p[1]-.1,p[2],sz*.6)+blob(p[0]-sz*.8,p[1]-.12,p[2],sz*.55)
        z=((p)@M.T)[2]; clouds.append((z,p,f))
    for z,p,f in clouds:
        if z<0: draw(f,p)
    draw(under); draw(top)
    draw(pond,np.array((1.1,-1,1.2)))
    allf=[]
    for t0,c_,g in objs:
        u=np.clip((t-t0)/.55,0,1)
        if u<=0: continue
        sc=1+2.7*(u-1)**3+1.7*(u-1)**2
        allf.append((((np.array(c_))@M.T)[2],c_,[[np.array(c_)+(P-c_)*sc,col] for P,col in g]))
    allf.sort(key=lambda v:v[0])
    for z,c_,g in allf:
        body=[f for f in g if not any(f[1] is w[1] for w in wins+door)]
        draw(body,np.array(c_)+(0,.35,0))
        dec=[f for f in g if any(f[1] is w[1] for w in door+wins)]
        # front-face details only when the front faces the camera
        front=np.array((-s,0,c))
        if dec and (front@M.T)[2]>0.05:
            draw([f for f in dec if any(f[1] is d[1] for d in door)],np.array(c_),sort=False)
            draw([f for f in dec if any(f[1] is w[1] for w in wins)],np.array(c_),sort=False,glow=True)
        if c_==(.55,0,-.45) and t>4:
            blades=[]
            fw=np.array((-sy,0,cy)); fw=np.array((M[2,0],0,M[2,2])); fw/=np.linalg.norm(fw)
            rt=np.array((fw[2],0,-fw[0])); hub=np.array((.55,1.08,-.45))+fw*.42
            for k in range(4):
                a=t*2.2+k*np.pi/2; d=rt*np.cos(a)+np.array((0,1,0))*np.sin(a); e=rt*-np.sin(a)+np.array((0,1,0))*np.cos(a)
                blades.append([np.array([hub+d*.08,hub+d*.85,hub+d*.85+e*.2,hub+d*.08+e*.06]),C('a5744f')])
            draw(blades,hub-fw,sort=False)
    for z,p,f in clouds:
        if z>=0: draw(f,p)
    put_text(img,T1,float(ss(9,10.5,t)))
    return img
T1=text_layer('하늘에 뜬 작은 섬',GAE,92,(245,250,255),540,350)
au=Audio(DUR,8)
au.pad(0,7.5,[48,55,60,64],.05); au.pad(7,5,[45,52,57,60,64],.055)
for i,(t0,_,_) in enumerate(objs): au.pluck(t0,[72,74,76,79,81,84][i%6],.2,1.6,pan=np.sin(i)*.5)
for i,n in enumerate([72,76,79,76,74,79,81,76,72,69,76,72]): au.pluck(4.4+i*.6,n,.14,2)
run('8_lowpoly',DUR,frame,au)
