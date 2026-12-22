import sys,os,base64,subprocess,mimetypes,time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','2d'))
from common import *
from playwright.sync_api import sync_playwright
ROOT=HERE
def serve(route):
    p=route.request.url.split('app.local/')[1].split('?')[0]
    route.fulfill(path=os.path.join(ROOT,p),content_type='text/javascript' if p.endswith('js') else 'text/html')
def open_page(pw,html):
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.on('console',lambda m:print('console:',m.text) if m.type in('error','warning') and 'GPU stall' not in m.text else None)
    pg.on('pageerror',lambda e:print('ERR',e))
    pg.route('http://app.local/**',serve)
    pg.goto('http://app.local/'+html); pg.wait_for_function('window.ready===true',timeout=60000)
    return b,pg
def grab(pg,t):
    d=pg.evaluate('t=>window.renderAt(t)',t)
    return cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1)
def run3(name,dur,html,overlay,audio):
    os.chdir(ROOT); os.makedirs('out',exist_ok=True)
    with sync_playwright() as pw:
        b,pg=open_page(pw,html)
        if len(sys.argv)>1 and sys.argv[1]=='--stills':
            for t in map(float,sys.argv[2].split(',')):
                s=time.time(); im=grab(pg,t); overlay(im,t); cv2.imwrite(f'out/{name}_{t:g}.png',im); print(t,round(time.time()-s,2),'s')
        else:
            v=Video(f'out/{name}_silent.mp4')
            for i in range(int(dur*FPS)):
                im=grab(pg,i/FPS); overlay(im,i/FPS); v.add(im)
            v.close(); audio.save(f'out/{name}.wav')
            subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',f'out/{name}_silent.mp4','-i',f'out/{name}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-shortest',f'out/{name}.mp4'])
            os.remove(f'out/{name}_silent.mp4'); print('done',name)
        b.close()
