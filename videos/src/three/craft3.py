#!/usr/bin/env python3
"""39 PS1 폴리곤 · 42 마리오네트 · 48 종이접기 · 49 립싱크.  python3 craft3.py <이름> [--stills 3,6]"""
from run3 import *
from kit import *
import json,urllib.parse
def go(name,dur,html,post,au):
    os.chdir(ROOT); os.makedirs('out',exist_ok=True)
    with sync_playwright() as pw:
        b,pg=open_page(pw,html)
        if len(sys.argv)>1:
            for t in map(float,sys.argv[2].split(',')):
                s=time.time(); im=post(grab(pg,t),t); cv2.imwrite(f'out/{name}_{t:g}.png',im); print(t,round(time.time()-s,2),'s')
        else:
            v=Video(f'out/{name}_silent.mp4')
            for i in range(int(dur*FPS)): v.add(post(grab(pg,i/FPS),i/FPS))
            v.close(); au.save(f'out/{name}.wav')
            subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',f'out/{name}_silent.mp4','-i',f'out/{name}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest',f'out/{name}.tmp.mp4'])
            os.rename(f'out/{name}.tmp.mp4',f'out/{name}.mp4'); os.remove(f'out/{name}_silent.mp4')
        b.close()
def ps1():
    DUR=12.0; B=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.5)*8; bt=np.tile(B,(120,68))[:480,:270,None]
    def post(im,t):
        q=np.clip(np.round((im.astype(float)+bt)/8)*8,0,255).astype(np.uint8); big=cv2.resize(q,(W,H),interpolation=cv2.INTER_NEAREST)
        big=(big*(min(1,t/.6))).astype(np.uint8)
        if t>9: 
            m=np.zeros((480,270),np.uint8); from PIL import Image as Im,ImageDraw as ID,ImageFont as IF
            p=Im.new('L',(270,480),0); d=ID.Draw(p); f=IF.truetype(GAE,25); s='새벽 3시, 자판기 앞'[:int((t-9)*8)]
            d.rectangle((14,392,255,442),fill=90); d.text((26,403),s,font=f,fill=255); a=cv2.resize(np.array(p),(W,H),interpolation=cv2.INTER_NEAREST); big[a==90]=(big[a==90]*.28+np.array(C('1a2a6a'))*.6).astype(np.uint8); big[a>150]=C('ffffff')
        return big
    au=Audio(DUR,39); au.noise(0,DUR,.03,80,400); t_=np.arange(int(DUR*SR))/SR
    hum=(np.sin(2*np.pi*120*t_)+.5*np.sin(2*np.pi*240*t_))*np.clip((t_-1)/5,0,1); au.put(0,hum.astype(np.float32),-.4,.018)
    for i in range(12): au.noise(.35+i*.507,.07,.16,200,1400,env=lambda x:np.exp(-x*50),pan=.15*(-1)**i)
    au.noise(3.2,4.2,.22,70,700,env=lambda x:np.exp(-((x-2.45)/.75)**2),pan=.4)
    au.noise(6.95,.12,.3,400,3000,env=lambda x:np.exp(-x*35),pan=-.4); 
    for k,q in enumerate((7.1,7.2,7.28,7.36)): au.noise(q,.05,.18-.03*k,1500,5000,env=lambda x:np.exp(-x*70),pan=-.4)
    for i,n in enumerate([57,64,69,72,71,69,64,60,57,62,65,69]): au.pluck(.6+i*.92,n,.09,3.4,pan=math.sin(i)*.5)
    f=np.linspace(620,880,int(.18*SR)); m=np.sin(2*np.pi*np.cumsum(np.r_[f,np.linspace(880,560,int(.3*SR))])/SR); m=np.sign(m)*np.abs(m)**.5; au.put(8.7,(m*np.sin(np.pi*np.linspace(0,1,len(m)))).astype(np.float32),-.3,.09)
    go('39-ps1',DUR,'craft.html?s=ps1',post,au)
