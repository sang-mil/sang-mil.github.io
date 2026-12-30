"""37번 이후 2D 영상이 같이 쓰는 그리기 도구"""
from common import *
import math
A=cv2.LINE_AA
HERE_F=F
BHS=F+'BlackHanSans-Regular.ttf'; MJB=F+'NanumMyeongjo-ExtraBold.ttf'
def C(s): return (int(s[4:6],16),int(s[2:4],16),int(s[0:2],16))
def I(p): return np.round(np.array(p,np.float64)*16).astype(np.int32)
def poly(img,p,c): cv2.fillPoly(img,[I(p)],c,A,4)
def line(img,p,c,w,closed=False):
    if len(p)>1: cv2.polylines(img,[I(p)],closed,c,max(1,int(round(w))),A,4)
def circ(img,x,y,r,c,w=-1):
    if r>=.6: cv2.circle(img,(int(x*16),int(y*16)),int(r*16),c,w,A,4)
def ell(img,x,y,rx,ry,ang,c,w=-1,a0=0,a1=360):
    cv2.ellipse(img,(int(x*16),int(y*16)),(max(1,int(rx*16)),max(1,int(ry*16))),ang,a0,a1,c,w,A,4)
def back(u):
    u=min(1,max(0,u)); c=1.9; return 1+(c+1)*(u-1)**3+c*(u-1)**2
def s_(a,b,x): return float(ss(a,b,x))
def mix(a,b,u): return tuple(float(x)*(1-u)+float(y)*u for x,y in zip(a,b))
def spline(P,n=24,closed=False):
    P=np.array(P,float); N=len(P); out=[]
    rng=range(N if closed else N-1)
    for i in rng:
        p0,p1,p2,p3=[P[(i+k)%N] if closed else P[min(N-1,max(0,i+k))] for k in (-1,0,1,2)]
        t=np.linspace(0,1,n,endpoint=False)[:,None]
        out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    if not closed: out.append(P[-1:])
    return np.concatenate(out)
def cut(path,u):
    """path 의 앞쪽 u(0~1) 길이만"""
    if u>=1: return path
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(path,axis=0).T))]; L=d[-1]*max(0,u)
    k=int(np.searchsorted(d,L)); 
    if k<1: return path[:1]
    f=(L-d[k-1])/max(1e-9,d[k]-d[k-1]); return np.r_[path[:k],[path[k-1]+(path[k]-path[k-1])*f]]
def grad(stops,h=H,w=W):
    y=np.linspace(0,1,h); xs=[s[0] for s in stops]; cs=np.array([C(s[1]) for s in stops],float)
    return np.repeat(np.stack([np.interp(y,xs,cs[:,k]) for k in range(3)],1)[:,None],w,1).astype(np.uint8)
TC={}
def txt(img,s,size,x,y,c,font=GAE,a=1.0,rv=1.0):
    k=(s,size,x,y,c,font)
    if k not in TC: TC[k]=text_layer(s,font,size,c,x,y)
    put_text(img,TC[k],rv,a)
def music(au,DUR,notes,step,start=.3,g=.13,dur=1.4,chord=(48,55,64)):
    au.pad(0,DUR,list(chord),.035); i=0; t=start
    while t<DUR-1:
        if notes[i%len(notes)]: au.pluck(t,notes[i%len(notes)],g,dur,pan=math.sin(i)*.4)
        i+=1; t+=step
