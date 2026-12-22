import numpy as np, cv2, subprocess, sys, os, wave
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts','')
PEN=F+'NanumPenScript-Regular.ttf'; GAE=F+'Gaegu-Bold.ttf'; MJ=F+'NanumMyeongjo-Regular.ttf'
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def noise(h,w,cell,seed,octaves=4):
    r=np.random.default_rng(seed); out=np.zeros((h,w),np.float32); amp=1; tot=0
    for o in range(octaves):
        c=max(1,cell/2**o)
        n=r.random((int(h/c)+3,int(w/c)+3)).astype(np.float32)
        n=cv2.resize(n,(int(n.shape[1]*c),int(n.shape[0]*c)),interpolation=cv2.INTER_CUBIC)[:h,:w]
        out+=n*amp; tot+=amp; amp*=.55
    return out/tot
def paper(color=(226,238,244),seed=1,strength=14):
    n=noise(H,W,3,seed,2)-.5; m=noise(H,W,220,seed+1,3)-.5
    img=np.ones((H,W,3),np.float32)*np.array(color,np.float32)
    img+=(n*strength*2+m*strength)[...,None]
    return np.clip(img,0,255).astype(np.uint8)
def text_layer(s,font,size,color_bgr,cx,cy,spacing=10):
    f=ImageFont.truetype(font,size)
    d=ImageDraw.Draw(Image.new('L',(1,1)))
    b=d.multiline_textbbox((0,0),s,font=f,spacing=spacing,align='center')
    w,h=int(b[2]-b[0])+20,int(b[3]-b[1])+20
    assert w<=W,(s,w)
    m=Image.new('L',(w,h),0)
    ImageDraw.Draw(m).multiline_text((10-b[0],10-b[1]),s,font=f,fill=255,spacing=spacing,align='center')
    return (np.array(m),int(cx-w/2),int(cy-h/2),color_bgr)
def put_text(img,layer,reveal=1.0,alpha=1.0):
    if reveal<=0 or alpha<=0: return
    m,x,y,c=layer; h,w=m.shape
    a=m.astype(np.float32)/255*alpha
    if reveal<1:
        xs=np.arange(w,dtype=np.float32); a=a*np.clip((reveal*(w+40)-xs)/40,0,1)[None,:]
    x0,y0=max(0,-x),max(0,-y); x1,y1=min(w,img.shape[1]-x),min(h,img.shape[0]-y)
    if x1<=x0 or y1<=y0: return
    a=a[y0:y1,x0:x1]; roi=img[y+y0:y+y1,x+x0:x+x1]
    roi[:]=(roi*(1-a[...,None])+np.array(c,np.float32)*a[...,None]).astype(np.uint8)
class Video:
    def __init__(s,path):
        s.p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
          '-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',path],stdin=subprocess.PIPE)
    def add(s,img): s.p.stdin.write(np.ascontiguousarray(img).tobytes())
    def close(s):
        s.p.stdin.close(); assert s.p.wait()==0
def run(name,dur,frame,audio):
    """frame(t)->uint8 BGR, called in order.  --stills t1,t2 writes PNGs only"""
    if len(sys.argv)>1 and sys.argv[1]=='--stills':
        want=sorted(float(x) for x in sys.argv[2].split(','))
        for i in range(int(dur*FPS)):
            t=i/FPS; im=frame(t)
            if want and t>=want[0]-1e-6:
                cv2.imwrite(f'out/{name}_{want.pop(0):g}.png',im)
        return
    v=Video(f'out/{name}_silent.mp4')
    for i in range(int(dur*FPS)): v.add(frame(i/FPS))
    v.close()
    wav=f'out/{name}.wav'; audio.save(wav)
    subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',f'out/{name}_silent.mp4','-i',wav,'-map','0:v','-map','1:a','-c:v','copy',
      '-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest',f'out/{name}.tmp.mp4'])
    os.rename(f'out/{name}.tmp.mp4',f'out/{name}.mp4'); os.remove(f'out/{name}_silent.mp4')
SR=48000
class Audio:
    def __init__(s,dur,seed=0):
        s.n=int(dur*SR); s.b=np.zeros((s.n,2),np.float32); s.r=np.random.default_rng(seed)
    def put(s,at,x,pan=0,g=1):
        i=int(at*SR); pan=float(np.clip(pan,-.9,.9))
        if i>=s.n: return
        x=x[:s.n-i]*g
        s.b[i:i+len(x),0]+=x*np.sqrt((1-pan)/2); s.b[i:i+len(x),1]+=x*np.sqrt((1+pan)/2)
    def pluck(s,at,midi,g=.3,dur=2.2,pan=0):
        t=np.arange(int(dur*SR))/SR; f=440*2**((midi-69)/12)
        x=(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*8))*np.exp(-t*2.6)*np.minimum(1,t/.006)
        s.put(at,x.astype(np.float32),pan,g)
        s.put(at+.23,x.astype(np.float32),-pan-.3 if abs(pan)<.6 else -pan,g*.22)
    def pad(s,at,dur,midis,g=.05):
        t=np.arange(int(dur*SR))/SR; env=np.minimum(1,t/1.2)*np.minimum(1,(dur-t)/1.2)
        for k,m in enumerate(midis):
            f=440*2**((m-69)/12)
            x=(np.sin(2*np.pi*f*t)+np.sin(2*np.pi*f*1.004*t+k))*env
            s.put(at,x.astype(np.float32),(-.5,.5,0,.3)[k%4],g)
    def noise(s,at,dur,g,lo,hi,env=None,pan=0):
        from scipy.signal import butter,sosfilt
        n=int(dur*SR); x=s.r.standard_normal(n).astype(np.float32)
        x=sosfilt(butter(2,[lo,hi],'bandpass',fs=SR,output='sos'),x).astype(np.float32)
        t=np.arange(n)/SR
        e=env(t) if env else np.minimum(1,t/.1)*np.minimum(1,(dur-t)/.2)
        s.put(at,x*np.clip(e,0,None).astype(np.float32),pan,g)
    def save(s,path):
        b=s.b.copy(); n=int(.8*SR); b[-n:]*=np.linspace(1,0,n)[:,None]
        b=b/max(1e-6,np.abs(b).max())*.8
        with wave.open(path,'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((b*32767).astype(np.int16).tobytes())