def puppet():
    DUR=14.0; bt=60/112; L=text_layer('줄 일곱 개로 추는 춤',MJB,96,C('ffe2b0'),540,1800)
    def post(im,t): put_text(im,L,s_(11,12.4,t)); return im
    au=Audio(DUR,42); mel=[72,76,79,76,77,74,71,67,72,76,79,84,83,79,81,79,72,76,79,76,77,74,71,74,72,67,64,67,72]
    au.pad(0,3,[48,55],.05)
    for i in range(14):
        au.pluck(3+i*bt*1,[48,55,43,55][i%4]-0,.26,.5,pan=-.2)
        if i%2: au.pluck(3+i*bt,64 if i%8<4 else 62,.12,.3); 
        if i%2: au.pluck(3+i*bt,67,.12,.3)
        au.noise(3+i*bt,.05,.12,900,3000,env=lambda x:np.exp(-x*80)); 
    for i,n in enumerate(mel[:28]): au.pluck(3+i*bt/2,n,.17,.55,pan=.2)
    for i,n in enumerate([72,76,79,84]): au.pluck(10.6+i*.12,n,.2,2.5)
    for i in range(240): au.noise(11.2+float(au.r.uniform(0,2.3)),.03,.035,900,4000,env=lambda x:np.exp(-x*110),pan=float(au.r.uniform(-.8,.8)))
    go('42-marionette',DUR,'craft.html?s=puppet',post,au)
def fold():
    DUR=14.0; L=text_layer('일곱 번 접으면, 하늘',GAE,120,C('1f4f57'),540,320); L2=text_layer('일곱 번 접으면, 하늘',GAE,120,C('ffffff'),544,325)
    def post(im,t): put_text(im,L2,s_(10.4,11.8,t)); put_text(im,L,s_(10.4,11.8,t)); return im
    au=Audio(DUR,48)
    for t0 in(1.0,1.8,2.9,3.7,4.9,6.0,6.15): au.noise(t0,.8,.13,900,5500,env=lambda x:np.sin(np.pi*np.clip(x/.8,0,1))**2*(.6+.4*np.sin(x*60))); au.noise(t0+.82,.09,.2,1500,7000,env=lambda x:np.exp(-x*40)); 
    for i,t0 in enumerate((1.9,2.7,3.8,4.6,5.8,6.9)): au.pluck(t0,[67,69,72,74,76,79][i],.2,1.6)
    au.pad(7.3,6.7,[48,55,60,64],.06); au.noise(7.4,6.6,.05,250,1400,env=lambda x:np.minimum(1,x)*(.7+.3*np.sin(x*2)))
    for i,n in enumerate([72,76,79,84,83,79,76,79,81,84,88,86,84,79,76,79,84,88,91,96]): au.pluck(7.7+i*.27,n,.15,1.8,pan=math.sin(i)*.5)
    go('48-origami',DUR,'craft.html?s=fold',post,au)
