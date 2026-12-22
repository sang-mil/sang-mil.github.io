from g2d import *
BK=(20,20,20)
def box(img,x0,y0,x1,y1,c,sh=18,bw=8,r=0):
    cv2.rectangle(img,(int(x0+sh),int(y0+sh)),(int(x1+sh),int(y1+sh)),BK,-1)
    cv2.rectangle(img,(int(x0),int(y0)),(int(x1),int(y1)),c,-1)
    cv2.rectangle(img,(int(x0),int(y0)),(int(x1),int(y1)),BK,bw)
def neobrutal():
    DUR=12.0
    def slide(t,t0,d=900):
        return (1-back((t-t0)/.45))*d
    def frame(t):
        img=np.zeros((H,W,3),np.uint8); img[:]=C('fbf3df')
        for x in range(0,W,90): line(img,[(x,0),(x,H)],C('efe4c8'),2)
        for y in range(0,H,90): line(img,[(0,y),(W,y)],C('efe4c8'),2)
        if t>.2:
            dx=-slide(t,.2); box(img,80+dx,230,780+dx,330,C('ffd93d')); txt(img,'CODE MAGAZINE  Vol.1',62,int(430+dx),280,BK)
        if t>1:
            dy=slide(t,1.0); box(img,80,390+dy,1000,800+dy,C('ff5c8a'))
            txt(img,'편집기 없이',150,540,int(500+dy),BK); txt(img,'코드로 영상',150,540,int(680+dy),C('fffdf5'))
        if t>2.6:
            dx=-slide(t,2.6); box(img,80+dx,860,520+dx,1260,C('4ecdc4'))
            n=int(30*s_(3.0,4.6,t)); txt(img,str(n),240,int(300+dx),1020,BK); txt(img,'가지 스타일',64,int(300+dx),1190,BK)
        if t>3.4:
            dx=slide(t,3.4); box(img,570+dx,860,1000+dx,1045,C('a388ee')); txt(img,'9 : 16',96,int(785+dx),952,BK)
        if t>4.0:
            dx=slide(t,4.0); box(img,570+dx,1075,1000+dx,1260,C('ffd93d')); txt(img,'소리도 코드',68,int(785+dx),1167,BK)
        if t>5.2:
            box(img,80,1320,1000,1450,BK,sh=0)
            s='  수채화 ★ 픽셀 ★ 수묵 ★ 클레이 ★ 콜라주 ★ 신스웨이브 ★'
            off=int((t-5.2)*230)
            if 'tick' not in TC:
                m,_,_,_=text_layer('수채화 * 픽셀 * 수묵 * 클레이 * ',GAE,62,(0,0,0),540,60); TC['tick']=m
            m=TC['tick']; reps=np.tile(m,(1,4)); o=off%m.shape[1]
            roi=img[1352:1352+m.shape[0],90:990]; a=reps[:,o:o+900].astype(np.float32)[...,None]/255
            roi[:]=(roi*(1-a)+np.array(C('fbf3df'),np.float32)*a).astype(np.uint8)
        if t>8:
            k=back((t-8)/.4); cx,cy=850,1540
            circ(img,cx+10,cy+10,110*k,BK); circ(img,cx,cy,110*k,C('ff8c42')); circ(img,cx,cy,110*k,BK,8)
            txt(img,'저장!',80,cx,cy,BK,a=s_(8,8.3,t))
        if t>8.6: txt(img,'넘기면 더 있어요 →',66,330,1550,BK,a=s_(8.6,9,t))
        return img
    au=Audio(DUR,24)
    for i in range(int(11.5/.5)):
        t=.2+i*.5; au.noise(t,.12,.22 if i%2==0 else .14,60 if i%2==0 else 1200,200 if i%2==0 else 6000,env=lambda x:np.exp(-x*30))
        au.pluck(t+.25,[57,60,62,64][(i//4)%4],.14,.5)
    for t0,n in [(.2,72),(1,76),(2.6,79),(3.4,81),(4,84),(8,88)]: au.pluck(t0+.3,n,.22,1.2)
    run('24_neobrutal',DUR,frame,au)
def cache():
    DUR=15.0
    rows=[('CPU 안 캐시 (L1)','약 1ns','1초','7ee0a8',420,.8),('메모리 (RAM)','약 100ns','1분 40초','ffd23f',700,3.6),('저장장치 (SSD)','약 0.1ms','약 28시간','ff7a7a',980,6.6)]
    def frame(t):
        img=np.zeros((H,W,3),np.uint8); img[:]=C('121826')
        txt(img,'캐시는 왜 빠를까',100,540,260,C('ffffff'),a=s_(0,.6,t))
        for i,(n,v,human,col,y,t0) in enumerate(rows):
            if t<t0: continue
            a=s_(t0,t0+.4,t)
            cv2.rectangle(img,(70,y-90),(1010,y+150),C('1d2740'),-1); cv2.rectangle(img,(70,y-90),(86,y+150),C(col),-1)
            txt(img,n,62,430,y-35,C('ffffff'),a=a); txt(img,v,62,840,y-35,C(col),a=a)
            line(img,[(140,y+55),(940,y+55)],C('3a466a'),8)
            circ(img,100+40,y+55,22,C('ffffff'),4); 
            # round trip: speed differs visibly
            per=[.35,1.4,6.0][i]; u=((t-t0)%per)/per; f=1-abs(1-2*u)
            circ(img,160+f*770,y+55,18,C(col))
            if t>9.4: txt(img,'1ns를 1초로 치면  '+human,50,540,y+112,C(col),a=s_(9.4+i*.6,9.9+i*.6,t))
        if t>12: 
            cv2.rectangle(img,(110,1230),(970,1360),C('7ee0a8'),-1); txt(img,'자주 쓰는 건 가까이',80,540,1295,C('121826'),a=s_(12,12.5,t))
        txt(img,'지연 시간은 대략적인 자릿수입니다',40,540,1440,C('8b97b8'))
        return img
    au=Audio(DUR,25); au.pad(0,DUR,[45,52,57,64],.035)
    for i,(*_,t0) in enumerate(rows):
        au.pluck(t0,[81,74,67][i],.3,2)
        k=t0+[.35,1.4,6.0][i]
        while k<12: au.pluck(k,[93,86,79][i],.05,.3); k+=[.35,1.4,6.0][i]
    for i in range(3): au.pluck(9.4+i*.6,[69,72,76][i],.2,1.5)
    au.pluck(12,81,.28,3); au.pluck(12,69,.2,3)
    run('25_tech',DUR,frame,au)
def rrect(img,x0,y0,x1,y1,r,c):
    x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
    cv2.rectangle(img,(x0+r,y0),(x1-r,y1),c,-1); cv2.rectangle(img,(x0,y0+r),(x1,y1-r),c,-1)
    for x,y in [(x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)]: cv2.circle(img,(x,y),r,c,-1,A)
def appdemo():
    DUR=13.0
    PW,PH=600,1240
    def plant(img,x,y,water):
        poly(img,[(x-38,y),(x+38,y),(x+28,y+55),(x-28,y+55)],C('c8714a'))
        col=C('3f9a5a') if water else C('9aa66a')
        for dx,ang in [(-24,-35),(24,35),(0,0)]:
            cv2.ellipse(img,(int(x+dx),int(y-28+(0 if water else 10))),(16,38),ang if water else ang*2,0,360,col,-1,A)
    def screen(t):
        s=np.zeros((PH,PW,3),np.uint8); s[:]=C('f4f8f4')
        txt_=lambda st,sz,x,y,c,a=1: txt(s,st,sz,x,y,c,a=a)
        txt_('오늘의 물주기',58,300,130,C('1f3a2c'))
        items=[('몬스테라','오늘','몬스테라'),('바질','오늘','바질'),('선인장','12일 뒤','')]
        for i,(n,d,_) in enumerate(items):
            y=220+i*210; k=back((t-1.2-i*.25)/.45)
            if t<1.2+i*.25: continue
            done=(i==0 and t>5.0) or (i==1 and t>7.0)
            ox=int((1-k)*600)
            rrect(s,36+ox,y,564+ox,y+180,32,C('ffffff'))
            plant(s,110+ox,y+90,done or i==2)
            txt_(n,48,260+ox,y+62,C('1f3a2c')); txt_('완료' if done else d,38,260+ox,y+122,C('2a9d6f') if done else C('7a8a80'))
            circ(s,500+ox,y+90,38,C('2a9d6f') if done else C('d5e2da'))
            if done: line(s,[(482+ox,y+90),(496+ox,y+106),(522+ox,y+74)],C('ffffff'),9)
        # progress
        p=(s_(5,5.6,t)+s_(7,7.6,t))/2
        rrect(s,60,900,540,940,20,C('d5e2da'))
        if p>0: rrect(s,60,900,int(100+440*p),940,20,C('2a9d6f'))
        txt_(f'{int(round(p*2))} / 2 완료',44,300,1000,C('1f3a2c'))
        for tt,y in [(5.0,310),(7.0,520)]:
            u=(t-tt+.3)/.7
            if 0<u<1: circ(s,500,y,int(30+90*u),C('2a9d6f'),max(1,int(10*(1-u))))
        if t>8.2:
            k=back((t-8.2)/.5); y=int(1300-230*k); rrect(s,50,y,550,y+140,34,C('1f3a2c')); txt_('오늘 할 일 끝!',52,300,y+70,C('ffffff'))
        return s
    bg=np.zeros((H,W,3),np.uint8)
    g=np.linspace(0,1,H)[:,None,None]; bg[:]=(np.array(C('cfe8d8'))*(1-g)+np.array(C('8fc4ae'))*g).astype(np.uint8)
    def frame(t):
        img=bg.copy()
        s=screen(t)
        body=np.zeros((PH+60,PW+60,3),np.uint8); mask=np.zeros(body.shape[:2],np.uint8)
        rrect(mask,0,0,PW+59,PH+59,100,255); rrect(body,0,0,PW+59,PH+59,100,C('16201b'))
        sm=np.zeros((PH,PW),np.uint8); rrect(sm,0,0,PW-1,PH-1,72,255)
        body[30:30+PH,30:30+PW][sm>0]=s[sm>0]
        rrect(body,240,50,420,92,21,C('16201b'))
        yaw=.55*(1-s_(0,2.2,t))+.10*math.sin(t*.7)*(1-s_(3.8,4.6,t))
        sc=.86+.05*s_(4,5,t)-.05*s_(9.4,10.4,t)
        hw,hh=(PW+60)/2,(PH+60)/2; f=2200
        dst=[]
        for x,y in [(-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh)]:
            X=x*math.cos(yaw); Z=x*math.sin(yaw); k=f/(f+Z)
            dst.append((540+X*k*sc,900+y*k*sc+(1-back(t/.9))*900))
        M=cv2.getPerspectiveTransform(np.float32([(0,0),(PW+60,0),(PW+60,PH+60),(0,PH+60)]),np.float32(dst))
        wm=cv2.warpPerspective(mask,M,(W,H)); wb=cv2.warpPerspective(body,M,(W,H))
        sh=cv2.warpAffine(wm,np.float32([[1,0,24],[0,1,40]]),(W,H))
        sh=cv2.resize(cv2.GaussianBlur(cv2.resize(sh,(W//4,H//4)),(0,0),7),(W,H))
        img=(img*(1-.35*sh/255.)[...,None]).astype(np.uint8)
        a=(wm/255.)[...,None]; img=(img*(1-a)+wb*a).astype(np.uint8)
        txt(img,'물빛',110,540,215,C('16352a'),a=s_(.3,1,t))
        txt(img,'식물 물주기를 잊지 않게 (가상의 앱)',48,540,1700 if t<0 else 1665,C('16352a'),a=s_(9.4,10,t))
        return img
    au=Audio(DUR,26); music(au,DUR,[72,76,79,81,79,76],.55,g=.09,chord=(48,55,62,64))
    for t0 in (5.0,7.0): au.pluck(t0,84,.3,1); au.pluck(t0+.09,91,.24,1.2)
    for i,n in enumerate([72,76,79,84]): au.pluck(8.3+i*.1,n,.2,2)
    run('26_appdemo',DUR,frame,au)
if __name__=='__main__':
    name=sys.argv.pop(1); globals()[name]()