VW='ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'; ON='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
SH={'ㅏ':(1.05,1.0),'ㅐ':(1.18,.62),'ㅓ':(.85,.85),'ㅔ':(1.15,.55),'ㅗ':(.55,.62),'ㅜ':(.45,.42),'ㅡ':(1.15,.24),'ㅣ':(1.28,.32)}
FM={'ㅏ':(800,1300,2600),'ㅐ':(600,1900,2700),'ㅓ':(620,1050,2600),'ㅔ':(520,2000,2700),'ㅗ':(420,820,2500),'ㅜ':(340,760,2400),'ㅡ':(360,1450,2500),'ㅣ':(300,2350,3100)}
MAIN=dict(zip(VW,'ㅏㅐㅏㅐㅓㅔㅓㅔㅗㅏㅐㅔㅗㅜㅓㅔㅣㅜㅡㅣㅣ'))
def talk():
    from scipy.signal import iirpeak,lfilter
    T=[(0,.7,'야, 밥 먹었어?',1,2),(1,2.75,'응, 물 마셨어.',0,1),(0,4.75,'그게 밥이야?',1,2),(1,6.35,'나 물방울이잖아.',0,1),(0,8.5,'아... 맞네.',0,0),(2,10.1,'하하하하하!',0,0)]
    DUR=13.0; au=Audio(DUR,49); syl=[]; lines=[]; col=[C('d9861a'),C('2f86c4'),C('d9543a')]
    def voice(at,who,v,on,d,f0,f1):
        n=int(d*SR); x=np.arange(n)/SR; f=np.linspace(f0,f1,n)*(1+.012*np.sin(2*np.pi*6*x)); ph=np.cumsum(f)/SR; src=2*(ph%1)-1; src=np.convolve(src,np.ones(5)/5,'same'); sc=1.22 if who==0 else 1.42; y=np.zeros(n)
        for F_,g,q in zip(FM[v],(1,.75,.35),(6,9,10)): b,a=iirpeak(F_*sc,q,fs=SR); y+=g*lfilter(b,a,src)
        env=np.minimum(1,x/.025)*np.minimum(1,(d-x)/.05); 
        if on in 'ㅁㅂㅃㅍ': env*=np.clip((x-.035)/.03,.12 if on=='ㅁ' else 0,1)
        au.put(at,(y*env).astype(np.float32),-.35 if who==0 else .35,.55)
        if on in 'ㅅㅆㅈㅉㅊㅋㅌㅍㅎㄱㄲㄷㅂ': au.noise(max(0,at-.03),.07,.10 if on in 'ㅅㅆㅊㅈ' else .05,*((3500,9000) if on in 'ㅅㅆㅊㅈㅉ' else (700,4000)),env=lambda z:np.sin(np.pi*np.clip(z/.07,0,1)))
    for who,t0,s,qq,g in T:
        t=t0; hs=[c for c in s if '가'<=c<='힣']; k=0; shown=[]
        for i,c in enumerate(s):
            if '가'<=c<='힣':
                o=ord(c)-0xAC00; on=ON[o//588]; v=VW[o%588//28]; m=MAIN[v]; d=.15 if who<2 else .13
                if s[i+1:i+2] in ('.','?',',','!'): d=.27
                if c=='아' : d=.62
                w,h_=SH[m]; syl.append(dict(who=who,t=round(t,3),d=d,w=w,h=h_,lip=int(on in 'ㅁㅂㅃㅍ'))); shown.append((t,i+1,v)); last=k==len(hs)-1; base=[300,395][who] if who<2 else 0
                for ww in ([who] if who<2 else [0,1]):
                    base=[300,395][ww]; p=base*(1.1-.16*k/max(1,len(hs)-1)); voice(t,ww,m,on,d,p,p*(1.42 if last and qq else .86 if last else .98))
                t+=d+.015; k+=1
            elif c==' ': t+=.05
            elif c==',': t+=.14
            shown and shown.append((t,i+1,None)) if c in '.?!,' else None
        lines.append(dict(who=who,t0=t0,t1=round(t,3),g=g,s=s,sh=shown))
    for i in range(24): au.pluck(.2+i*.52,[60,64,67,64,57,60,64,60,53,57,60,57,55,59,62,59][i%16],.05,.9,pan=math.sin(i)*.4)
    for i,n in enumerate((72,76,79,84)): au.pluck(11.4+i*.1,n,.12,1.6)
    q=urllib.parse.quote(json.dumps(dict(syl=syl,lines=[{k:l[k] for k in('who','t0','t1','g')} for l in lines])))
    tl=text_layer('모음이 입 모양을 정한다',GAE,100,C('6a3a1c'),540,1610)
    def post(im,t):
        for l in lines:
            if l['t0']<=t<l['t1']+(.45 if l['who']<2 else .25):
                n=max([j for a,j,_ in l['sh'] if a<=t] or [0]); s=l['s'][:n]
                if s.strip():
                    L=text_layer(l['s'],GAE,104,col[l['who']],540,1610); f=ImageFont.truetype(GAE,104); wd=f.getlength(l['s']); h_=L[0].shape[0]; x0,x1=int(540-wd/2-46),int(540+wd/2+46); cv2.rectangle(im,(x0+30,1530),(x1-30,1690),(255,255,255),-1,A); cv2.rectangle(im,(x0,1560),(x1,1660),(255,255,255),-1,A)
                    for xx in(x0+30,x1-30):
                        for yy in(1560,1660): circ(im,xx,yy,30,(255,255,255))
                    m=L[0].copy(); m[:,int(10+f.getlength(s)+2):]=0; put_text(im,(m,L[1],L[2],L[3]))
                cur=[(a,v) for a,_,v in l['sh'] if v and a<=t<a+.3]
                if cur and t<l['t1']: a,v=cur[-1]; x=540 if l['who']==2 else 300+l['who']*480; circ(im,x,480,125*back((t-a)/.1+.5),(255,255,255)); txt(im,v,170,x,480,col[l['who']],BHS if False else GAE)
        put_text(im,tl,s_(11.3,12.3,t)); return im
    go('49-lipsync',DUR,'craft.html?s=talk&d='+q,post,au)
if __name__=='__main__':
    n=sys.argv.pop(1); {'ps1':ps1,'puppet':puppet,'fold':fold,'talk':talk}[n]()
